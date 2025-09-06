from fastapi.responses import JSONResponse
from typing import List, Optional
from datetime import date
from fastapi import APIRouter, HTTPException, Depends, Body
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep 

from app.features.evaluaciones.evaluaciones_schemas import CalificarSimpleRequest, CalificarSimpleResponse, AlumnoEvaluadoResponse, CompetenciaEvaluacionInfo
from app.models.evaluaciones_model import Evaluacion
from app.models.competencias_model import Competencia
from app.models.inscripcion_model import Inscripcion
from app.models.criterios_desempeno_model import CriterioDesempeno
from app.models.clases_model import Clase
from app.models.alumno_model import Alumno
from app.db.session import SessionLocal
from pydantic import BaseModel, Field

evaluaciones_router = APIRouter()

# Endpoint para obtener todas las evaluaciones con información completa de competencias
@evaluaciones_router.get("/evaluaciones", response_model=List[dict])
def get_evaluaciones(current_user: dict = Depends(require_any_auth_dep)):
    """Obtiene todas las evaluaciones con información completa de competencias incluyendo código y tipo."""
    with SessionLocal() as db:
        # Join entre evaluaciones y competencias para obtener toda la información
        evaluaciones = (
            db.query(Evaluacion, Competencia)
            .join(Competencia, Evaluacion.fk_competencia == Competencia.id_competencia)
            .all()
        )
        
        resultado = []
        for evaluacion, competencia in evaluaciones:
            resultado.append({
                "id_evaluacion": evaluacion.id_evaluacion,
                "fk_clase": evaluacion.fk_clase,
                "fk_alumno": evaluacion.fk_alumno,
                "fk_docente_evaluador": evaluacion.fk_docente_evaluador,
                "fecha_evaluacion": evaluacion.fecha_evaluacion,
                "nota_final_competencia": evaluacion.nota_final_competencia,
                "nivel_logro": evaluacion.nivel_logro,
                "comentario": evaluacion.comentario,
                "competencia": {
                    "id_competencia": competencia.id_competencia,
                    "codigo": competencia.codigo,
                    "nombre": competencia.nombre,
                    "tipo": competencia.tipo,
                    "descripcion": competencia.descripcion
                }
            })
        
        return resultado

# ...existing code...


@evaluaciones_router.post("/calificar", response_model=CalificarSimpleResponse)
def calificar_competencia(data: CalificarSimpleRequest = Body(...)):
    """Registra la evaluación de un alumno en una competencia, con notas por criterio."""
    with SessionLocal() as db:
        inscripcion = db.query(Inscripcion).filter_by(fk_clase=data.id_clase, fk_alumno=data.id_alumno).first()
        if not inscripcion:
            raise HTTPException(status_code=404, detail="El alumno no está inscrito en la clase")
        competencia = db.query(Competencia).filter_by(id_competencia=data.id_competencia).first()
        if not competencia:
            raise HTTPException(status_code=404, detail="Competencia no encontrada")
        criterios = db.query(CriterioDesempeno).filter_by(fk_competencia=data.id_competencia).all()
        cantidad_criterios = len(criterios)
        if cantidad_criterios == 0:
            raise HTTPException(status_code=400, detail="La competencia no tiene criterios definidos")
        # Validar cantidad de notas
        if not hasattr(data, "puntuacion") or not isinstance(data.puntuacion, list) or len(data.puntuacion) != cantidad_criterios:
            return JSONResponse(content={
                "detalle": f"Esta competencia requiere {cantidad_criterios} notas (criterios) para ser calificada.",
                "criterios": [c.nombre for c in criterios]
            }, status_code=422)
        # Calcular nota final
        nota_final = round(sum(data.puntuacion) / cantidad_criterios)
        # Asignar nivel de logro
        if nota_final >= 18:
            nivel_logro = "Excelente"
        elif 13 <= nota_final <= 17:
            nivel_logro = "Bueno"
        elif 8 <= nota_final <= 12:
            nivel_logro = "Regular"
        else:
            nivel_logro = "Insuficiente"
        comentario = data.comentario or ""
        clase = db.query(Clase).filter_by(id_clase=data.id_clase).first()
        id_docente = clase.fk_docente if clase else None
        evaluacion = Evaluacion(
            fk_clase=data.id_clase,
            fk_alumno=data.id_alumno,
            fk_competencia=data.id_competencia,
            fk_docente_evaluador=id_docente,
            fecha_evaluacion=date.today(),
            nota_final_competencia=nota_final,
            nivel_logro=nivel_logro,
            comentario=comentario
        )
        db.add(evaluacion)
        db.commit()
        db.refresh(evaluacion)
        return CalificarSimpleResponse(
            id_evaluacion=evaluacion.id_evaluacion,
            id_clase=evaluacion.fk_clase,
            id_alumno=evaluacion.fk_alumno,
            id_competencia=evaluacion.fk_competencia
        )

