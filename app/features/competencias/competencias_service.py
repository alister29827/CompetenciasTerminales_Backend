import os
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from fastapi.responses import FileResponse
from app.models import Competencia as CompetenciasModel
from app.models.criterios_desempeno_model import CriterioDesempeno

STATIC_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "static", "competencias")
os.makedirs(STATIC_DIR, exist_ok=True)

def get_competencias(db: Session):
    return db.query(CompetenciasModel).all()

def get_competencia(competencia_id: int, db: Session):
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    return competencia


# Nuevo: lógica para crear competencia desde multipart/form-data
async def create_competencia(nombre, tipo, codigo, descripcion, criterios_desempeno, file, db: Session):
    import json
    # Procesar criterios_desempeno
    criterios_list = None
    if criterios_desempeno:
        try:
            criterios_list = json.loads(criterios_desempeno)
            if not isinstance(criterios_list, list):
                raise ValueError
        except Exception:
            criterios_list = [c.strip() for c in criterios_desempeno.split(",") if c.strip()]
    nueva_competencia = CompetenciasModel(
        codigo=codigo,
        nombre=nombre,
        tipo=tipo,
        descripcion=descripcion
    )
    db.add(nueva_competencia)
    db.commit()
    db.refresh(nueva_competencia)
    # Crear criterios de desempeño si vienen en el payload
    if criterios_list:
        for nombre_criterio in criterios_list:
            criterio = CriterioDesempeno(fk_competencia=nueva_competencia.id_competencia, nombre=nombre_criterio)
            db.add(criterio)
        db.commit()
    db.refresh(nueva_competencia)
    # Si se subió archivo, asociar PDF
    if file:
        nueva_competencia = upload_competencia_pdf(nueva_competencia.id_competencia, file, db)
    return nueva_competencia


# Nuevo: lógica para actualizar competencia desde multipart/form-data
async def update_competencia(competencia_id, nombre, tipo, codigo, descripcion, criterios_desempeno, file, db: Session):
    import json
    competencia_db = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia_db:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    # Solo actualiza los campos recibidos
    if codigo is not None:
        competencia_db.codigo = codigo
    if nombre is not None:
        competencia_db.nombre = nombre
    if tipo is not None:
        competencia_db.tipo = tipo
    if descripcion is not None:
        competencia_db.descripcion = descripcion
    db.commit()
    # Actualizar criterios de desempeño si vienen en el payload
    if criterios_desempeno is not None:
        # Procesar criterios
        try:
            criterios_list = json.loads(criterios_desempeno)
            if not isinstance(criterios_list, list):
                raise ValueError
        except Exception:
            criterios_list = [c.strip() for c in criterios_desempeno.split(",") if c.strip()]
        # Eliminar criterios existentes
        db.query(CriterioDesempeno).filter(CriterioDesempeno.fk_competencia == competencia_id).delete()
        db.commit()
        # Crear nuevos criterios
        for nombre_criterio in criterios_list:
            criterio = CriterioDesempeno(fk_competencia=competencia_id, nombre=nombre_criterio)
            db.add(criterio)
        db.commit()
    db.refresh(competencia_db)
    # Si se subió archivo, asociar PDF
    if file:
        competencia_db = upload_competencia_pdf(competencia_id, file, db)
    return competencia_db

def delete_competencia(competencia_id: int, db: Session):
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    db.delete(competencia)
    db.commit()

def upload_competencia_pdf(competencia_id: int, file: UploadFile, db: Session):
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    filename = f"{competencia_id}_{file.filename}"
    file_path = os.path.join(STATIC_DIR, filename)
    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())
    competencia.documento_pdf = f"competencias/{filename}"
    db.commit()
    db.refresh(competencia)
    return competencia

def get_competencia_pdf(competencia_id: int, db: Session):
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia or not competencia.documento_pdf:
        raise HTTPException(status_code=404, detail="Documento PDF no encontrado")
    file_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "static", competencia.documento_pdf)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Archivo PDF no existe en el servidor")
    return FileResponse(file_path, media_type="application/pdf", filename=os.path.basename(file_path))