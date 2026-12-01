from datetime import date

import pytest

from facturacion.cupones import AplicacionCupon, Cupon, CuponInvalidoError, aplicar_cupon


def test_aplicar_cupon_porcentaje_calcula_descuento_y_normaliza_codigo():
    cupon = Cupon(
        codigo="  NAVIDAD10  ",
        tipo="porcentaje",
        valor=10,
        compra_minima=1000,
        fecha_vencimiento=date(2026, 12, 31),
    )

    resultado = aplicar_cupon(cupon, total_compra=1999, fecha_actual=date(2026, 12, 1))

    assert isinstance(resultado, AplicacionCupon)
    assert resultado.descuento_aplicado == 199
    assert resultado.total_final == 1800
    assert resultado.codigo_normalizado == "navidad10"


def test_aplicar_cupon_valor_fijo_no_deja_total_negativo():
    cupon = Cupon(
        codigo="FESTIVO",
        tipo="valor_fijo",
        valor=8000,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    resultado = aplicar_cupon(cupon, total_compra=5000, fecha_actual=date(2026, 12, 1))

    assert resultado.descuento_aplicado == 5000
    assert resultado.total_final == 0


def test_aplicar_cupon_acepta_compra_igual_a_compra_minima():
    cupon = Cupon(
        codigo="MINIMO",
        tipo="valor_fijo",
        valor=250,
        compra_minima=5000,
        fecha_vencimiento=date(2026, 12, 31),
    )

    resultado = aplicar_cupon(cupon, total_compra=5000, fecha_actual=date(2026, 12, 1))

    assert resultado.descuento_aplicado == 250
    assert resultado.total_final == 4750


def test_aplicar_cupon_rechaza_por_vencimiento_el_dia_siguiente():
    cupon = Cupon(
        codigo="VENCEHOY",
        tipo="porcentaje",
        valor=20,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 1),
    )

    with pytest.raises(CuponInvalidoError, match="vencid"):
        aplicar_cupon(cupon, total_compra=1000, fecha_actual=date(2026, 12, 2))


def test_aplicar_cupon_rechaza_si_no_alcanza_compra_minima_e_indica_faltante():
    cupon = Cupon(
        codigo="MIN10000",
        tipo="valor_fijo",
        valor=1000,
        compra_minima=10000,
        fecha_vencimiento=date(2026, 12, 31),
    )

    with pytest.raises(CuponInvalidoError, match="Faltan 3000") as excinfo:
        aplicar_cupon(cupon, total_compra=7000, fecha_actual=date(2026, 12, 1))

    assert "10000" in str(excinfo.value)


def test_aplicar_cupon_rechaza_porcentaje_fuera_de_rango():
    cupon = Cupon(
        codigo="PROMO0",
        tipo="porcentaje",
        valor=0,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    with pytest.raises(CuponInvalidoError, match="entre 1 y 100"):
        aplicar_cupon(cupon, total_compra=1000, fecha_actual=date(2026, 12, 1))


def test_aplicar_cupon_rechaza_tipo_invalido():
    cupon = Cupon(
        codigo="PROMO",
        tipo="desconocido",
        valor=10,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    with pytest.raises(CuponInvalidoError, match="tipo de cupón es inválido"):
        aplicar_cupon(cupon, total_compra=1000, fecha_actual=date(2026, 12, 1))


def test_aplicar_cupon_rechaza_total_compra_negativo():
    cupon = Cupon(
        codigo="PROMO",
        tipo="valor_fijo",
        valor=10,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    with pytest.raises(CuponInvalidoError, match="no puede ser negativo"):
        aplicar_cupon(cupon, total_compra=-1, fecha_actual=date(2026, 12, 1))


def test_aplicar_cupon_rechaza_fecha_actual_invalida():
    cupon = Cupon(
        codigo="PROMO",
        tipo="valor_fijo",
        valor=10,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    with pytest.raises(CuponInvalidoError, match="fecha actual es inválida"):
        aplicar_cupon(cupon, total_compra=1000, fecha_actual="2026-12-01")


def test_aplicar_cupon_rechaza_cupon_sin_codigo_o_con_codigo_en_blanco():
    cupon = Cupon(
        codigo="   ",
        tipo="valor_fijo",
        valor=10,
        compra_minima=0,
        fecha_vencimiento=date(2026, 12, 31),
    )

    with pytest.raises(CuponInvalidoError, match="código del cupón es inválido"):
        aplicar_cupon(cupon, total_compra=1000, fecha_actual=date(2026, 12, 1))


def test_aplicar_cupon_rechaza_fecha_vencimiento_invalida():
    cupon = Cupon(
        codigo="PROMO",
        tipo="valor_fijo",
        valor=10,
        compra_minima=0,
        fecha_vencimiento="2026-12-31",
    )

    with pytest.raises(CuponInvalidoError, match="fecha de vencimiento es inválida"):
        aplicar_cupon(cupon, total_compra=1000, fecha_actual=date(2026, 12, 1))
