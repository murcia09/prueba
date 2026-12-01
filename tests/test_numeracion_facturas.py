from datetime import date

import pytest

from facturacion.numeracion_facturas import NumeracionFactura, NumeradorFacturas


def test_C1_la_primera_factura_empieza_en_el_numero_inicial_con_prefijo():
    numerador = NumeradorFacturas(
        prefijo="FE",
        numero_inicial=1001,
        numero_final=1003,
        fecha_vencimiento=date(2026, 12, 31),
    )

    resultado = numerador.siguiente(date(2026, 12, 1))

    assert isinstance(resultado, NumeracionFactura)
    assert resultado.numero == "FE-1001"
    assert resultado.aviso is None


def test_C2_las_llamadas_consecutivas_entregan_numeros_secuenciales_sin_saltos():
    numerador = NumeradorFacturas(
        prefijo="FE",
        numero_inicial=1001,
        numero_final=1003,
        fecha_vencimiento=date(2026, 12, 31),
    )

    primera = numerador.siguiente(date(2026, 12, 1))
    segunda = numerador.siguiente(date(2026, 12, 1))
    tercera = numerador.siguiente(date(2026, 12, 1))

    assert [primera.numero, segunda.numero, tercera.numero] == ["FE-1001", "FE-1002", "FE-1003"]
    assert primera.aviso is None
    assert segunda.aviso is None
    assert tercera.aviso is None


def test_C3_cuando_el_rango_se_agota_el_siguiente_pedido_lanza_error_con_mensaje():
    numerador = NumeradorFacturas(
        prefijo="FE",
        numero_inicial=1001,
        numero_final=1001,
        fecha_vencimiento=date(2026, 12, 31),
    )

    primera = numerador.siguiente(date(2026, 12, 1))

    assert primera.numero == "FE-1001"
    assert primera.aviso is None

    with pytest.raises(ValueError, match="rango agotado"):
        numerador.siguiente(date(2026, 12, 1))


def test_C4_cuando_queda_el_10_por_ciento_o_menos_entrega_aviso_con_los_restantes():
    numerador = NumeradorFacturas(
        prefijo="FE",
        numero_inicial=1,
        numero_final=10,
        fecha_vencimiento=date(2026, 12, 31),
    )

    resultados = [numerador.siguiente(date(2026, 12, 1)) for _ in range(10)]

    assert [resultado.numero for resultado in resultados[:8]] == [
        "FE-1",
        "FE-2",
        "FE-3",
        "FE-4",
        "FE-5",
        "FE-6",
        "FE-7",
        "FE-8",
    ]
    assert all(resultado.aviso is None for resultado in resultados[:8])
    assert resultados[8].numero == "FE-9"
    assert resultados[8].aviso == "Quedan 1 número por entregar"
    assert resultados[9].numero == "FE-10"
    assert resultados[9].aviso == "Quedan 0 números por entregar"


def test_C5_si_la_resolucion_esta_vencida_el_pedido_se_rechaza_aunque_haya_numeros():
    numerador = NumeradorFacturas(
        prefijo="FE",
        numero_inicial=1001,
        numero_final=1003,
        fecha_vencimiento=date(2026, 11, 30),
    )

    with pytest.raises(ValueError, match="resolución vencida"):
        numerador.siguiente(date(2026, 12, 1))
