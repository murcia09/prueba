import pytest

from facturacion.formato_pesos import formatear_pesos
from facturacion import formatear_pesos as formatear_pesos_desde_paquete


def test_C1_formatea_valor_entero_positivo_con_signo_y_separadores_de_miles():
    assert formatear_pesos(1234567) == "$ 1.234.567"


def test_C2_redondea_centavos_al_peso_mas_cercano_con_medios_hacia_arriba():
    assert formatear_pesos(1234.5) == "$ 1.235"
    assert formatear_pesos(1234.4) == "$ 1.234"


def test_C3_formatea_valor_negativo_con_signo_menos_antes_del_signo_de_pesos():
    assert formatear_pesos(-1500) == "-$ 1.500"


def test_C4_formatea_cero_exactamente_como_cero_pesos():
    assert formatear_pesos(0) == "$ 0"


def test_C5_permite_omitir_el_signo_de_pesos():
    assert formatear_pesos(1234567, incluir_simbolo=False) == "1.234.567"


def test_C5_exporta_la_funcion_desde_la_raiz_del_paquete():
    assert formatear_pesos_desde_paquete(1234567, incluir_simbolo=False) == "1.234.567"
