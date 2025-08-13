from sqlalchemy.orm import Session
from app.models.alumno_model import Alumno
from .alumnos_schemas import AlumnoCreate, AlumnoUpdate

def eliminar_alumno(db: Session, id_alumno: int):
    alumno = db.query(Alumno).filter(Alumno.id_alumno == id_alumno).first()
    if not alumno:
        return False
    db.delete(alumno)
    db.commit()
    return True

def crear_alumno(db: Session, alumno_data: AlumnoCreate):
    nuevo_alumno = Alumno(
        codigo=alumno_data.codigo,
        nombres=alumno_data.nombres,
        estado=alumno_data.estado
    )
    db.add(nuevo_alumno)
    db.commit()
    db.refresh(nuevo_alumno)
    return nuevo_alumno

def listar_alumnos(db: Session):
    return db.query(Alumno).all()

def actualizar_alumno(db: Session, id_alumno: int, alumno_update: AlumnoUpdate):
    alumno = db.query(Alumno).filter(Alumno.id_alumno == id_alumno).first()
    if not alumno:
        return None
    if alumno_update.codigo is not None:
        alumno.codigo = alumno_update.codigo
    if alumno_update.nombres is not None:
        alumno.nombres = alumno_update.nombres
    if alumno_update.estado is not None:
        alumno.estado = alumno_update.estado
    db.commit()
    db.refresh(alumno)
    return alumno