from contextlib import asynccontextmanager

from fastapi import FastAPI

from .infraestructura.sqlite import inicializar
from .rutas import expedientes, revision


@asynccontextmanager
async def ciclo(app: FastAPI):
    inicializar()
    yield


app = FastAPI(title="Cordillera Gestión de Riesgos", lifespan=ciclo)
app.include_router(expedientes.router)
app.include_router(revision.router)

