from fastapi import HTTPException
from app.models.evaluaciones_model import Evaluacion
from app.models.resultados_evaluacion_model import ResultadoEvaluacion
from app.db.session import SessionLocal

def registrar_resultados_evaluacion(id_evaluacion, resultados):
    db = SessionLocal()
    # Validar existencia de la evaluación
    evaluacion = db.query(Evaluacion).filter_by(id_evaluacion=id_evaluacion).first()
    if not evaluacion:
        db.close()
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")
    resultados_guardados = []
    for item in resultados:
        resultado = ResultadoEvaluacion(
            fk_evaluacion=id_evaluacion,
            fk_criterio=item.fk_criterio,
            puntuacion=item.puntuacion
        )
        db.add(resultado)
        db.commit()
        db.refresh(resultado)
        resultados_guardados.append({
            "fk_criterio": resultado.fk_criterio,
            "puntuacion": resultado.puntuacion
        })
    db.close()
    return {
        "success": True,
        "mensaje": "Resultados guardados correctamente",
        "resultados_guardados": resultados_guardados
    }

def listar_resultados():
    db = SessionLocal()
    resultados = db.query(ResultadoEvaluacion).all()
    db.close()
    return resultados
