from app.models.rubrica_model import Rubrica
from app.db.session import SessionLocal

def crear_rubrica(rubrica_data):
    db = SessionLocal()
    nueva = Rubrica(**rubrica_data.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    db.close()
    return nueva

def listar_rubricas():
    db = SessionLocal()
    rubricas = db.query(Rubrica).all()
    db.close()
    return rubricas
