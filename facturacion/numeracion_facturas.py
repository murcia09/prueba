from __future__ import annotations

from dataclasses import dataclass
from datetime import date
import math


@dataclass(frozen=True)
class NumeracionFactura:
    numero: str
    aviso: str | None


class NumeradorFacturas:
    def __init__(self, prefijo: str, numero_inicial: int, numero_final: int, fecha_vencimiento: date) -> None:
        if not isinstance(prefijo, str):
            raise ValueError("El prefijo debe ser texto")
        if not prefijo.strip():
            raise ValueError("El prefijo está vacío")
        if not isinstance(numero_inicial, int) or not isinstance(numero_final, int):
            raise ValueError("Los números del rango deben ser enteros")
        if numero_inicial > numero_final:
            raise ValueError("El número inicial no puede ser mayor que el número final")
        if not isinstance(fecha_vencimiento, date):
            raise ValueError("La fecha de vencimiento debe ser una fecha")

        self._prefijo = prefijo.strip()
        self._numero_inicial = numero_inicial
        self._numero_final = numero_final
        self._fecha_vencimiento = fecha_vencimiento
        self._siguiente_numero = numero_inicial
        self._total_numeros = numero_final - numero_inicial + 1
        self._umbral_aviso = math.ceil(self._total_numeros * 0.1)

    def siguiente(self, fecha_hoy: date) -> NumeracionFactura:
        if not isinstance(fecha_hoy, date):
            raise ValueError("La fecha de hoy debe ser una fecha")
        if fecha_hoy > self._fecha_vencimiento:
            raise ValueError("La resolución vencida no permite entregar más números")
        if self._siguiente_numero > self._numero_final:
            raise ValueError("El rango agotado no permite entregar más números")

        numero_entregado = self._siguiente_numero
        self._siguiente_numero += 1

        restantes = self._numero_final - self._siguiente_numero + 1
        aviso = None
        if self._total_numeros >= 10 and restantes <= self._umbral_aviso:
            plural = "número" if restantes == 1 else "números"
            aviso = f"Quedan {restantes} {plural} por entregar"

        return NumeracionFactura(numero=f"{self._prefijo}-{numero_entregado}", aviso=aviso)
