"""Catálogo para preparar informe de renovaciones."""

OPCIONES = frozenset(('referencia',  'vencimiento'))


def normalizar(valor: str) -> str:
    return valor.strip().lower()


def admite(valor: str) -> bool:
    return valor in OPCIONES


def rechazado() -> dict:
    return {"familia": "proyeccion", "estado": "opcion_desconocida"}

