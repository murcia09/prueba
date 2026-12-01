from __future__ import annotations

from typing import Any


def _normalizar_producto(producto: dict[str, Any]) -> dict[str, Any]:
    codigo = producto["codigo"]
    nombre = producto["nombre"]
    existencia_actual = producto["existencia_actual"]
    existencia_minima = producto["existencia_minima"]

    error_inventario = existencia_actual < 0
    existencia_efectiva = 0 if error_inventario else existencia_actual
    cantidad_sugerida = 2 * existencia_minima - existencia_efectiva

    return {
        "codigo": codigo,
        "nombre": nombre,
        "existencia_actual": existencia_actual,
        "existencia_minima": existencia_minima,
        "cantidad_sugerida": cantidad_sugerida,
        "error_inventario": error_inventario,
    }


def listar_productos_a_pedir(productos: list[dict]) -> list[dict]:
    """Devuelve los productos cuya existencia actual está en o bajo la mínima.

    Cada elemento de salida conserva codigo, nombre, existencia_actual y
    existencia_minima; añade cantidad_sugerida y marca error_inventario para
    indicar existencias negativas.
    """

    productos_a_pedir = []
    for producto in productos:
        existencia_actual = producto["existencia_actual"]
        existencia_minima = producto["existencia_minima"]

        if existencia_minima == 0:
            continue
        if existencia_actual > existencia_minima:
            continue

        productos_a_pedir.append(_normalizar_producto(producto))

    productos_a_pedir.sort(key=lambda item: (-item["cantidad_sugerida"], item["codigo"]))
    return productos_a_pedir
