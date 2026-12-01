from __future__ import annotations

import re

_PESOS_DIAN = (71, 67, 59, 53, 47, 43, 41, 37, 29, 23, 19, 17, 13, 7, 3)


def _normalizar_numero(numero: str) -> str:
    return re.sub(r"[\.\s]", "", numero)


def _validar_numero_base(numero: str) -> str:
    limpio = numero.strip()
    if not limpio:
        raise ValueError("El número del NIT está vacío")
    if re.search(r"[A-Za-z]", limpio):
        raise ValueError("El número del NIT contiene letras")

    digitos = _normalizar_numero(limpio)
    if len(digitos) > 15:
        raise ValueError("El número del NIT tiene más de 15 dígitos")
    if not digitos.isdigit():
        raise ValueError("El número del NIT contiene caracteres inválidos")
    return digitos


def calcular_digito_verificacion(numero: str) -> int:
    """Calcula el dígito de verificación DIAN para un número de NIT."""
    if not isinstance(numero, str):
        raise ValueError("El número del NIT debe ser texto")

    digitos = _validar_numero_base(numero)
    if len(digitos) == 1:
        return int(digitos)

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
    if "-" not in texto:
        raise ValueError("El NIT debe incluir guion")

    partes = texto.split("-")
    if len(partes) != 2:
        raise ValueError("El NIT debe tener un solo guion")

    numero_crudo, dv_crudo = partes
    numero = _validar_numero_base(numero_crudo)
    dv = dv_crudo.strip()

    if not dv.isdigit() or len(dv) != 1:
        raise ValueError("El dígito de verificación es inválido")

    esperado = calcular_digito_verificacion(numero)
    recibido = int(dv)
    if recibido != esperado:
        raise ValueError("dígito de verificación incorrecto")

    return f"{numero}-{recibido}"
