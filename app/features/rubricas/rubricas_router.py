from fastapi import APIRouter, HTTPException
from app.features.rubricas.rubricas_schemas import RubricaCreate, RubricaOut
from app.features.rubricas.rubricas_service import crear_rubrica, listar_rubricas

rubricas_router = APIRouter(prefix="/rubricas", tags=["Rúbricas"])

@rubricas_router.post("/", response_model=RubricaOut)
def registrar_rubrica(rubrica: RubricaCreate):
    return crear_rubrica(rubrica)

@rubricas_router.get("/", response_model=list[RubricaOut])
def obtener_rubricas():
    return listar_rubricas()
