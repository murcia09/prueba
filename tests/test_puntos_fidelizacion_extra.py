import pytest

from facturacion import ajustar_saldo_por_devolucion, calcular_puntos_por_compra


def test_calcular_puntos_por_compra_acepta_niveles_con_mayusculas_y_espacios():
    assert calcular_puntos_por_compra(total_pagado_pesos=3000, nivel='  PlAtA  ', pagado_con_puntos_pesos=0) == 4


def test_calcular_puntos_por_compra_redondea_hacia_abajo_en_multiplicador_no_entero():
    assert calcular_puntos_por_compra(total_pagado_pesos=1000, nivel='plata', pagado_con_puntos_pesos=0) == 1
    assert calcular_puntos_por_compra(total_pagado_pesos=2000, nivel='plata', pagado_con_puntos_pesos=0) == 3


def test_calcular_puntos_por_compra_soporta_compra_totalmente_pagada_con_puntos():
    assert calcular_puntos_por_compra(total_pagado_pesos=7000, nivel='oro', pagado_con_puntos_pesos=7000) == 0


def test_calcular_puntos_por_compra_rechaza_cuando_los_puntos_superan_el_total():
    with pytest.raises(ValueError, match='no puede superar el total pagado'):
        calcular_puntos_por_compra(total_pagado_pesos=3000, nivel='basico', pagado_con_puntos_pesos=3001)


@pytest.mark.parametrize(
    'total_pagado_pesos,pagado_con_puntos_pesos,mensaje',
    [
        (-1, 0, 'total_pagado_pesos no puede ser negativo'),
        (1000, -1, 'pagado_con_puntos_pesos no puede ser negativo'),
        ('1000', 0, 'total_pagado_pesos debe ser un entero'),
        (1000, '0', 'pagado_con_puntos_pesos debe ser un entero'),
    ],
)
def test_calcular_puntos_por_compra_rechaza_pesos_invalidos(total_pagado_pesos, pagado_con_puntos_pesos, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        calcular_puntos_por_compra(total_pagado_pesos=total_pagado_pesos, nivel='basico', pagado_con_puntos_pesos=pagado_con_puntos_pesos)


@pytest.mark.parametrize(
    'nivel, mensaje',
    [
        (None, 'El nivel de cliente es inválido'),
        ('bronce', 'nivel de cliente inválido'),
        ('', 'nivel de cliente inválido'),
    ],
)
def test_calcular_puntos_por_compra_rechaza_niveles_invalidos(nivel, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        calcular_puntos_por_compra(total_pagado_pesos=3000, nivel=nivel, pagado_con_puntos_pesos=0)


def test_ajustar_saldo_por_devolucion_resta_y_no_deja_saldo_negativo():
    assert ajustar_saldo_por_devolucion(saldo_actual=10, puntos_a_revertir=4) == 6
    assert ajustar_saldo_por_devolucion(saldo_actual=3, puntos_a_revertir=5) == 0


@pytest.mark.parametrize(
    'saldo_actual,puntos_a_revertir,mensaje',
    [
        (-1, 0, 'saldo_actual no puede ser negativo'),
        (0, -1, 'puntos_a_revertir no puede ser negativo'),
        ('10', 1, 'saldo_actual debe ser un entero'),
        (10, '1', 'puntos_a_revertir debe ser un entero'),
    ],
)
def test_ajustar_saldo_por_devolucion_rechaza_entradas_invalidas(saldo_actual, puntos_a_revertir, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        ajustar_saldo_por_devolucion(saldo_actual=saldo_actual, puntos_a_revertir=puntos_a_revertir)
