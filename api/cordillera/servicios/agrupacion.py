"""Operación de agrupacion."""

from ..dominio.agrupacion import admite, normalizar, rechazado
from ..infraestructura.planes import Plan, registrar


def preparar(orden: str) -> dict:
    return registrar(Plan("consulta", orden))


def previsualizar(entrada: str) -> dict:
    orden = normalizar(entrada)
    if not admite(orden):
        return rechazado()
    return preparar(orden)


def confirmar(entrada: str) -> dict:
    orden = normalizar(entrada)
    if not admite(orden):
        return rechazado()
    return preparar(orden)

