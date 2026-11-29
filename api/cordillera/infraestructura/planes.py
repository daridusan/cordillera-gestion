from dataclasses import dataclass


@dataclass(frozen=True)
class Plan:
    familia: str
    opcion: str


def registrar(plan: Plan) -> dict:
    """Genera el acuse local de una previsualización."""
    return {
        "familia": plan.familia,
        "estado": "preparado" if plan.opcion else "sin_opcion",
    }

