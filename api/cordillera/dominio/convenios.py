"""Catálogo para simular integración de convenios."""

OPCIONES = frozenset(('convenios',  'liquidaciones'))


def normalizar(valor: str) -> str:
    return valor.strip().lower()


def admite(valor: str) -> bool:
    return valor in OPCIONES


def rechazado() -> dict:
    return {"familia": "integracion", "estado": "opcion_desconocida"}

