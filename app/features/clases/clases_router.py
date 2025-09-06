from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep
from . import clases_service
from .clases_schemas import ClaseCreate, ClaseEnrichedResponse, ClaseUpdate
from typing import List

clases_router = APIRouter()

@clases_router.get("/clases/", response_model=List[ClaseEnrichedResponse])
def listar_clases(db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    return clases_service.listar_clases_enriched(db)
    '''
    clases = clases_service.get_clases(db)
    resultado = []
    for clase in clases:
        curso = db.query(clases_service.Curso).filter_by(id_curso=clase.fk_curso).first()
        docente = db.query(clases_service.Usuario).filter_by(id_usuario=clase.fk_docente).first()
        resultado.append({
            'id_clase': clase.id_clase,
            'nrc': clase.nrc,
            'nombre_curso': curso.nombre if curso else '',
            'sede': curso.sede if curso else '',
            'nombre_docente': docente.nombre if docente else '',
            'fk_curso': clase.fk_curso,
            'fk_docente': clase.fk_docente,
            'codigo_docente': docente.codigo if docente else '',
        })
    return resultado
    '''
    
@clases_router.get("/clases/docente/{id_docente}", response_model=List[ClaseEnrichedResponse])
def listar_clases_docente(id_docente: int, db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    return clases_service.listar_clases_por_docente(db, id_docente)

@clases_router.post("/clases/", response_model=ClaseEnrichedResponse)
def crear_clase(clase: ClaseCreate, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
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
        'codigo_docente': docente.codigo_docente if docente else '',
        'fk_curso': nueva_clase.fk_curso,
        'fk_docente': nueva_clase.fk_docente,
        'codigo_docente': docente.codigo_docente if docente else '',
    }


@clases_router.put("/clases/{id_clase}", response_model=ClaseEnrichedResponse)
def actualizar_clase(id_clase: int, clase: ClaseUpdate, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    clase_actualizada = clases_service.update_clase(db, id_clase, clase)
    if not clase_actualizada:
        raise HTTPException(status_code=404, detail="Clase no encontrada")
    curso = db.query(clases_service.Curso).filter_by(id_curso=clase_actualizada.fk_curso).first()
    docente = db.query(clases_service.Usuario).filter_by(id_usuario=clase_actualizada.fk_docente).first()
    return {
        'id_clase': clase_actualizada.id_clase,
        'nrc': clase_actualizada.nrc,
        'nombre_curso': curso.nombre if curso else '',
        'sede': curso.sede if curso else '',
        'nombre_docente': docente.nombre if docente else '',
        'codigo_docente': docente.codigo_docente if docente else '',
        'fk_curso': clase_actualizada.fk_curso,
        'fk_docente': clase_actualizada.fk_docente
    }


@clases_router.delete("/clases/{id_clase}", status_code=204)
def eliminar_clase(id_clase: int, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    eliminado = clases_service.eliminar_clase(db, id_clase)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Clase no encontrada")
    return None