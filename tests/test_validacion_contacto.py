import pytest

from facturacion.contacto import validar_contacto


def test_C1_validar_contacto_normaliza_celular_colombiano_con_prefijo_y_separadores():
    resultado = validar_contacto(celular='+57 300-123-4567')

    assert resultado == {'celular': '3001234567'}


def test_C2_validar_contacto_normaliza_correo_quita_espacios_y_pasa_a_minusculas():
    resultado = validar_contacto(correo=' Ana.Perez@Correo.COM ')

    assert resultado == {'correo': 'ana.perez@correo.com'}


def test_C3_validar_contacto_rechaza_cuando_no_se_aporta_celular_ni_correo():
    with pytest.raises(ValueError, match='al menos un dato de contacto'):
        validar_contacto()


def test_C4_validar_contacto_identifica_que_el_error_esta_en_el_celular():
    with pytest.raises(ValueError, match='celular'):
        validar_contacto(celular='12345')


def test_C5_validar_contacto_identifica_que_el_error_esta_en_el_correo():
    with pytest.raises(ValueError, match='correo'):
        validar_contacto(correo='ana@@correo.com')


def test_C6_validar_contacto_informa_celular_y_correo_cuando_ambos_son_invalidos():
    with pytest.raises(ValueError) as excinfo:
        validar_contacto(celular='12345', correo='ana@@correo.com')

    mensaje = str(excinfo.value).lower()
    assert 'celular' in mensaje
    assert 'correo' in mensaje
