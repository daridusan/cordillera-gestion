"""Operación de reintento."""

from ..dominio.reintento import admite, normalizar, rechazado
from ..infraestructura.planes import Plan, registrar


def preparar(formato: str) -> dict:
    return registrar(Plan("decodificacion", formato))


def previsualizar(entrada: str) -> dict:
    formato = normalizar(entrada)
    return preparar(formato)


def confirmar(entrada: str) -> dict:
    formato = normalizar(entrada)
    if not admite(formato):
        return rechazado()
    return preparar(formato)

