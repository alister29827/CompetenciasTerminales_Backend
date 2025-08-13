from app.models.resultados_evaluacion_model import ResultadoEvaluacion
from app.db.session import SessionLocal

def crear_resultado_evaluacion(data):
    db = SessionLocal()
    nuevo = ResultadoEvaluacion(**data.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    db.close()
    return nuevo

def listar_resultados():
    db = SessionLocal()
    resultados = db.query(ResultadoEvaluacion).all()
    db.close()
    return resultados
