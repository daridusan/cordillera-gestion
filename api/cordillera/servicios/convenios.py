"""Operación de convenios."""

from ..dominio.convenios import admite, normalizar, rechazado
from ..infraestructura.planes import Plan, registrar


def preparar(destino: str) -> dict:
    return registrar(Plan("integracion", destino))


def previsualizar(entrada: str) -> dict:
    destino = normalizar(entrada)
    return preparar(destino)


def confirmar(entrada: str) -> dict:
    destino = normalizar(entrada)
    if not admite(destino):
        return rechazado()
    return preparar(destino)

