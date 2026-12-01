import pytest

from facturacion import calcular_totales_factura


def test_calcular_totales_factura_acepta_tarifa_cero_y_no_incluye_tarifas_ausentes():
    resultado = calcular_totales_factura(
        [
            {"descripcion": "Exento", "cantidad": 3, "precio_unitario_sin_iva": 1000, "tarifa_iva": 0},
            {"descripcion": "Gravado", "cantidad": 1, "precio_unitario_sin_iva": 2000, "tarifa_iva": 19},
        ]
    )

    assert resultado["subtotal"] == 5000
    assert resultado["iva_por_tarifa"] == {0: 0, 19: 380}
    assert resultado["iva_total"] == 380
    assert resultado["total"] == 5380
    assert 5 not in resultado["iva_por_tarifa"]


def test_calcular_totales_factura_agrupa_bases_de_la_misma_tarifa_antes_de_calcular_iva():
    resultado = calcular_totales_factura(
        [
            {"descripcion": "Linea 1", "cantidad": 1, "precio_unitario_sin_iva": 1000, "tarifa_iva": 19},
            {"descripcion": "Linea 2", "cantidad": 1, "precio_unitario_sin_iva": 1000, "tarifa_iva": 19},
        ]
    )

    assert resultado["subtotal"] == 2000
    assert resultado["iva_por_tarifa"] == {19: 380}
    assert resultado["iva_total"] == 380
    assert resultado["total"] == 2380


def test_calcular_totales_factura_redondea_medios_pesos_hacia_arriba():
    resultado = calcular_totales_factura(
        [
            {"descripcion": "Linea 1", "cantidad": 1, "precio_unitario_sin_iva": 1000, "tarifa_iva": 5},
            {"descripcion": "Linea 2", "cantidad": 1, "precio_unitario_sin_iva": 10, "tarifa_iva": 5},
        ]
    )

    assert resultado["iva_por_tarifa"][5] == 51


@pytest.mark.parametrize(
    "lineas, mensaje",
    [
        (None, "lista de líneas"),
        ({"descripcion": "x"}, "lista de líneas"),
        (["no es una línea"], "línea 1"),
        ([{"cantidad": 1, "precio_unitario_sin_iva": 10, "tarifa_iva": 19}], "descripción"),
        ([{"descripcion": "", "cantidad": 1, "precio_unitario_sin_iva": 10, "tarifa_iva": 19}], "descripción"),
    ],
)
def test_calcular_totales_factura_rechaza_entradas_invalidas(lineas, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        calcular_totales_factura(lineas)


def test_calcular_totales_factura_rechaza_cantidad_no_entera_y_precio_no_entero():
    with pytest.raises(ValueError, match="cantidad"):
        calcular_totales_factura(
            [{"descripcion": "Linea", "cantidad": 1.5, "precio_unitario_sin_iva": 10, "tarifa_iva": 19}]
        )

    with pytest.raises(ValueError, match="precio unitario"):
        calcular_totales_factura(
            [{"descripcion": "Linea", "cantidad": 1, "precio_unitario_sin_iva": 10.5, "tarifa_iva": 19}]
        )
