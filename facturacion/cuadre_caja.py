from __future__ import annotations

from dataclasses import dataclass


_MOVIMIENTOS_VALIDOS = {"venta", "devolucion", "retiro"}
_MEDIOS_VALIDOS = {"efectivo", "tarjeta", "transferencia"}


@dataclass(frozen=True)
class Movimiento:
    tipo: str
    medio_pago: str
    valor: int


@dataclass(frozen=True)
class Turno:
    base_inicial: int
    movimientos: list[Movimiento]


@dataclass(frozen=True)
class ResultadoCuadre:
    esperado: int
    contado: int
    diferencia: int
    estado: str
    diferencia_absoluta: int


def _validar_movimiento(movimiento: Movimiento) -> int:
    if movimiento.valor < 0:
        raise ValueError("El movimiento tiene valor negativo")

    if movimiento.tipo not in _MOVIMIENTOS_VALIDOS:
        raise ValueError(f"Tipo de movimiento desconocido: {movimiento.tipo}")

    if movimiento.medio_pago not in _MEDIOS_VALIDOS:
        raise ValueError(f"Medio de pago desconocido: {movimiento.medio_pago}")

    if movimiento.medio_pago != "efectivo":
        return 0

    if movimiento.tipo == "venta":
        return movimiento.valor
    if movimiento.tipo == "devolucion":
        return -movimiento.valor
    return -movimiento.valor


def cuadrar_caja(turno: Turno, contado: int, *, tolerancia: int = 0) -> ResultadoCuadre:
    esperado = turno.base_inicial
    for movimiento in turno.movimientos:
        esperado += _validar_movimiento(movimiento)

    diferencia = contado - esperado
    diferencia_absoluta = abs(diferencia)

    if diferencia_absoluta <= tolerancia:
        estado = "cuadra"
    elif diferencia > 0:
        estado = "sobrante"
    else:
        estado = "faltante"

    return ResultadoCuadre(
        esperado=esperado,
        contado=contado,
        diferencia=diferencia,
        estado=estado,
        diferencia_absoluta=diferencia_absoluta,
    )
