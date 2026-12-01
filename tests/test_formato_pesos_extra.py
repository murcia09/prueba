import pytest

from facturacion import formatear_pesos
from facturacion.formato_pesos import formatear_pesos as formatear_pesos_desde_modulo


def test_formatea_monto_negativo_con_centavos_redondeando_al_peso_mas_cercano():
    assert formatear_pesos(-1500.5) == "-$ 1.501"


def test_formatea_monto_positivo_con_un_unico_digito_y_sin_separadores_innecesarios():
    assert formatear_pesos(7) == "$ 7"


def test_permite_omitir_el_simbolo_de_pesos_desde_la_api_publica_y_el_modulo():
    assert formatear_pesos(1234567, incluir_simbolo=False) == "1.234.567"
    assert formatear_pesos_desde_modulo(1234567, incluir_simbolo=False) == "1.234.567"


def test_rechaza_booleanos_como_valores_monetarios():
    with pytest.raises(TypeError, match="numérico"):
        formatear_pesos(True)
