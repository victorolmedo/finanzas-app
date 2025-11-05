from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from models import Transaccion
from database import crear_tablas, engine
from datetime import datetime
from fastapi import HTTPException
from datetime import date

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8080",
        "http://127.0.0.1:8080",
        "http://localhost:3000",
        "http://127.0.0.1:3000"],  # Solo tu frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

crear_tablas()

@app.post("/transacciones")
def agregar_transaccion(t: Transaccion):
        # Convertir fecha si viene como string
    if isinstance(t.fecha, str):
        t.fecha = datetime.strptime(t.fecha, "%Y-%m-%d").date()
        
    with Session(engine) as session:
        session.add(t)
        session.commit()
        session.refresh(t)  # ✅ Esto carga el ID generado
        return {"mensaje": "Transacción registrada", "id": t.id}

@app.get("/transacciones")
def lista_transacciones():
    with Session(engine) as session:
        transacciones = session.exec(select(Transaccion)).all()
        return transacciones
  
@app.delete("/transacciones/{id}")
def eliminar_transaccion(id: int):
    with Session(engine) as session:
        transaccion = session.get(Transaccion, id)
        if not transaccion:
            raise HTTPException(status_code=404, detail="Transacción no encontrada")
        session.delete(transaccion)
        session.commit()
        return {"mensaje": f"Transacción #{id} eliminada"}

@app.put("/transacciones/{id}")
def actualizar_transaccion(id: int, datos: Transaccion):
    with Session(engine) as session:
        transaccion = session.get(Transaccion, id)
        if not transaccion:
            raise HTTPException(status_code=404, detail="Transacción no encontrada")

        transaccion.tipo = datos.tipo
        transaccion.monto = datos.monto
        transaccion.categoria = datos.categoria
        transaccion.descripcion = datos.descripcion

        # ✅ Convertir fecha si viene como string
        if isinstance(datos.fecha, str):
            transaccion.fecha = date.fromisoformat(datos.fecha)
        else:
            transaccion.fecha = datos.fecha

        session.commit()
        return {"mensaje": f"Transacción #{id} actualizada"}

    
@app.options("/transacciones/{id}")
def opciones_transaccion(id: int):
    return
