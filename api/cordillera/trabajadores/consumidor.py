from datetime import date, timedelta

from ..infraestructura.cola import atender
from ..infraestructura.sqlite import inicializar, listar


def despachar(clase: str, datos: dict) -> dict:
    if clase != "renovaciones":
        return {"estado": "clase_desconocida"}
    desde = date.fromisoformat(datos["fecha"])
    hasta = desde + timedelta(days=30)
    resumenes = [
        ficha.resumen() for ficha in listar()
        if desde <= date.fromisoformat(ficha.vencimiento) <= hasta
    ]
    return {"estado": "listo", "renovaciones": resumenes}


if __name__ == "__main__":
    inicializar()
    while atender(despachar):
        pass

