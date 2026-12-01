import pytest

from facturacion.nit import calcular_digito_verificacion, validar_nit


def test_C1_validar_nit_normaliza_espacios_y_puntos_de_miles():
    assert validar_nit(' 900.373.115-3 ') == '900373115-3'


def test_C2_calcular_digito_verificacion_devuelve_3_para_900373115():
    assert calcular_digito_verificacion('900373115') == 3


def test_C3_validar_nit_acepta_nits_validos_y_rechaza_digito_incorrecto():
    assert validar_nit('900373115-3') == '900373115-3'
    assert validar_nit('800197268-4') == '800197268-4'
    assert validar_nit('830114921-1') == '830114921-1'

    with pytest.raises(ValueError, match='dígito de verificación incorrecto'):
        validar_nit('900373115-4')


def test_C4_validar_nit_rechaza_vacio_con_letras_sin_guion_y_mas_de_15_digitos():
    with pytest.raises(ValueError, match='vacío') as excinfo_vacio:
        validar_nit('')
    assert 'dígito de verificación incorrecto' not in str(excinfo_vacio.value)

    with pytest.raises(ValueError, match='letras') as excinfo_letras:
        validar_nit('900A73115-3')
    assert 'dígito de verificación incorrecto' not in str(excinfo_letras.value)

    with pytest.raises(ValueError, match='guion') as excinfo_sin_guion:
        validar_nit('9003731153')
    assert 'dígito de verificación incorrecto' not in str(excinfo_sin_guion.value)

    with pytest.raises(ValueError, match='más de 15 dígitos') as excinfo_mas_15:
        validar_nit('1234567890123456-1')
    assert 'dígito de verificación incorrecto' not in str(excinfo_mas_15.value)
