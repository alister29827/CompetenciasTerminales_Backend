from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep
from .alumnos_service import crear_alumno
from .alumnos_schemas import AlumnoCreate, AlumnoResponse, AlumnoUpdate

# Creamos un router específico para los alumnos
alumnos_router = APIRouter()


@alumnos_router.post("/alumnos/", response_model=AlumnoResponse)
def crear_alumno_endpoint(alumno: AlumnoCreate, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    return crear_alumno(db, alumno)


@alumnos_router.get("/alumnos/", response_model=list[AlumnoResponse])
def listar_alumnos_endpoint(db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    from .alumnos_service import listar_alumnos

    return listar_alumnos(db)


@alumnos_router.put("/alumnos/{id_alumno}", response_model=AlumnoResponse)
def actualizar_alumno_endpoint(id_alumno: int, alumno: AlumnoUpdate, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    from .alumnos_service import actualizar_alumno

    alumno_actualizado = actualizar_alumno(db, id_alumno, alumno)
    if not alumno_actualizado:
        raise HTTPException(status_code=404, detail="Alumno no encontrado")
    return alumno_actualizado


@alumnos_router.delete("/alumnos/{id_alumno}", status_code=204)
def eliminar_alumno_endpoint(id_alumno: int, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    from .alumnos_service import eliminar_alumno

    eliminado = eliminar_alumno(db, id_alumno)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Alumno no encontrado")
    return None
