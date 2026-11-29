"""Catálogo para buscar antecedentes."""

OPCIONES = frozenset(('incendio',  'transporte'))


def normalizar(valor: str) -> str:
    return valor.strip().lower()


def admite(valor: str) -> bool:
    return valor in OPCIONES


def rechazado() -> dict:
    return {"familia": "consulta", "estado": "opcion_desconocida"}

