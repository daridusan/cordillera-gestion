"""Catálogo para reintentar carga de cartola."""

OPCIONES = frozenset(('json',  'csv'))


def normalizar(valor: str) -> str:
    return valor.strip().lower()


def admite(valor: str) -> bool:
    return valor in OPCIONES


def rechazado() -> dict:
    return {"familia": "decodificacion", "estado": "opcion_desconocida"}

