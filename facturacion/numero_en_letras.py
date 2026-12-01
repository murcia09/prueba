from __future__ import annotations

UNIDADES = {
    0: "CERO",
    1: "UN",
    2: "DOS",
    3: "TRES",
    4: "CUATRO",
    5: "CINCO",
    6: "SEIS",
    7: "SIETE",
    8: "OCHO",
    9: "NUEVE",
}

ESPECIALES_10_29 = {
    10: "DIEZ",
    11: "ONCE",
    12: "DOCE",
    13: "TRECE",
    14: "CATORCE",
    15: "QUINCE",
    16: "DIECISÉIS",
    17: "DIECISIETE",
    18: "DIECIOCHO",
    19: "DIECINUEVE",
    20: "VEINTE",
    21: "VEINTIÚN",
    22: "VEINTIDÓS",
    23: "VEINTITRÉS",
    24: "VEINTICUATRO",
    25: "VEINTICINCO",
    26: "VEINTISÉIS",
    27: "VEINTISIETE",
    28: "VEINTIOCHO",
    29: "VEINTINUEVE",
}

DECENAS = {
    3: "TREINTA",
    4: "CUARENTA",
    5: "CINCUENTA",
    6: "SESENTA",
    7: "SETENTA",
    8: "OCHENTA",
    9: "NOVENTA",
}

CENTENAS = {
    1: "CIENTO",
    2: "DOSCIENTOS",
    3: "TRESCIENTOS",
    4: "CUATROCIENTOS",
    5: "QUINIENTOS",
    6: "SEISCIENTOS",
    7: "SETECIENTOS",
    8: "OCHOCIENTOS",
    9: "NOVECIENTOS",
}

MAXIMO = 999_999_999


def _convertir_menor_1000(valor: int) -> str:
    if valor < 30:
        return ESPECIALES_10_29[valor]

    centenas = valor // 100
    resto = valor % 100
    partes: list[str] = []

    if valor == 100:
        return "CIEN"

    if centenas:
        partes.append(CENTENAS[centenas])

    if resto:
        if resto in ESPECIALES_10_29:
            partes.append(ESPECIALES_10_29[resto])
        else:
            decena = resto // 10
            unidad = resto % 10
            texto_decena = DECENAS[decena]
            if unidad:
                partes.append(f"{texto_decena} Y {UNIDADES[unidad]}")
            else:
                partes.append(texto_decena)

    return " ".join(partes)


def _convertir_menor_un_millon(valor: int) -> str:
    miles = valor // 1000
    resto = valor % 1000
    partes: list[str] = []

    if miles:
        if miles == 1:
            partes.append("MIL")
        else:
            partes.append(f"{_convertir_menor_1000(miles)} MIL")

    if resto:
        partes.append(_convertir_menor_1000(resto))

    return " ".join(partes) if partes else "CERO"


def _convertir_millones(valor: int) -> str:
    millones = valor // 1_000_000
    resto = valor % 1_000_000
    partes: list[str] = []

    if millones == 1:
        partes.append("UN MILLÓN")
    else:
        partes.append(f"{_convertir_menor_1000(millones)} MILLONES")

    if resto:
        partes.append(_convertir_menor_un_millon(resto))

    return " ".join(partes)


def numero_a_letras(valor: int) -> str:
    """Convierte un entero de 0 a 999.999.999 en letras para factura."""
    if not isinstance(valor, int) or isinstance(valor, bool):
        raise ValueError("El valor debe ser un entero")
    if valor < 0 or valor > MAXIMO:
        raise ValueError("El valor está fuera de rango para el conversor")

    if valor == 0:
        return "CERO PESOS M/CTE"

    texto = _convertir_millones(valor) if valor >= 1_000_000 else _convertir_menor_un_millon(valor)
    sufijo = "PESO M/CTE" if valor == 1 else "PESOS M/CTE"

    if valor >= 1_000_000 and valor % 1_000_000 == 0:
        return f"{texto} DE {sufijo}"
    return f"{texto} {sufijo}"
