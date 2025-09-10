from webbrowser import get
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Response
from sqlalchemy.orm import Session
from typing import List
import os
from fastapi.responses import FileResponse
from app.db.session import get_db
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep
from .competencias_schemas import CompetenciaResponse, CompetenciaCreate, CompetenciaClaseResponse
from fastapi import Form
from .competencias_service import (
    get_competencias as svc_get_competencias,
    get_competencia as svc_get_competencia,
    get_competencias_por_clase as svc_get_competencias_por_clase,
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



@competencias_router.get("/competencias/pdf/{competencia_id}")
def descargar_pdf_competencia(competencia_id: int, db: Session = Depends(get_db)):
    from app.models import Competencia as CompetenciasModel
    comp = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    print(f"[LOG] Buscando competencia con ID: {competencia_id}")
    if not comp:
        print(f"[ERROR] No se encontró la competencia con ID: {competencia_id}")
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    print(f"[LOG] documento_pdf en BD: {comp.documento_pdf}")
    static_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "static/competencias")
    print(f"[LOG] static_dir: {static_dir}")
    if not comp.documento_pdf:
        print(f"[ERROR] La competencia no tiene documento_pdf asociado.")
        raise HTTPException(status_code=404, detail="La competencia no tiene un documento PDF asociado.")
    file_path = os.path.join(static_dir, os.path.basename(comp.documento_pdf))
    print(f"[LOG] Ruta completa del archivo: {file_path}")
    if not os.path.exists(file_path):
        print(f"[ERROR] El archivo PDF no existe en el servidor: {file_path}")
        raise HTTPException(status_code=404, detail="El archivo PDF no existe en el servidor.")
    filename = os.path.basename(file_path)
    print(f"[LOG] Archivo encontrado, enviando: {filename}")
    return FileResponse(file_path, media_type="application/pdf")

@competencias_router.get("/competencias/pdfinfo/{competencia_id}")
def info_pdf_competencia(competencia_id: int, db: Session = Depends(get_db)):
    from .competencias_service import get_competencia
    comp = get_competencia(competencia_id, db)
    return {"id": competencia_id, "documento_pdf": comp.documento_pdf}


@competencias_router.get("/competencias/clase/{id_clase}")
def get_competencias_por_clase(id_clase: int, db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    """Obtiene todas las competencias asociadas a una clase específica con sus criterios de desempeño."""
    return svc_get_competencias_por_clase(id_clase, db)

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