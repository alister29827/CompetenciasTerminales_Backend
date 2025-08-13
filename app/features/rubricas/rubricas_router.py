from fastapi import APIRouter, HTTPException
from app.features.rubricas.rubricas_schemas import RubricaCreate, RubricaOut
from app.features.rubricas.rubricas_service import crear_rubrica, listar_rubricas

router = APIRouter(prefix="/rubricas", tags=["Rúbricas"])

@router.post("/", response_model=RubricaOut)
def registrar_rubrica(rubrica: RubricaCreate):
    return crear_rubrica(rubrica)

@router.get("/", response_model=list[RubricaOut])
def obtener_rubricas():
    return listar_rubricas()
