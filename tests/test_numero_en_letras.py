import pytest

from facturacion.numero_en_letras import numero_a_letras


@pytest.mark.parametrize(
    "valor, esperado",
    [
        (0, "CERO PESOS M/CTE"),
        (1, "UN PESO M/CTE"),
        (21, "VEINTIÚN PESOS M/CTE"),
        (100, "CIEN PESOS M/CTE"),
        (101, "CIENTO UN PESOS M/CTE"),
        (1000, "MIL PESOS M/CTE"),
        (21000, "VEINTIÚN MIL PESOS M/CTE"),
        (1000000, "UN MILLÓN DE PESOS M/CTE"),
        (1200000, "UN MILLÓN DOSCIENTOS MIL PESOS M/CTE"),
        (2500000, "DOS MILLONES QUINIENTOS MIL PESOS M/CTE"),
    ],
)
def test_C1_convierte_enteros_a_letras_con_sufijo_monetario_correcto(valor, esperado):
    assert numero_a_letras(valor) == esperado


@pytest.mark.parametrize("valor, mensaje", [(-1, "fuera de rango"), (1000000000, "fuera de rango")])
def test_C2_rechaza_valores_fuera_de_rango_con_valorerror_y_mensaje_claro(valor, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        numero_a_letras(valor)


def test_C3_usa_mayusculas_y_singular_peso_en_uno():
    resultado_uno = numero_a_letras(1)
    resultado_dos = numero_a_letras(2)

    assert resultado_uno == resultado_uno.upper()
    assert resultado_dos == resultado_dos.upper()
    assert resultado_uno.endswith("PESO M/CTE")
    assert resultado_dos.endswith("PESOS M/CTE")


def test_C4_millones_exactos_llevan_de_pero_con_miles_o_centenas_despues_no():
    assert numero_a_letras(1000000) == "UN MILLÓN DE PESOS M/CTE"
    assert numero_a_letras(2000000) == "DOS MILLONES DE PESOS M/CTE"
    assert numero_a_letras(1200000) == "UN MILLÓN DOSCIENTOS MIL PESOS M/CTE"
    assert numero_a_letras(2500000) == "DOS MILLONES QUINIENTOS MIL PESOS M/CTE"
