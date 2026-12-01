import pytest

from facturacion.puntos_fidelizacion import (
    ajustar_saldo_por_devolucion,
    calcular_puntos_por_compra,
)


def test_C1_calcula_un_punto_por_cada_1000_pesos_pagados_redondeando_hacia_abajo():
    assert calcular_puntos_por_compra(total_pagado_pesos=2999, nivel='basico', pagado_con_puntos_pesos=0) == 2
    assert calcular_puntos_por_compra(total_pagado_pesos=1000, nivel='basico', pagado_con_puntos_pesos=0) == 1
    assert calcular_puntos_por_compra(total_pagado_pesos=999, nivel='basico', pagado_con_puntos_pesos=0) == 0


def test_C2_aplica_multiplicador_por_nivel_y_redondea_hacia_abajo():
    assert calcular_puntos_por_compra(total_pagado_pesos=3000, nivel='basico', pagado_con_puntos_pesos=0) == 3
    assert calcular_puntos_por_compra(total_pagado_pesos=3000, nivel='plata', pagado_con_puntos_pesos=0) == 4
    assert calcular_puntos_por_compra(total_pagado_pesos=3000, nivel='oro', pagado_con_puntos_pesos=0) == 6


def test_C3_la_parte_pagada_con_puntos_no_genera_puntos():
    assert calcular_puntos_por_compra(total_pagado_pesos=5000, nivel='basico', pagado_con_puntos_pesos=2000) == 3
    assert calcular_puntos_por_compra(total_pagado_pesos=5000, nivel='basico', pagado_con_puntos_pesos=5000) == 0


def test_C4_al_devolver_una_compra_se_restan_puntos_y_el_saldo_no_queda_negativo():
    assert ajustar_saldo_por_devolucion(saldo_actual=10, puntos_a_revertir=4) == 6
    assert ajustar_saldo_por_devolucion(saldo_actual=3, puntos_a_revertir=5) == 0


def test_C5_rechaza_un_nivel_desconocido_con_un_mensaje_claro():
    with pytest.raises(ValueError, match='nivel de cliente inválido'):
        calcular_puntos_por_compra(total_pagado_pesos=3000, nivel='diamante', pagado_con_puntos_pesos=0)
