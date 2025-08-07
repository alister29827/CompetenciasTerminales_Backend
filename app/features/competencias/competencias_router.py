from webbrowser import get
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from db.session import get_db
from .competencias_schemas import CompetenciaResponse, CompetenciaCreate
from models import Competencia as CompetenciasModel


competencias_router = APIRouter()

@competencias_router.get("/competencias", response_model=List[CompetenciaResponse])
def get_competencias(db: Session = Depends(get_db)):
    competencias = db.query(CompetenciasModel).all()
    return competencias

@competencias_router.get("/competencias/{competencia_id}", response_model=CompetenciaResponse)
def get_competencia(competencia_id: int, db: Session = Depends(get_db)):
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    return competencia


@competencias_router.post("/competencias", response_model=CompetenciaResponse, status_code=201)
def create_competencia(competencia: CompetenciaCreate, db: Session = Depends(get_db)):
    nueva_competencia = CompetenciasModel(
        codigo=competencia.codigo,
        nombre=competencia.nombre,
        tipo=competencia.tipo,
        descripcion=competencia.descripcion
    )
    db.add(nueva_competencia)
    db.commit()
    db.refresh(nueva_competencia)
    return nueva_competencia        

@competencias_router.put("/competencias/{competencia_id}", response_model=CompetenciaResponse)
def update_competencia(competencia_id: int, competencia: CompetenciaCreate, db: Session = Depends(get_db)):
    competencia_db = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia_db:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    competencia_db.codigo = competencia.codigo
    competencia_db.nombre = competencia.nombre
    competencia_db.tipo = competencia.tipo
    competencia_db.descripcion = competencia.descripcion
    db.commit()
    db.refresh(competencia_db)
    return competencia_db   

@competencias_router.delete("/competencias/{competencia_id}", status_code=204)
def delete_competencia(competencia_id: int, db: Session = Depends(get_db)):
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    db.delete(competencia)
    db.commit()
    return