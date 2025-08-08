from sqlalchemy import Column, Integer, ForeignKey
from app.models.base import Base

class CursoCompetencia(Base):
    __tablename__ = 'curso_competencia'
    id = Column(Integer, primary_key=True)
    fk_curso = Column(Integer, ForeignKey('cursos.id_curso'), nullable=False)
    fk_competencia = Column(Integer, ForeignKey('competencias.id_competencia'), nullable=False)