# Nuevo endpoint para listar alumnos evaluados en una clase específica
@evaluaciones_router.get("/evaluados-clase/{id_clase}", response_model=dict)
def listar_alumnos_evaluados_por_clase(id_clase: int, current_user: dict = Depends(require_any_auth_dep)):
    """Lista los alumnos evaluados en una clase, con detalles de evaluación incluyendo código y tipo de competencia."""
    with SessionLocal() as db:
        clase = db.query(Clase).filter_by(id_clase=id_clase).first()
        nombre_clase = clase.nrc if clase else None
        evaluaciones = db.query(Evaluacion).filter_by(fk_clase=id_clase).all()
        alumnos_evaluados = []
        for ev in evaluaciones:
            alumno = db.query(Alumno).filter_by(id_alumno=ev.fk_alumno).first()
            competencia = db.query(Competencia).filter_by(id_competencia=ev.fk_competencia).first()
            criterios = db.query(CriterioDesempeno).filter_by(fk_competencia=ev.fk_competencia).all()
            
            competencia_info = {
                "id_competencia": competencia.id_competencia if competencia else None,
                "codigo": competencia.codigo if competencia else None,
                "nombre": competencia.nombre if competencia else None,
                "tipo": competencia.tipo if competencia else None
            }
            
            alumnos_evaluados.append({
                "id_alumno": ev.fk_alumno,
                "nombre_alumno": alumno.nombres if alumno else None,
                "codigo_alumno": alumno.codigo if alumno else None,
                "estado": alumno.estado if alumno else None,
                "competencia": competencia_info,
                "criterios": [c.nombre for c in criterios],
                "nota": ev.nota_final_competencia,
                "nivel_logro": ev.nivel_logro,
                "comentario": ev.comentario
            })
        return {
            "clase": nombre_clase,
            "alumnos_evaluados": alumnos_evaluados
        }


class ActualizarEvaluacionRequest(BaseModel):
    id_clase: int = Field(..., description="ID de la clase")
    id_alumno: int = Field(..., description="ID del alumno")
    notas: List[float] = Field(..., description="Lista de notas por criterio")
    comentario: Optional[str] = Field("", description="Comentario opcional")

@evaluaciones_router.put("/actualizar-evaluacion")
def actualizar_evaluacion(data: ActualizarEvaluacionRequest = Body(...), current_user: dict = Depends(require_any_auth_dep)):
    """Actualiza la nota y comentario de una evaluación existente."""
    with SessionLocal() as db:
        evaluacion = db.query(Evaluacion).filter_by(fk_clase=data.id_clase, fk_alumno=data.id_alumno).first()
        if not evaluacion:
            raise HTTPException(status_code=404, detail="Evaluación no encontrada para ese alumno y clase")
        if not data.notas or len(data.notas) == 0:
            raise HTTPException(status_code=400, detail="Debes enviar al menos una nota")
        nota_final = round(sum(data.notas) / len(data.notas))
        evaluacion.nota_final_competencia = nota_final
        evaluacion.comentario = data.comentario or ""
        # Actualizar nivel de logro
        if nota_final >= 18:
            evaluacion.nivel_logro = "Excelente"
        elif 13 <= nota_final <= 17:
            evaluacion.nivel_logro = "Bueno"
        elif 8 <= nota_final <= 12:
            evaluacion.nivel_logro = "Regular"
        else:
            evaluacion.nivel_logro = "Insuficiente"
        db.commit()
        return {"mensaje": "Evaluación actualizada correctamente", "nota_final": nota_final}

@evaluaciones_router.delete("/{id_evaluacion}")
def eliminar_evaluacion(id_evaluacion: int, current_user: dict = Depends(require_supervisor_dep)):
    db = SessionLocal()
    evaluacion = db.query(Evaluacion).filter(Evaluacion.id_evaluacion == id_evaluacion).first()
    if not evaluacion:
        db.close()
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")
    db.delete(evaluacion)
    db.commit()
    db.close()
    return {"mensaje": "Evaluación eliminada correctamente"}