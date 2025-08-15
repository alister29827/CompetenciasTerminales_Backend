
from webbrowser import get
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import os
from fastapi.responses import FileResponse
from app.db.session import get_db
from .competencias_schemas import CompetenciaResponse, CompetenciaCreate
from fastapi import Form
from .competencias_service import (
    get_competencias as svc_get_competencias,
    get_competencia as svc_get_competencia,
    create_competencia as svc_create_competencia,
    update_competencia as svc_update_competencia,
    delete_competencia as svc_delete_competencia,
)

competencias_router = APIRouter()


@competencias_router.get("/competencias", response_model=List[CompetenciaResponse])
def get_competencias(db: Session = Depends(get_db)):
    return svc_get_competencias(db)

@competencias_router.get("/competencias/{competencia_id}", response_model=CompetenciaResponse)
def get_competencia(competencia_id: int, db: Session = Depends(get_db)):
    return svc_get_competencia(competencia_id, db)




# Nuevo endpoint para crear competencia y subir PDF en un solo request (multipart)
@competencias_router.post("/competencias", response_model=CompetenciaResponse, status_code=201)
async def create_competencia(
    nombre: str = Form(...),
    tipo: str = Form(...),
    codigo: str = Form(None),
    descripcion: str = Form(None),
    criterios_desempeno: str = Form(None, description="Lista de criterios como JSON o separado por comas"),
    file: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    return await svc_create_competencia(
        nombre=nombre,
        tipo=tipo,
        codigo=codigo,
        descripcion=descripcion,
        criterios_desempeno=criterios_desempeno,
        file=file,
        db=db
    )



# Nuevo endpoint para actualizar competencia y PDF en un solo request (multipart)
@competencias_router.put("/competencias/{competencia_id}", response_model=CompetenciaResponse)
async def update_competencia(
    competencia_id: int,
    nombre: str = Form(None),
    tipo: str = Form(None),
    codigo: str = Form(None),
    descripcion: str = Form(None),
    criterios_desempeno: str = Form(None, description="Lista de criterios como JSON o separado por comas"),
    file: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    return await svc_update_competencia(
        competencia_id=competencia_id,
        nombre=nombre,
        tipo=tipo,
        codigo=codigo,
        descripcion=descripcion,
        criterios_desempeno=criterios_desempeno,
        file=file,
        db=db
    )

@competencias_router.delete("/competencias/{competencia_id}", status_code=204)
def delete_competencia(competencia_id: int, db: Session = Depends(get_db)):
    svc_delete_competencia(competencia_id, db)
    return
