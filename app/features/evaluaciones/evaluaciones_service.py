from fastapi import HTTPException
from datetime import date
from app.models.clases_model import Clase
from app.models.inscripcion_model import Inscripcion
from app.models.curso_competencia_model import CursoCompetencia
from app.models.competencias_model import Competencia
from app.models.evaluaciones_model import Evaluacion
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