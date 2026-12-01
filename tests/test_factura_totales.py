import pytest

from facturacion.factura import calcular_totales_factura


def test_C1_rechaza_factura_vacia_con_mensaje_claro():
    with pytest.raises(ValueError, match="vac[ií]a|sin l[ií]neas|no tiene l[ií]neas"):
        calcular_totales_factura([])


@pytest.mark.parametrize(
    "lineas, mensaje",
    [
        ([{"descripcion": "Item", "cantidad": 0, "precio_unitario_sin_iva": 10000, "tarifa_iva": 19}], "cantidad"),
        ([{"descripcion": "Item", "cantidad": 1, "precio_unitario_sin_iva": -1, "tarifa_iva": 19}], "precio"),
        ([{"descripcion": "Item", "cantidad": 1, "precio_unitario_sin_iva": 10000, "tarifa_iva": 7}], "tarifa"),
    ],
)
def test_C2_rechaza_lineas_con_cantidad_precio_o_tarifa_invalidas(lineas, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        calcular_totales_factura(lineas)


def test_C3_calcula_subtotal_como_suma_de_cantidad_por_precio():
    resultado = calcular_totales_factura(
        [
            {"descripcion": "Producto A", "cantidad": 2, "precio_unitario_sin_iva": 10000, "tarifa_iva": 19},
            {"descripcion": "Producto B", "cantidad": 1, "precio_unitario_sin_iva": 5000, "tarifa_iva": 5},
        ]
    )

    assert resultado["subtotal"] == 25000


def test_C4_calcula_iva_por_tarifa_y_redondea_medios_pesos_hacia_arriba():
    resultado = calcular_totales_factura(
        [
            {"descripcion": "Producto A", "cantidad": 2, "precio_unitario_sin_iva": 10000, "tarifa_iva": 19},
            {"descripcion": "Producto B", "cantidad": 1, "precio_unitario_sin_iva": 5000, "tarifa_iva": 5},
            {"descripcion": "Producto C", "cantidad": 1, "precio_unitario_sin_iva": 10, "tarifa_iva": 5},
        ]
    )

    assert resultado["iva_por_tarifa"][19] == 3800
    assert resultado["iva_por_tarifa"][5] == 251


def test_C5_devuelve_desglose_solo_con_tarifas_presentes_y_totales_correctos():
    resultado = calcular_totales_factura(
        [
            {"descripcion": "Producto A", "cantidad": 2, "precio_unitario_sin_iva": 10000, "tarifa_iva": 19},
            {"descripcion": "Producto B", "cantidad": 1, "precio_unitario_sin_iva": 5000, "tarifa_iva": 5},
        ]
    )

    assert resultado["subtotal"] == 25000
    assert resultado["iva_por_tarifa"] == {19: 3800, 5: 250}
    assert resultado["iva_total"] == 4050
    assert resultado["total"] == 29050
    assert 0 not in resultado["iva_por_tarifa"]
