import pytest

from facturacion.cuadre_caja import Movimiento, ResultadoCuadre, Turno, cuadrar_caja


def test_C1_calcula_efectivo_esperado_solo_con_movimientos_en_efectivo():
    turno = Turno(
        base_inicial=1000,
        movimientos=[
            Movimiento(tipo="venta", medio_pago="efectivo", valor=200),
            Movimiento(tipo="devolucion", medio_pago="efectivo", valor=50),
            Movimiento(tipo="retiro", medio_pago="efectivo", valor=100),
            Movimiento(tipo="venta", medio_pago="tarjeta", valor=999),
            Movimiento(tipo="devolucion", medio_pago="transferencia", valor=888),
        ],
    )

    resultado = cuadrar_caja(turno, contado=1050)

    assert isinstance(resultado, ResultadoCuadre)
    assert resultado.esperado == 1050
    assert resultado.contado == 1050
    assert resultado.diferencia == 0
    assert resultado.estado == "cuadra"
    assert resultado.diferencia_absoluta == 0


def test_C2_clasifica_sobrante_faltante_y_cuadra_con_la_diferencia_correcta():
    turno = Turno(
        base_inicial=1000,
        movimientos=[Movimiento(tipo="venta", medio_pago="efectivo", valor=100)],
    )

    resultado_sobrante = cuadrar_caja(turno, contado=1200)
    assert resultado_sobrante.esperado == 1100
    assert resultado_sobrante.diferencia == 100
    assert resultado_sobrante.diferencia_absoluta == 100
    assert resultado_sobrante.estado == "sobrante"

    resultado_faltante = cuadrar_caja(turno, contado=900)
    assert resultado_faltante.esperado == 1100
    assert resultado_faltante.diferencia == -200
    assert resultado_faltante.diferencia_absoluta == 200
    assert resultado_faltante.estado == "faltante"

    resultado_cuadra = cuadrar_caja(turno, contado=1100)
    assert resultado_cuadra.esperado == 1100
    assert resultado_cuadra.diferencia == 0
    assert resultado_cuadra.diferencia_absoluta == 0
    assert resultado_cuadra.estado == "cuadra"


def test_C3_aplica_tolerancia_por_defecto_cero_y_cuadra_si_la_diferencia_absoluta_no_la_supera():
    turno = Turno(base_inicial=1000, movimientos=[])

    resultado_con_tolerancia = cuadrar_caja(turno, contado=1002, tolerancia=2)
    assert resultado_con_tolerancia.esperado == 1000
    assert resultado_con_tolerancia.diferencia == 2
    assert resultado_con_tolerancia.diferencia_absoluta == 2
    assert resultado_con_tolerancia.estado == "cuadra"

    resultado_supera_tolerancia = cuadrar_caja(turno, contado=1003, tolerancia=2)
    assert resultado_supera_tolerancia.esperado == 1000
    assert resultado_supera_tolerancia.diferencia == 3
    assert resultado_supera_tolerancia.diferencia_absoluta == 3
    assert resultado_supera_tolerancia.estado == "sobrante"

    resultado_sin_tolerancia = cuadrar_caja(turno, contado=1002)
    assert resultado_sin_tolerancia.esperado == 1000
    assert resultado_sin_tolerancia.diferencia == 2
    assert resultado_sin_tolerancia.diferencia_absoluta == 2
    assert resultado_sin_tolerancia.estado == "sobrante"


def test_C4_rechaza_movimiento_con_valor_negativo_con_mensaje_que_lo_identifica():
    turno = Turno(
        base_inicial=1000,
        movimientos=[Movimiento(tipo="venta", medio_pago="efectivo", valor=-1)],
    )

    with pytest.raises(ValueError, match="valor negativo"):
        cuadrar_caja(turno, contado=1000)


def test_C4_rechaza_movimiento_con_tipo_desconocido_con_mensaje_que_lo_identifica():
    turno = Turno(
        base_inicial=1000,
        movimientos=[Movimiento(tipo="promocion", medio_pago="efectivo", valor=10)],
    )

    with pytest.raises(ValueError, match="tipo.*promocion|promocion.*tipo"):
        cuadrar_caja(turno, contado=1000)


def test_C4_rechaza_movimiento_con_medio_de_pago_desconocido_con_mensaje_que_lo_identifica():
    turno = Turno(
        base_inicial=1000,
        movimientos=[Movimiento(tipo="venta", medio_pago="bitcoin", valor=10)],
    )

    with pytest.raises(ValueError, match="medio de pago.*bitcoin|bitcoin.*medio de pago"):
        cuadrar_caja(turno, contado=1000)
