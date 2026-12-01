import pytest

from facturacion import calcular_digito_verificacion, validar_nit


@pytest.mark.parametrize(
    "numero, esperado",
    [
        ("900373115", 3),
        ("1", 1),
        ("0", 0),
    ],
)
def test_calcular_digito_verificacion_casos_felices_y_borde(numero, esperado):
    assert calcular_digito_verificacion(numero) == esperado


@pytest.mark.parametrize(
    "numero, mensaje",
    [
        ("", "vacío"),
        ("900A73115", "letras"),
        ("1234567890123456", "más de 15 dígitos"),
    ],
)
def test_calcular_digito_verificacion_rechaza_entradas_invalidas(numero, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        calcular_digito_verificacion(numero)


@pytest.mark.parametrize(
    "valor_invalido",
    [None, 123, 12.5],
)
def test_calcular_digito_verificacion_rechaza_tipos_no_texto(valor_invalido):
    with pytest.raises(ValueError, match="debe ser texto"):
        calcular_digito_verificacion(valor_invalido)


@pytest.mark.parametrize(
    "nit, esperado",
    [
        (" 900.373.115-3 ", "900373115-3"),
        ("800197268-4", "800197268-4"),
        ("830114921-1", "830114921-1"),
    ],
)
def test_validar_nit_acepta_formato_canonico_y_con_puntos_y_espacios(nit, esperado):
    assert validar_nit(nit) == esperado


def test_validar_nit_rechaza_digito_de_verificacion_incorrecto_con_mensaje_especifico():
    with pytest.raises(ValueError, match="dígito de verificación incorrecto"):
        validar_nit("900373115-4")


@pytest.mark.parametrize(
    "nit, mensaje",
    [
        ("", "vacío"),
        ("900A73115-3", "letras"),
        ("9003731153", "guion"),
        ("1234567890123456-1", "más de 15 dígitos"),
        ("900373115-12", "dígito de verificación es inválido"),
        ("900373115-a", "dígito de verificación es inválido"),
        ("900373115--3", "un solo guion"),
    ],
)
def test_validar_nit_rechaza_formatos_invalidos(nit, mensaje):
    with pytest.raises(ValueError, match=mensaje) as excinfo:
        validar_nit(nit)
    assert "dígito de verificación incorrecto" not in str(excinfo.value)


@pytest.mark.parametrize(
    "valor_invalido",
    [None, 123, 12.5],
)
def test_validar_nit_rechaza_tipos_no_texto(valor_invalido):
    with pytest.raises(ValueError, match="debe ser texto"):
        validar_nit(valor_invalido)


def test_paquete_exporta_api_publica_desde_la_raiz():
    from facturacion import __all__

    assert "calcular_digito_verificacion" in __all__
    assert "validar_nit" in __all__
