import os
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from fastapi.responses import FileResponse
from app.models import Competencia as CompetenciasModel

STATIC_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "static", "competencias")
os.makedirs(STATIC_DIR, exist_ok=True)

def get_competencias(db: Session):
    return db.query(CompetenciasModel).all()

def get_competencia(competencia_id: int, db: Session):
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    return competencia

def create_competencia(competencia_data, db: Session):
    nueva_competencia = CompetenciasModel(
        codigo=competencia_data.codigo,
        nombre=competencia_data.nombre,
        tipo=competencia_data.tipo,
        descripcion=competencia_data.descripcion
    )
    db.add(nueva_competencia)
    db.commit()
    db.refresh(nueva_competencia)
    # Asociar a todos los cursos existentes automáticamente
    from app.models.curso_model import Curso
    from app.models.curso_competencia_model import CursoCompetencia
    cursos = db.query(Curso).all()
    for curso in cursos:
        relacion = CursoCompetencia(fk_curso=curso.id_curso, fk_competencia=nueva_competencia.id_competencia)
        db.add(relacion)
    db.commit()
    return nueva_competencia

def update_competencia(competencia_id: int, competencia_data, db: Session):
    competencia_db = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia_db:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    competencia_db.codigo = competencia_data.codigo
    competencia_db.nombre = competencia_data.nombre
    competencia_db.tipo = competencia_data.tipo
    competencia_db.descripcion = competencia_data.descripcion
    db.commit()
    db.refresh(competencia_db)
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
