from fastapi import APIRouter, Header

from ..servicios import busqueda
from ..servicios import reintento
from ..servicios import auditoria
from ..servicios import convenios
from ..servicios import informe
from ..servicios import agrupacion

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


@router.post("/informe/previsualizar", summary="Preparar informe de renovaciones")
def informe_previa(valor: str = Header(max_length=120, alias="X-Opcion")):
    return informe.previsualizar(valor)


@router.post("/informe/confirmar", summary="Preparar informe de renovaciones con catálogo vigente")
def informe_confirmada(valor: str = Header(max_length=120, alias="X-Opcion")):
    return informe.confirmar(valor)


@router.post("/agrupacion/previsualizar", summary="Agrupar renovaciones por cartera")
def agrupacion_previa(valor: str = Header(max_length=120, alias="X-Opcion")):
    return agrupacion.previsualizar(valor)


@router.post("/agrupacion/confirmar", summary="Agrupar renovaciones por cartera con catálogo vigente")
def agrupacion_confirmada(valor: str = Header(max_length=120, alias="X-Opcion")):
    return agrupacion.confirmar(valor)
