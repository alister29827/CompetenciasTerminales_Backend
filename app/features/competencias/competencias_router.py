from webbrowser import get
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import os

from app.auth.decorators import require_role

from fastapi.responses import FileResponse
from app.db.session import get_db
from .competencias_schemas import CompetenciaResponse, CompetenciaCreate
from .competencias_service import (
    get_competencias as svc_get_competencias,
    get_competencia as svc_get_competencia,
    create_competencia as svc_create_competencia,
    update_competencia as svc_update_competencia,
    delete_competencia as svc_delete_competencia,
    upload_competencia_pdf as svc_upload_competencia_pdf,
    get_competencia_pdf as svc_get_competencia_pdf
)

competencias_router = APIRouter()


@competencias_router.get("/competencias", response_model=List[CompetenciaResponse])
def get_competencias(db: Session = Depends(get_db)):
    return svc_get_competencias(db)

@competencias_router.get("/competencias/{competencia_id}", response_model=CompetenciaResponse)
def get_competencia(competencia_id: int, db: Session = Depends(get_db)):
    return svc_get_competencia(competencia_id, db)


@competencias_router.post("/competencias", response_model=CompetenciaResponse, status_code=201)
def create_competencia(competencia: CompetenciaCreate, db: Session = Depends(get_db)):
    return svc_create_competencia(competencia, db)

@competencias_router.put("/competencias/{competencia_id}", response_model=CompetenciaResponse)
def update_competencia(competencia_id: int, competencia: CompetenciaCreate, db: Session = Depends(get_db)):
    return svc_update_competencia(competencia_id, competencia, db)

@competencias_router.delete("/competencias/{competencia_id}", status_code=204)
def delete_competencia(competencia_id: int, db: Session = Depends(get_db)):
    svc_delete_competencia(competencia_id, db)
    return

@competencias_router.post("/competencias/{competencia_id}/upload_pdf", response_model=CompetenciaResponse)
def upload_competencia_pdf(competencia_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    return svc_upload_competencia_pdf(competencia_id, file, db)

@competencias_router.get("/competencias/{competencia_id}/pdf")
def get_competencia_pdf(competencia_id: int, db: Session = Depends(get_db)):
    return svc_get_competencia_pdf(competencia_id, db)

@competencias_router.post("/competencias/{competencia_id}/upload_pdf", response_model=CompetenciaResponse)
def upload_competencia_pdf(competencia_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    # Guardar archivo
    filename = f"{competencia_id}_{file.filename}"
    file_path = os.path.join(STATIC_DIR, filename)
    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())
    competencia.documento_pdf = f"competencias/{filename}"
    db.commit()
    db.refresh(competencia)
    return competencia

@competencias_router.get("/competencias/{competencia_id}/pdf")
def get_competencia_pdf(competencia_id: int, db: Session = Depends(get_db)):
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia or not competencia.documento_pdf:
        raise HTTPException(status_code=404, detail="Documento PDF no encontrado")
    file_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "static", competencia.documento_pdf)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Archivo PDF no existe en el servidor")
    return FileResponse(file_path, media_type="application/pdf", filename=os.path.basename(file_path))