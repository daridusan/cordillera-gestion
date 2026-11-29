"""Operación de busqueda."""

from ..dominio.busqueda import admite, normalizar, rechazado
from ..infraestructura.planes import Plan, registrar


def preparar(ramo: str) -> dict:
    return registrar(Plan("consulta", ramo))


def previsualizar(entrada: str) -> dict:
    ramo = normalizar(entrada)
    return preparar(ramo)


def confirmar(entrada: str) -> dict:
    ramo = normalizar(entrada)
    if not admite(ramo):
        return rechazado()
    return preparar(ramo)

