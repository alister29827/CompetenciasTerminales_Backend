from app.models.inscripcion_model import Inscripcion
from app.db.session import SessionLocal

def crear_inscripcion(fk_alumno: int, fk_clase: int):
    db = SessionLocal()
    nueva = Inscripcion(fk_alumno=fk_alumno, fk_clase=fk_clase)
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    db.close()
    return nueva
