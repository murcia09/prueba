import pytest

from facturacion.contacto import validar_contacto


def test_validar_contacto_acepta_prefijo_57_con_guion_y_lo_normaliza():
    resultado = validar_contacto(celular='57-300-123-4567')

    assert resultado == {'celular': '3001234567'}


@pytest.mark.parametrize(
    'celular',
    [
        '+57-300-123-4567',
        '57 300 123 4567',
    ],
)
def test_validar_contacto_acepta_prefijos_internacionales_con_separadores_mixtos(celular):
    resultado = validar_contacto(celular=celular)

    assert resultado == {'celular': '3001234567'}
