from cordillera.trabajadores.consumidor import despachar


def test_tarea_desconocida():
    assert despachar("otra", {}) == {"estado": "clase_desconocida"}

