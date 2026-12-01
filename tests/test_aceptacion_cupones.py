from datetime import date

import pytest

from facturacion.cupones import AplicacionCupon, Cupon, CuponInvalidoError, aplicar_cupon


def test_C1_aplica_un_cupon_con_sus_datos_minimos_y_usa_fecha_actual_como_entrada():
    cupon = Cupon(
        codigo="NAVIDAD10",
        tipo="porcentaje",
        valor=10,
        compra_minima=1000,
        fecha_vencimiento=date(2026, 12, 1),
    )

    resultado = aplicar_cupon(cupon, total_compra=2000, fecha_actual=date(2026, 12, 1))

    assert isinstance(resultado, AplicacionCupon)
    assert resultado.descuento_aplicado == 200
    assert resultado.total_final == 1800
    assert resultado.codigo_normalizado == "navidad10"


def test_C2_el_codigo_del_cupon_se_compara_sin_distinguir_mayusculas_de_minusculas():
    cupon = Cupon(
        codigo="NAVIDAD10",
        tipo="porcentaje",
        valor=10,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    resultado = aplicar_cupon(cupon, total_compra=1500, fecha_actual=date(2026, 12, 1))

    assert resultado.descuento_aplicado == 150
    assert resultado.total_final == 1350
    assert resultado.codigo_normalizado == "navidad10"


def test_C3_en_cupones_de_porcentaje_el_descuento_se_redondea_hacia_abajo_al_peso():
    cupon = Cupon(
        codigo="DESCUENTO10",
        tipo="porcentaje",
        valor=10,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    resultado = aplicar_cupon(cupon, total_compra=1999, fecha_actual=date(2026, 12, 1))

    assert resultado.descuento_aplicado == 199
    assert resultado.total_final == 1800


def test_C3_rechaza_cupones_de_porcentaje_con_valor_fuera_de_rango():
    cupon_cero = Cupon(
        codigo="DESCUENTO0",
        tipo="porcentaje",
        valor=0,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )
    cupon_mayor = Cupon(
        codigo="DESCUENTO101",
        tipo="porcentaje",
        valor=101,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    with pytest.raises(CuponInvalidoError):
        aplicar_cupon(cupon_cero, total_compra=1000, fecha_actual=date(2026, 12, 1))

    with pytest.raises(CuponInvalidoError):
        aplicar_cupon(cupon_mayor, total_compra=1000, fecha_actual=date(2026, 12, 1))


def test_C4_en_cupones_de_valor_fijo_el_descuento_no_supera_el_total_de_la_compra():
    cupon = Cupon(
        codigo="FIJO8000",
        tipo="valor_fijo",
        valor=8000,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    resultado = aplicar_cupon(cupon, total_compra=5000, fecha_actual=date(2026, 12, 1))

    assert resultado.descuento_aplicado == 5000
    assert resultado.total_final == 0


def test_C4_en_cupones_de_valor_fijo_si_el_valor_es_menor_se_aplica_completo():
    cupon = Cupon(
        codigo="FIJO1200",
        tipo="valor_fijo",
        valor=1200,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    resultado = aplicar_cupon(cupon, total_compra=5000, fecha_actual=date(2026, 12, 1))

    assert resultado.descuento_aplicado == 1200
    assert resultado.total_final == 3800


def test_C5_si_la_compra_es_menor_que_la_minima_el_cupon_se_rechaza_con_monto_pendiente():
    cupon = Cupon(
        codigo="MIN10000",
        tipo="valor_fijo",
        valor=1000,
        compra_minima=10000,
        fecha_vencimiento=date(2026, 12, 31),
    )

    with pytest.raises(CuponInvalidoError, match="3000") as excinfo:
        aplicar_cupon(cupon, total_compra=7000, fecha_actual=date(2026, 12, 1))

    assert "10000" in str(excinfo.value)


def test_C6_el_cupon_vale_hasta_el_final_del_dia_de_vencimiento_y_luego_se_rechaza():
    cupon = Cupon(
        codigo="VENCEHOY",
        tipo="valor_fijo",
        valor=500,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 1),
    )

    resultado = aplicar_cupon(cupon, total_compra=2000, fecha_actual=date(2026, 12, 1))
    assert resultado.descuento_aplicado == 500
    assert resultado.total_final == 1500

    with pytest.raises(CuponInvalidoError, match="vencid"):
        aplicar_cupon(cupon, total_compra=2000, fecha_actual=date(2026, 12, 2))
