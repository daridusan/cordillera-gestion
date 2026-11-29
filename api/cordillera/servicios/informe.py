"""Operación de informe."""

from ..dominio.informe import admite, normalizar, rechazado
from ..infraestructura.planes import Plan, registrar


def preparar(columna: str) -> dict:
    return registrar(Plan("proyeccion", columna))


def previsualizar(entrada: str) -> dict:
    columna = normalizar(entrada)
    if not admite(columna):
        return rechazado()
    return preparar(columna)


def confirmar(entrada: str) -> dict:
    columna = normalizar(entrada)
    if not admite(columna):
        return rechazado()
    return preparar(columna)

