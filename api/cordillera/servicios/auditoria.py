"""Operación de auditoria."""

from ..dominio.auditoria import admite, normalizar, rechazado
from ..infraestructura.planes import Plan, registrar


def preparar(campo: str) -> dict:
    return registrar(Plan("auditoria", campo))


def previsualizar(entrada: str) -> dict:
    campo = normalizar(entrada)
    return preparar(campo)


def confirmar(entrada: str) -> dict:
    campo = normalizar(entrada)
    if not admite(campo):
        return rechazado()
    return preparar(campo)

