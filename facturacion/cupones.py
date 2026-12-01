from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from math import floor


@dataclass(frozen=True)
class Cupon:
    codigo: str
    tipo: str
    valor: int
    compra_minima: int
    fecha_vencimiento: date


@dataclass(frozen=True)
class AplicacionCupon:
    descuento_aplicado: int
    total_final: int
    codigo_normalizado: str


class CuponInvalidoError(Exception):
    pass


def _validar_entero_no_negativo(nombre: str, valor: int) -> None:
    if not isinstance(valor, int):
        raise CuponInvalidoError(f"{nombre} debe ser un entero")
    if valor < 0:
        raise CuponInvalidoError(f"{nombre} no puede ser negativo")


def _validar_cupon(cupon: Cupon) -> None:
    if not isinstance(cupon, Cupon):
        raise CuponInvalidoError("El cupón es inválido")
    if not isinstance(cupon.codigo, str) or not cupon.codigo.strip():
        raise CuponInvalidoError("El código del cupón es inválido")
    if cupon.tipo not in {"porcentaje", "valor_fijo"}:
        raise CuponInvalidoError("El tipo de cupón es inválido")
    _validar_entero_no_negativo("El valor del cupón", cupon.valor)
    _validar_entero_no_negativo("La compra mínima", cupon.compra_minima)
    if not isinstance(cupon.fecha_vencimiento, date):
        raise CuponInvalidoError("La fecha de vencimiento es inválida")

    if cupon.tipo == "porcentaje" and not (1 <= cupon.valor <= 100):
        raise CuponInvalidoError("El porcentaje del cupón debe estar entre 1 y 100")


def aplicar_cupon(cupon: Cupon, total_compra: int, fecha_actual: date) -> AplicacionCupon:
    _validar_cupon(cupon)
    _validar_entero_no_negativo("El total de compra", total_compra)
    if not isinstance(fecha_actual, date):
        raise CuponInvalidoError("La fecha actual es inválida")

    if fecha_actual > cupon.fecha_vencimiento:
        raise CuponInvalidoError("El cupón está vencido")

    if total_compra < cupon.compra_minima:
        faltante = cupon.compra_minima - total_compra
        raise CuponInvalidoError(
            f"Faltan {faltante} para alcanzar la compra mínima de {cupon.compra_minima}"
        )

    codigo_normalizado = cupon.codigo.strip().lower()

    if cupon.tipo == "porcentaje":
        descuento = floor(total_compra * cupon.valor / 100)
    else:
        descuento = min(cupon.valor, total_compra)

    total_final = total_compra - descuento
    if total_final < 0:
        total_final = 0

    return AplicacionCupon(
        descuento_aplicado=descuento,
        total_final=total_final,
        codigo_normalizado=codigo_normalizado,
    )
