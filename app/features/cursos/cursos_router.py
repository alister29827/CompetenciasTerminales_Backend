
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


# Endpoint para obtener competencias de un curso

# Ahora permite filtrar por tipo de competencia (opcional)


from fastapi.responses import JSONResponse

@router.get("/{id_curso}/competencias")
def listar_competencias_de_curso(id_curso: int, db: Session = Depends(get_db)):
    resultado = cursos_service.obtener_competencias_de_curso(db, id_curso)
    if resultado == []:
        raise HTTPException(status_code=404, detail="Curso no encontrado o sin competencias")
    return JSONResponse(content=resultado)


# Endpoint para asociar una competencia a un curso (debe estar antes de exportar el router)
@router.post("/{id_curso}/competencias/{id_competencia}")
def asociar_competencia_a_curso(id_curso: int, id_competencia: int, db: Session = Depends(get_db)):
    resultado = cursos_service.asociar_competencia_a_curso(db, id_curso, id_competencia)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Curso o competencia no encontrada")
    if resultado == "exists":
        raise HTTPException(status_code=409, detail="La relación ya existe")
    return {"message": "Competencia asociada al curso correctamente", "id": resultado.id}

# Nuevo endpoint para eliminar la relación curso-competencia
@router.delete("/{id_curso}/competencias/{id_competencia}")
def eliminar_competencia_de_curso(id_curso: int, id_competencia: int, db: Session = Depends(get_db)):
    eliminado = cursos_service.eliminar_competencia_de_curso(db, id_curso, id_competencia)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Relación no encontrada")
    return {"message": "Relación eliminada correctamente"}


# Endpoint para actualizar competencias de un curso
from pydantic import BaseModel

# Nuevo esquema para actualizar curso y competencias
class CursoUpdateRequest(BaseModel):
    nombre: str
    sede: str
    competencias_list: list[int]


@router.put("/{id_curso}/competencias")
def actualizar_curso_y_competencias(id_curso: int, body: CursoUpdateRequest, db: Session = Depends(get_db)):
    try:
        ok = cursos_service.actualizar_curso_y_competencias(db, id_curso, body)
        if ok is None:
            raise HTTPException(status_code=404, detail="Curso no encontrado")
        return {"message": "Curso y competencias actualizados correctamente"}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al actualizar curso: {str(e)}")

# Exportar el router para que pueda ser importado como cursos_router
cursos_router = router