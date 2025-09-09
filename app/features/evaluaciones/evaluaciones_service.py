from fastapi import HTTPException
from datetime import date
from typing import List, Dict, Any
from sqlalchemy.orm import Session
from app.models.clases_model import Clase
from app.models.inscripcion_model import Inscripcion
from app.models.curso_competencia_model import CursoCompetencia
from app.models.competencias_model import Competencia
from app.models.evaluaciones_model import Evaluacion
from app.models.alumno_model import Alumno
from app.models.criterios_desempeno_model import CriterioDesempeno
from app.models.resultados_evaluacion_model import ResultadoEvaluacion
from app.db.session import SessionLocal

def crear_evaluaciones_para_alumno(clase_id, alumno_id):
    db = SessionLocal()
    # Validar existencia de la clase
    clase = db.query(Clase).filter_by(id_clase=clase_id).first()
    if not clase:
        db.close()
        raise HTTPException(status_code=404, detail="Clase no encontrada")

    # Validar existencia del alumno y su inscripción en la clase
    inscripcion = db.query(Inscripcion).filter_by(fk_clase=clase_id, fk_alumno=alumno_id).first()
    if not inscripcion:
        db.close()
        raise HTTPException(status_code=404, detail="El alumno no está inscrito en esta clase")

    # Obtener el curso de la clase
    curso_id = clase.fk_curso

    # Buscar las competencias asociadas al curso
    competencias_ids = db.query(CursoCompetencia.fk_competencia).filter_by(fk_curso=curso_id).all()
    competencias_ids = [c[0] for c in competencias_ids]
    competencias = db.query(Competencia).filter(Competencia.id_competencia.in_(competencias_ids), Competencia.tipo.in_(["genérica", "específica"])).all()

    if not competencias:
        db.close()
        raise HTTPException(status_code=400, detail="No se encontraron competencias para este curso")

    # Crear evaluaciones para cada competencia
    evaluaciones_creadas = []
    for competencia in competencias:
        evaluacion = Evaluacion(
            fk_clase=clase_id,
            fk_alumno=alumno_id,
            fk_competencia=competencia.id_competencia,
            fecha_evaluacion=date.today()
        )
        db.add(evaluacion)
        db.commit()
        db.refresh(evaluacion)
        evaluaciones_creadas.append({
            "id_evaluacion": evaluacion.id_evaluacion,
            "competencia": competencia.nombre,
            "tipo": competencia.tipo
        })

    db.close()
    return {"mensaje": "Evaluaciones creadas con éxito", "evaluaciones": evaluaciones_creadas}


def get_todas_evaluaciones(db: Session) -> List[Dict[str, Any]]:
    """Obtiene todas las evaluaciones con información completa de competencias incluyendo código y tipo."""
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


def calificar_competencia_service(db: Session, data) -> Dict[str, Any]:
    """Registra la evaluación de un alumno en una competencia, con notas por criterio."""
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
        return {
            "error": True,
            "detalle": f"Esta competencia requiere {cantidad_criterios} notas (criterios) para ser calificada.",
            "criterios": [c.nombre for c in criterios]
        }
    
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
    
    # Guardar las puntuaciones por criterio
    for i, criterio in enumerate(criterios):
        resultado_criterio = ResultadoEvaluacion(
            fk_evaluacion=evaluacion.id_evaluacion,
            fk_criterio=criterio.id_criterio,
            puntuacion=data.puntuacion[i]
        )
        db.add(resultado_criterio)
    
    db.commit()
    
    return {
        "error": False,
        "id_evaluacion": evaluacion.id_evaluacion,
        "id_clase": evaluacion.fk_clase,
        "id_alumno": evaluacion.fk_alumno,
        "id_competencia": evaluacion.fk_competencia
    }


def listar_alumnos_evaluados_por_clase_service(db: Session, id_clase: int) -> Dict[str, Any]:
    """Lista los alumnos evaluados en una clase, con detalles de evaluación incluyendo código y tipo de competencia y notas por criterio."""
    clase = db.query(Clase).filter_by(id_clase=id_clase).first()
    nombre_clase = clase.nrc if clase else None
    evaluaciones = db.query(Evaluacion).filter_by(fk_clase=id_clase).all()
    alumnos_evaluados = []
    
    for ev in evaluaciones:
        alumno = db.query(Alumno).filter_by(id_alumno=ev.fk_alumno).first()
        competencia = db.query(Competencia).filter_by(id_competencia=ev.fk_competencia).first()
        criterios = db.query(CriterioDesempeno).filter_by(fk_competencia=ev.fk_competencia).all()
        
        # Obtener los resultados por criterio
        resultados_criterios = db.query(ResultadoEvaluacion).filter_by(fk_evaluacion=ev.id_evaluacion).all()
        
        competencia_info = {
            "id_competencia": competencia.id_competencia if competencia else None,
            "codigo": competencia.codigo if competencia else None,
            "nombre": competencia.nombre if competencia else None,
            "tipo": competencia.tipo if competencia else None
        }
        
        criterios_detallados = []
        criterios_nombres = []  
        
        for criterio in criterios:
            criterios_nombres.append(criterio.nombre)
            
            resultado = next(
                (r for r in resultados_criterios if r.fk_criterio == criterio.id_criterio), 
                None
            )
            
            if resultado:
            
                puntuacion = resultado.puntuacion
                if puntuacion >= 18:
                    nivel = "Logro destacado"
                elif 13 <= puntuacion <= 17:
                    nivel = "Logro esperado"
                elif 8 <= puntuacion <= 12:
                    nivel = "En proceso"
                else:
                    nivel = "En inicio"
                
                criterios_detallados.append({
                    "id_criterio": criterio.id_criterio,
                    "nombre": criterio.nombre,
                    "puntuacion": puntuacion,
                    "nivel": nivel,
                    "comentario": None  
                })
            else:
                criterios_detallados.append({
                    "id_criterio": criterio.id_criterio,
                    "nombre": criterio.nombre,
                    "puntuacion": 0,
                    "nivel": "Sin evaluar",
                    "comentario": None
                })
        
        alumnos_evaluados.append({
            "id_alumno": ev.fk_alumno,
            "nombre_alumno": alumno.nombres if alumno else None,
            "codigo_alumno": alumno.codigo if alumno else None,
            "estado": alumno.estado if alumno else None,
            "competencia": competencia_info,
            "criterios": criterios_nombres,  # Para compatibilidad hacia atrás
            "criterios_detallados": criterios_detallados,  # Nueva información detallada
            "nota": ev.nota_final_competencia,
            "nivel_logro": ev.nivel_logro,
            "comentario": ev.comentario
        })
        
    return {
        "clase": nombre_clase,
        "alumnos_evaluados": alumnos_evaluados
    }


def actualizar_evaluacion_service(db: Session, data) -> Dict[str, Any]:
    """Actualiza la nota y comentario de una evaluación existente."""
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


def eliminar_evaluacion_service(db: Session, id_evaluacion: int) -> Dict[str, str]:
    """Elimina una evaluación por su ID."""
    evaluacion = db.query(Evaluacion).filter(Evaluacion.id_evaluacion == id_evaluacion).first()
    if not evaluacion:
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")
    
    db.delete(evaluacion)
    db.commit()
    return {"mensaje": "Evaluación eliminada correctamente"}