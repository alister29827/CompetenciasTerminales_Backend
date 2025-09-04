from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep
from .alumnos_service import crear_alumno, obtener_alumno_por_id
from .alumnos_schemas import AlumnoCreate, AlumnoResponse, AlumnoUpdate, AlumnosCreateRequest, AlumnoCreateResponse

# Creamos un router específico para los alumnos
alumnos_router = APIRouter()


@alumnos_router.post("/alumnos/lote/", response_model=list[AlumnoCreateResponse])
def crear_alumnos_lote_endpoint(
    request: AlumnosCreateRequest,
    db: Session = Depends(get_db)
):
    from .alumnos_service import crear_alumnos_e_inscribir

    alumnos_creados = crear_alumnos_e_inscribir(db, request.alumnos, request.id_clase)
    return alumnos_creados


@alumnos_router.get("/alumnos/", response_model=list[AlumnoResponse])
def listar_alumnos_endpoint(db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    from .alumnos_service import listar_alumnos

    return listar_alumnos(db)

@alumnos_router.get("/alumnos-id/{id_:int}", response_model=AlumnoResponse)
def obtener_alumno(id_: int, db: Session = Depends(get_db)): 
    alumno = obtener_alumno_por_id(db, id_)
    if not alumno:
        raise HTTPException(status_code=404, detail="Alumno no encontrado")
    return alumno

@alumnos_router.get("/alumnos-por-clase/{id_clase:int}", response_model=list[AlumnoResponse])
def listar_alumnos_por_clase_endpoint(id_clase: int, db: Session = Depends(get_db)):
    from .alumnos_service import listar_alumnos_por_clase

    return listar_alumnos_por_clase(db, id_clase)

@alumnos_router.put("/alumnos/{id_alumno}", response_model=AlumnoResponse)
def actualizar_alumno_endpoint(id_alumno: int, alumno: AlumnoUpdate, db: Session = Depends(get_db)):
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

@alumnos_router.delete("/alumnos/{id_alumno}/clase/{id_clase}", status_code=204)
def eliminar_inscripcion_endpoint(
    id_alumno: int,
    id_clase: int,
    db: Session = Depends(get_db)
    
):
    from .alumnos_service import eliminar_inscripcion

    eliminado = eliminar_inscripcion(db, id_alumno, id_clase)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Inscripción no encontrada")