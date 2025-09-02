from typing import List
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep
from . import cursos_service, cursos_schemas

router = APIRouter(prefix="/cursos", tags=["Cursos"])

class CursoUpdateRequest(BaseModel):
    nombre: str
    sede: str
    competencias_list: list[int]


@router.post("/", response_model=cursos_schemas.CursoResponse)
def crear_curso(curso: cursos_schemas.CursoCreate, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    try:
        return cursos_service.crear_curso(db, curso)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al crear el curso: {str(e)}")


@router.get("/", response_model=List[cursos_schemas.CursoResponse])
def listar_cursos(db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    return cursos_service.listar_cursos(db)


@router.get("/{id_curso}/competencias")
def listar_competencias_de_curso(id_curso: int, db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    resultado = cursos_service.obtener_competencias_de_curso(db, id_curso)
    if not resultado:
        raise HTTPException(status_code=404, detail="Curso no encontrado o sin competencias")
    return JSONResponse(content=resultado)


@router.put("/{id_curso}/competencias")
def actualizar_curso_y_competencias(id_curso: int, body: CursoUpdateRequest, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    try:
        curso_actualizado = cursos_service.actualizar_curso_y_competencias(db, id_curso, body)
        if curso_actualizado is None:
            raise HTTPException(status_code=404, detail="Curso no encontrado")
        return {"message": "Curso y competencias actualizados correctamente"}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al actualizar curso: {str(e)}")


@router.delete("/{id_curso}/competencias")
def eliminar_todas_competencias_de_curso(id_curso: int, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    eliminadas = cursos_service.eliminar_todas_competencias_de_curso(db, id_curso)
    if eliminadas == 0:
        raise HTTPException(status_code=404, detail="No se encontraron relaciones para eliminar o el curso no existe")
    return {"message": f"{eliminadas} relaciones eliminadas correctamente"}

@router.delete("/{id_curso}", status_code=200)
def eliminar_un_curso(id_curso: int, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    """
    Elimina un curso específico por su ID.
    """
    curso_eliminado = cursos_service.eliminar_curso(db, id_curso)
    
    if curso_eliminado is None:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
        
    return {"message": f"Curso '{curso_eliminado.nombre}' con ID {id_curso} eliminado correctamente."}

cursos_router = router