
from webbrowser import get
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import os
from fastapi.responses import FileResponse
from app.db.session import get_db
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep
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
def get_competencias(db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    return svc_get_competencias(db)

@competencias_router.get("/competencias/{competencia_id}", response_model=CompetenciaResponse)
def get_competencia(competencia_id: int, db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    return svc_get_competencia(competencia_id, db)

@competencias_router.post("/competencias", response_model=CompetenciaResponse, status_code=201)
async def create_competencia(
    nombre: str = Form(...),
    tipo: str = Form(...),
    codigo: str = Form(None),
    descripcion: str = Form(None),
    criterios_desempeno: str = Form(None, description="Lista de criterios como JSON o separado por comas"),
    file: UploadFile = File(None),
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_supervisor_dep)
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

@competencias_router.put("/competencias/{competencia_id}", response_model=CompetenciaResponse)
async def update_competencia(
    competencia_id: int,
    nombre: str = Form(None),
    tipo: str = Form(None),
    codigo: str = Form(None),
    descripcion: str = Form(None),
    criterios_desempeno: str = Form(None, description="Lista de criterios como JSON o separado por comas"),
    file: UploadFile = File(None),
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_supervisor_dep)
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
def delete_competencia(competencia_id: int, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    svc_delete_competencia(competencia_id, db)
    return
