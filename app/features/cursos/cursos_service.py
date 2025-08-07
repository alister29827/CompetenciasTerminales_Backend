
from sqlalchemy.orm import Session
from app.models.curso_model import Curso
from .cursos_schemas import CursoCreate


def crear_curso(db: Session, curso_data: CursoCreate):
    nuevo_curso = Curso(
        nombre=curso_data.nombre,
        sede=curso_data.sede
    )
    db.add(nuevo_curso)
    db.commit()
    db.refresh(nuevo_curso)
    return nuevo_curso

def listar_cursos(db: Session):
    return db.query(Curso).all()
