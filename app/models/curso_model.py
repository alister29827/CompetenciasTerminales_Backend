
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class Curso(Base):
    __tablename__ = 'cursos'
    id_curso = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    sede = Column(String(50))

    # Relación many-to-many con Competencia a través de curso_competencia
    competencias = relationship(
        "Competencia",
        secondary="curso_competencia",
        primaryjoin="Curso.id_curso==CursoCompetencia.fk_curso",
        secondaryjoin="Competencia.id_competencia==CursoCompetencia.fk_competencia",
        backref="cursos"
    )

