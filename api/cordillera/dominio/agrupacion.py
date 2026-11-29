"""Catálogo para agrupar renovaciones por cartera."""

OPCIONES = frozenset(('ramo',  'vencimiento'))


def normalizar(valor: str) -> str:
    return valor.strip().lower()


def admite(valor: str) -> bool:
    return valor in OPCIONES


def rechazado() -> dict:
    return {"familia": "consulta", "estado": "opcion_desconocida"}

