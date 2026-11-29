from pydantic import BaseModel, Field


class Expediente(BaseModel):
    referencia: str = Field(pattern=r"^EX-[0-9]{4}$")
    nombre: str
    rut: str
    email: str
    telefono: str
    direccion: str
    ramo: str
    vencimiento: str

    def resumen(self) -> dict:
        return {
            "referencia": self.referencia,
            "ramo": self.ramo,
            "vencimiento": self.vencimiento,
        }

