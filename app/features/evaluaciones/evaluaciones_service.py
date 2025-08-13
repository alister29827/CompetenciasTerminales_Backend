from app.models.evaluaciones_model import Evaluacion
from app.db.session import SessionLocal

def crear_evaluacion(evaluacion_data):
    db = SessionLocal()
    nueva = Evaluacion(**evaluacion_data.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    db.close()
    return nueva
