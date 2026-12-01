from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP


def _a_entero_redondeado(valor) -> int:
    if isinstance(valor, bool):
        raise TypeError("El valor debe ser numérico")

    try:
        decimal_valor = Decimal(str(valor))
    except Exception as exc:
        raise TypeError("El valor debe ser numérico") from exc

    return int(decimal_valor.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def _formatear_entero_con_puntos(valor_entero: int) -> str:
    return f"{abs(valor_entero):,}".replace(",", ".")


def formatear_pesos(valor, *, incluir_simbolo: bool = True) -> str:
    """Formatea un valor monetario como pesos colombianos."""
    valor_entero = _a_entero_redondeado(valor)
    numero_formateado = _formatear_entero_con_puntos(valor_entero)

    if not incluir_simbolo:
        return numero_formateado

    if valor_entero < 0:
        return f"-$ {numero_formateado}"
    return f"$ {numero_formateado}"
