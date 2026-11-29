from datetime import date

from ..infraestructura.cola import encolar
from ..infraestructura.sqlite import inicializar


def programar(hoy: date) -> None:
    encolar("renovaciones", {"fecha": hoy.isoformat()}, f"renovaciones/{hoy}")


if __name__ == "__main__":
    inicializar()
    programar(date.today())

