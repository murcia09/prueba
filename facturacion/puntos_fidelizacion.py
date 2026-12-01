from __future__ import annotations

from math import floor


_MULTIPLICADORES = {
    "basico": 1.0,
    "plata": 1.5,
    "oro": 2.0,
}


def _validar_entero_no_negativo(nombre: str, valor: int) -> None:
    if not isinstance(valor, int):
        raise ValueError(f"{nombre} debe ser un entero")
    if valor < 0:
        raise ValueError(f"{nombre} no puede ser negativo")


def _validar_nivel(nivel: str) -> float:
    if not isinstance(nivel, str):
        raise ValueError("El nivel de cliente es inválido")

    nivel_normalizado = nivel.strip().lower()
    if nivel_normalizado not in _MULTIPLICADORES:
        raise ValueError("nivel de cliente inválido")
    return _MULTIPLICADORES[nivel_normalizado]


def calcular_puntos_por_compra(
    total_pagado_pesos: int,
    nivel: str,
    pagado_con_puntos_pesos: int = 0,
) -> int:
    """Calcula los puntos ganados por una compra.

    Solo la parte efectivamente pagada en dinero genera puntos. El total base
    se calcula como piso de pesos_pagados_en_dinero / 1000 y luego se multiplica
    por el nivel del cliente, redondeando hacia abajo el resultado final.
    """
    _validar_entero_no_negativo("total_pagado_pesos", total_pagado_pesos)
    _validar_entero_no_negativo("pagado_con_puntos_pesos", pagado_con_puntos_pesos)
    multiplicador = _validar_nivel(nivel)

    if pagado_con_puntos_pesos > total_pagado_pesos:
        raise ValueError("pagado_con_puntos_pesos no puede superar el total pagado")

    pagado_en_dinero = total_pagado_pesos - pagado_con_puntos_pesos
    puntos_base = pagado_en_dinero // 1000
    return floor(puntos_base * multiplicador)


def ajustar_saldo_por_devolucion(saldo_actual: int, puntos_a_revertir: int) -> int:
    """Resta los puntos de una devolución sin permitir saldo negativo."""
    _validar_entero_no_negativo("saldo_actual", saldo_actual)
    _validar_entero_no_negativo("puntos_a_revertir", puntos_a_revertir)

    return max(0, saldo_actual - puntos_a_revertir)
