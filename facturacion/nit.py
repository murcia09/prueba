from __future__ import annotations

import re

_PESOS_DIAN = (71, 67, 59, 53, 47, 43, 41, 37, 29, 23, 19, 17, 13, 7, 3)
_NIT_RE = re.compile(r"^\s*(?P<num>[0-9][0-9\.\s]*[0-9]|[0-9])\s*-(?P<dv>[0-9])\s*$")


def _normalizar_numero(numero: str) -> str:
    return re.sub(r"[\.\s]", "", numero)


def calcular_digito_verificacion(numero: str) -> int:
    """Calcula el dígito de verificación DIAN para un número de NIT."""
    if not isinstance(numero, str):
        raise ValueError("El número del NIT debe ser texto")

    limpio = numero.strip()
    if not limpio:
        raise ValueError("El número del NIT está vacío")
    if re.search(r"[A-Za-z]", limpio):
        raise ValueError("El número del NIT contiene letras")
    if len(_normalizar_numero(limpio)) > 15:
        raise ValueError("El número del NIT tiene más de 15 dígitos")

    digitos = _normalizar_numero(limpio)
    if not digitos.isdigit():
        raise ValueError("El número del NIT contiene caracteres inválidos")

    pesos = _PESOS_DIAN[-len(digitos):]
    total = sum(int(d) * peso for d, peso in zip(digitos, pesos))
    residuo = total % 11
    if residuo in (0, 1):
        return residuo
    return 11 - residuo


def validar_nit(nit: str) -> str:
    """Valida y normaliza un NIT completo en formato numero-digito."""
    if not isinstance(nit, str):
        raise ValueError("El NIT debe ser texto")

    texto = nit.strip()
    if not texto:
        raise ValueError("El NIT está vacío")
    if re.search(r"[A-Za-z]", texto):
        raise ValueError("El NIT contiene letras")
    if "-" not in texto:
        raise ValueError("El NIT debe incluir guion")

    partes = texto.split("-")
    if len(partes) != 2:
        raise ValueError("El NIT debe tener un solo guion")

    numero_crudo, dv_crudo = partes
    numero = _normalizar_numero(numero_crudo)
    dv = dv_crudo.strip()

    if not numero:
        raise ValueError("El NIT está vacío")
    if len(numero) > 15:
        raise ValueError("El NIT tiene más de 15 dígitos")
    if not numero.isdigit():
        raise ValueError("El NIT contiene caracteres inválidos")
    if not dv.isdigit() or len(dv) != 1:
        raise ValueError("El dígito de verificación es inválido")

    esperado = calcular_digito_verificacion(numero)
    recibido = int(dv)
    if recibido != esperado:
        raise ValueError("dígito de verificación incorrecto")

    return f"{numero}-{recibido}"
