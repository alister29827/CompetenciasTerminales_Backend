from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from . import clases_service
from .clases_schemas import ClaseCreate, ClaseEnrichedResponse
from typing import List

clases_router = APIRouter()

@clases_router.post("/clases/", response_model=ClaseEnrichedResponse)
def crear_clase(clase: ClaseCreate, db: Session = Depends(get_db)):
    nueva_clase = clases_service.crear_clase(db, clase)
    # Enriquecer la respuesta con datos relacionados
    curso = db.query(clases_service.Curso).filter_by(id_curso=nueva_clase.fk_curso).first()
    docente = db.query(clases_service.Usuario).filter_by(id_usuario=nueva_clase.fk_docente).first()
    return {
        'id_clase': nueva_clase.id_clase,
        'nrc': nueva_clase.nrc,
        'nombre_curso': curso.nombre if curso else '',
        'sede': curso.sede if curso else '',
        'nombre_docente': docente.nombre if docente else '',
        'fk_curso': nueva_clase.fk_curso,
        'fk_docente': nueva_clase.fk_docente
    }

@clases_router.get("/clases/", response_model=List[ClaseEnrichedResponse])
def listar_clases(db: Session = Depends(get_db)):
    return clases_service.listar_clases_enriched(db)
