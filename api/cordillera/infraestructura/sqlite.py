import json
import sqlite3
from contextlib import contextmanager

from ..configuracion import BASE, DEMO
from ..dominio.expedientes import Expediente


@contextmanager
def conexion():
    BASE.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(BASE, timeout=5)
    try:
        with db:
            yield db
    finally:
        db.close()


def inicializar():
    with conexion() as db:
        db.execute("CREATE TABLE IF NOT EXISTS expediente (referencia TEXT PRIMARY KEY, ficha TEXT NOT NULL)")
        db.execute("""CREATE TABLE IF NOT EXISTS tarea (
            id INTEGER PRIMARY KEY, clase TEXT NOT NULL, datos TEXT NOT NULL,
            clave TEXT UNIQUE, resultado TEXT
        )""")
        fichas = json.loads(DEMO.read_text(encoding="utf-8"))
        db.executemany(
            "INSERT OR IGNORE INTO expediente VALUES (?, ?)",
            [(ficha["referencia"], json.dumps(ficha)) for ficha in fichas],
        )


def obtener(referencia: str) -> Expediente | None:
    with conexion() as db:
        fila = db.execute(
            "SELECT ficha FROM expediente WHERE referencia = ?", (referencia,)
        ).fetchone()
    return Expediente.model_validate_json(fila[0]) if fila else None


def listar() -> list[Expediente]:
    with conexion() as db:
        filas = db.execute("SELECT ficha FROM expediente ORDER BY referencia").fetchall()
    return [Expediente.model_validate_json(fila[0]) for fila in filas]

