from fastapi.testclient import TestClient

from cordillera.aplicacion import app


def test_resumen_omite_contacto():
    with TestClient(app) as cliente:
        respuesta = cliente.get("/expedientes/EX-0001")
    assert respuesta.status_code == 200
    assert set(respuesta.json()) == {"referencia", "ramo", "vencimiento"}

