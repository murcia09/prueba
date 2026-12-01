from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from typing import Any

_TARIFAS_PERMITIDAS = {0, 5, 19}


def _redondear_peso(valor: Decimal) -> int:
    return int(valor.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def _validar_linea(linea: dict[str, Any], indice: int) -> None:
    if not isinstance(linea, dict):
        raise ValueError(f"La línea {indice} de la factura es inválida")

    descripcion = linea.get("descripcion")
    cantidad = linea.get("cantidad")
    precio_unitario_sin_iva = linea.get("precio_unitario_sin_iva")
    tarifa_iva = linea.get("tarifa_iva")

    if not isinstance(descripcion, str) or not descripcion.strip():
        raise ValueError(f"La línea {indice} debe incluir una descripción")
    if not isinstance(cantidad, int) or cantidad <= 0:
        raise ValueError(f"La línea {indice} tiene una cantidad inválida")
    if not isinstance(precio_unitario_sin_iva, int) or precio_unitario_sin_iva < 0:
        raise ValueError(f"La línea {indice} tiene un precio unitario inválido")
    if tarifa_iva not in _TARIFAS_PERMITIDAS:
        raise ValueError(f"La línea {indice} tiene una tarifa de IVA inválida")


def calcular_totales_factura(lineas: list[dict[str, Any]]) -> dict[str, Any]:
    """Calcula subtotal, IVA por tarifa, IVA total y total de una factura."""
    if not isinstance(lineas, list):
        raise ValueError("La factura debe recibir una lista de líneas")
    if not lineas:
        raise ValueError("La factura no tiene líneas")

    subtotal = 0
    bases_por_tarifa: dict[int, int] = {}

    for indice, linea in enumerate(lineas, start=1):
        _validar_linea(linea, indice)
        cantidad = linea["cantidad"]
        precio_unitario_sin_iva = linea["precio_unitario_sin_iva"]
        tarifa_iva = linea["tarifa_iva"]

        base = cantidad * precio_unitario_sin_iva
        subtotal += base
        bases_por_tarifa[tarifa_iva] = bases_por_tarifa.get(tarifa_iva, 0) + base

    iva_por_tarifa = {
        tarifa: _redondear_peso(Decimal(base) * Decimal(tarifa) / Decimal(100))
        for tarifa, base in sorted(bases_por_tarifa.items())
    }
    iva_total = sum(iva_por_tarifa.values())

    return {
        "subtotal": subtotal,
        "iva_por_tarifa": iva_por_tarifa,
        "iva_total": iva_total,
        "total": subtotal + iva_total,
    }
