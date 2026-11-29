import json

from .sqlite import conexion


def encolar(clase: str, datos: dict, clave: str | None = None) -> None:
    with conexion() as db:
        db.execute(
            "INSERT OR IGNORE INTO tarea (clase, datos, clave) VALUES (?, ?, ?)",
            (clase, json.dumps(datos), clave),
        )


def atender(despachar):
    with conexion() as db:
        db.execute("BEGIN IMMEDIATE")
        fila = db.execute(
            "SELECT id, clase, datos FROM tarea WHERE resultado IS NULL ORDER BY id LIMIT 1"
        ).fetchone()
        if fila is None:
            return False
        referencia, clase, datos = fila
        resultado = despachar(clase, json.loads(datos))
        db.execute(
            "UPDATE tarea SET resultado = ? WHERE id = ?",
            (json.dumps(resultado), referencia),
        )
    return True

