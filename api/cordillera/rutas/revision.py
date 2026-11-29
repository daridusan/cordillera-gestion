from fastapi import APIRouter, Header

from ..servicios import busqueda
from ..servicios import reintento
from ..servicios import auditoria
from ..servicios import convenios

router = APIRouter(prefix="/operaciones")


@router.post("/busqueda/previsualizar", summary="Buscar antecedentes")
def busqueda_previa(valor: str = Header(max_length=120, alias="X-Opcion")):
    return busqueda.previsualizar(valor)


@router.post("/busqueda/confirmar", summary="Buscar antecedentes con catálogo vigente")
def busqueda_confirmada(valor: str = Header(max_length=120, alias="X-Opcion")):
    return busqueda.confirmar(valor)


@router.post("/reintento/previsualizar", summary="Reintentar carga de cartola")
def reintento_previa(valor: str = Header(max_length=120, alias="X-Opcion")):
    return reintento.previsualizar(valor)


@router.post("/reintento/confirmar", summary="Reintentar carga de cartola con catálogo vigente")
def reintento_confirmada(valor: str = Header(max_length=120, alias="X-Opcion")):
    return reintento.confirmar(valor)


@router.post("/auditoria/previsualizar", summary="Preparar auditoría de recepción")
def auditoria_previa(valor: str = Header(max_length=120, alias="X-Opcion")):
    return auditoria.previsualizar(valor)


@router.post("/auditoria/confirmar", summary="Preparar auditoría de recepción con catálogo vigente")
def auditoria_confirmada(valor: str = Header(max_length=120, alias="X-Opcion")):
    return auditoria.confirmar(valor)


@router.post("/convenios/previsualizar", summary="Simular integración de convenios")
def convenios_previa(valor: str = Header(max_length=120, alias="X-Opcion")):
    return convenios.previsualizar(valor)


@router.post("/convenios/confirmar", summary="Simular integración de convenios con catálogo vigente")
def convenios_confirmada(valor: str = Header(max_length=120, alias="X-Opcion")):
    return convenios.confirmar(valor)
