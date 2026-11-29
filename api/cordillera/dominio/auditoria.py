"""Catálogo para preparar auditoría de recepción."""

OPCIONES = frozenset(('referencia',  'estado'))


def normalizar(valor: str) -> str:
    return valor.strip().lower()


def admite(valor: str) -> bool:
    return valor in OPCIONES


def rechazado() -> dict:
    return {"familia": "auditoria", "estado": "opcion_desconocida"}

