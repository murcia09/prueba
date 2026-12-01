from __future__ import annotations

import re


def _normalizar_celular(celular: str) -> str:
    texto = celular.strip()
    texto = re.sub(r"^(?:\+57|57)[\s-]*", "", texto)
    texto = re.sub(r"[\s-]", "", texto)

    if not texto.isdigit():
        raise ValueError("El celular contiene caracteres inválidos")
    if len(texto) != 10:
        raise ValueError("El celular debe tener 10 dígitos")
    if not texto.startswith("3"):
        raise ValueError("El celular debe empezar por 3")
    return texto


def _normalizar_correo(correo: str) -> str:
    texto = correo.strip().lower()

    if " " in texto:
        raise ValueError("El correo no puede contener espacios")
    if texto.count("@") != 1:
        raise ValueError("El correo debe tener una sola @")

    usuario, dominio = texto.split("@")
    if not usuario:
        raise ValueError("El correo debe tener texto antes de la @")
    if "." not in dominio:
        raise ValueError("El correo debe tener un dominio con al menos un punto")
    if dominio.startswith(".") or dominio.endswith("."):
        raise ValueError("El correo debe tener un dominio válido")
    if any(parte == "" for parte in dominio.split(".")):
        raise ValueError("El correo debe tener un dominio válido")
    return texto


def validar_contacto(*, celular: str | None = None, correo: str | None = None) -> dict[str, str]:
    """Valida y normaliza los datos de contacto del cliente."""
    errores: list[str] = []
    resultado: dict[str, str] = {}

    if celular is not None:
        try:
            resultado["celular"] = _normalizar_celular(celular)
        except ValueError as exc:
            errores.append(f"celular: {exc}")

    if correo is not None:
        try:
            resultado["correo"] = _normalizar_correo(correo)
        except ValueError as exc:
            errores.append(f"correo: {exc}")

    if celular is None and correo is None:
        raise ValueError("Se requiere al menos un dato de contacto")
    if errores:
        raise ValueError("; ".join(errores))

    return resultado
