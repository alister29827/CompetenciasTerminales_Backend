from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import cursos_service, cursos_schemas
from app.db.session import get_db

router = APIRouter(prefix="/cursos", tags=["Cursos"])

@router.post("/", response_model=cursos_schemas.CursoResponse)
def crear_curso(curso: cursos_schemas.CursoCreate, db: Session = Depends(get_db)):
    try:
        return cursos_service.crear_curso(db, curso)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al crear el curso: {str(e)}")

@router.get("/", response_model=List[cursos_schemas.CursoResponse])
def listar_cursos(db: Session = Depends(get_db)):
    return cursos_service.listar_cursos(db)

# Exportar el router para que pueda ser importado como cursos_router
cursos_router = router