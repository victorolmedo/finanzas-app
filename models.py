from sqlmodel import SQLModel, Field
from datetime import date

class Transaccion(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    tipo: str  # ingreso o egreso
    monto: float
    categoria: str
    descripcion: str
    fecha: date