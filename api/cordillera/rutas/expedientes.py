from fastapi import APIRouter, HTTPException

from ..infraestructura.sqlite import listar, obtener

router = APIRouter(prefix="/expedientes")


@router.get("")
def expedientes():
    return [ficha.resumen() for ficha in listar()]


@router.get("/{referencia}")
def expediente(referencia: str):
    ficha = obtener(referencia)
    if ficha is None:
        raise HTTPException(status_code=404, detail="Expediente inexistente")
    return ficha.resumen()

