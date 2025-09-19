from fastapi.responses import JSONResponse
from typing import List, Optional
from datetime import date
from fastapi import APIRouter, HTTPException, Depends, Body
from sqlalchemy.orm import Session
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep 
from app.db.session import get_db

from app.features.evaluaciones.evaluaciones_schemas import (
    CalificarSimpleRequest, 
    CalificarSimpleResponse, 
    AlumnoEvaluadoResponse, 
    CompetenciaEvaluacionInfo, 
    CriterioConNota
)
from app.features.evaluaciones.evaluaciones_service import (
    get_todas_evaluaciones,
    calificar_competencia_service,
    listar_alumnos_evaluados_por_clase_service,
    actualizar_evaluacion_service,
    eliminar_evaluacion_service
)
from pydantic import BaseModel, Field

evaluaciones_router = APIRouter()

# Endpoint para obtener todas las evaluaciones con información completa de competencias
@evaluaciones_router.get("/evaluaciones", response_model=List[dict])
def get_evaluaciones(db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    """Obtiene todas las evaluaciones con información completa de competencias incluyendo código y tipo."""
    return get_todas_evaluaciones(db)


@evaluaciones_router.post("/calificar", response_model=CalificarSimpleResponse)
def calificar_competencia(data: CalificarSimpleRequest = Body(...), db: Session = Depends(get_db)):
    """Registra la evaluación de un alumno en una competencia, con notas por criterio."""
    resultado = calificar_competencia_service(db, data)
    
    if resultado.get("error"):
        return JSONResponse(content={
            "detalle": resultado["detalle"],
            "criterios": resultado["criterios"]
        }, status_code=422)
    
    return CalificarSimpleResponse(
        id_evaluacion=resultado["id_evaluacion"],
        id_clase=resultado["id_clase"],
        id_alumno=resultado["id_alumno"],
        id_competencia=resultado["id_competencia"]
    )


    # Nuevo endpoint para obtener todos los alumnos de una clase
@evaluaciones_router.get("/alumnos-clase/{id_clase}", response_model=List[dict])
def obtener_alumnos_de_clase(id_clase: int, db: Session = Depends(get_db)):
    """
    Devuelve la lista de todos los alumnos de una clase específica.
    """
    from app.features.evaluaciones.evaluaciones_service import obtener_alumnos_de_clase_service
    return obtener_alumnos_de_clase_service(db, id_clase)

# Nuevo endpoint para calificar múltiples evaluaciones en una sola llamada
@evaluaciones_router.post("/calificar-multiple", response_model=List[CalificarSimpleResponse])
def calificar_competencia_multiple(
    data: List[CalificarSimpleRequest] = Body(...), 
    db: Session = Depends(get_db)
):
    """
    Registra múltiples evaluaciones de alumnos en competencias, con notas por criterio.
    Si algún alumno no tiene nota, se guarda igualmente pero con nota None.
    """
    respuestas = []
    for item in data:
        # Si no hay nota, se guarda igual pero con nota None
        if not item.notas or all(n is None for n in item.notas):
            resultado = calificar_competencia_service(db, item)
            # Se guarda sin nota, no se lanza error
        else:
            resultado = calificar_competencia_service(db, item)
            if resultado.get("error"):
                # Se guarda el error pero no detiene el proceso
                respuestas.append(CalificarSimpleResponse(
                    id_evaluacion=None,
                    id_clase=item.id_clase,
                    id_alumno=item.id_alumno,
                    id_competencia=item.id_competencia
                ))
                continue

        respuestas.append(CalificarSimpleResponse(
            id_evaluacion=resultado.get("id_evaluacion"),
            id_clase=resultado.get("id_clase", item.id_clase),
            id_alumno=resultado.get("id_alumno", item.id_alumno),
            id_competencia=resultado.get("id_competencia", item.id_competencia)
        ))

    return respuestas

# Nuevo endpoint para listar alumnos evaluados en una clase específica
@evaluaciones_router.get("/evaluados-clase/{id_clase}", response_model=dict)
def listar_alumnos_evaluados_por_clase(id_clase: int, db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    """Lista los alumnos evaluados en una clase, con detalles de evaluación incluyendo código y tipo de competencia y notas por criterio."""
    return listar_alumnos_evaluados_por_clase_service(db, id_clase)

# Nuevo endpoint para listar docente y alumnos evaluados en una clase específica
@evaluaciones_router.get("/evaluados-docente-clase/{id_clase}", response_model=dict)
def listar_evaluados_docente_clase(id_clase: int, db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    """Devuelve el docente evaluador de la clase, los alumnos evaluados, su nota y nivel de logro."""
    from app.features.evaluaciones.evaluaciones_service import listar_evaluados_docente_clase_service
    return listar_evaluados_docente_clase_service(db, id_clase)


class ActualizarEvaluacionRequest(BaseModel):
    id_clase: int = Field(..., description="ID de la clase")
    id_alumno: int = Field(..., description="ID del alumno")
    id_competencia: int = Field(..., description="ID de la competencia que se está evaluando") # <-- CAMBIO AÑADIDO AQUÍ
    notas: List[Optional[float]] = Field(..., description="Lista de notas por criterio, puede incluir nulls")
    comentario: Optional[str] = Field("", description="Comentario opcional")

@evaluaciones_router.put("/actualizar-evaluacion")
def actualizar_evaluacion(data: ActualizarEvaluacionRequest = Body(...), db: Session = Depends(get_db), current_user: dict = Depends(require_any_auth_dep)):
    """Actualiza la nota y comentario de una evaluación existente."""
    return actualizar_evaluacion_service(db, data)

@evaluaciones_router.delete("/{id_evaluacion}")
def eliminar_evaluacion(id_evaluacion: int, db: Session = Depends(get_db), current_user: dict = Depends(require_supervisor_dep)):
    """Elimina una evaluación por su ID."""
    return eliminar_evaluacion_service(db, id_evaluacion)

# Endpoint para obtener alumnos evaluados por el código de docente
@evaluaciones_router.get("/evaluaciones/evaluados-docente-codigo/{codigo_docente}", response_model=List[AlumnoEvaluadoResponse])
def alumnos_evaluados_por_codigo_docente(codigo_docente: str, db: Session = Depends(get_db)):
    """Devuelve los alumnos evaluados por el docente indicado por su código."""
    from app.features.evaluaciones.evaluaciones_service import get_alumnos_evaluados_por_codigo_docente
    return get_alumnos_evaluados_por_codigo_docente(db, codigo_docente)
