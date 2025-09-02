from sqlalchemy import Column, Integer, ForeignKey, Date, Float, String
from app.models.base import Base

class Evaluacion(Base):
    __tablename__ = 'evaluaciones'
    id_evaluacion = Column(Integer, primary_key=True, autoincrement=True)
    fk_alumno = Column(Integer, ForeignKey('alumnos.id_alumno'), nullable=False)
    fk_competencia = Column(Integer, ForeignKey('competencias.id_competencia'), nullable=False)
    fk_rubrica = Column(Integer, ForeignKey('rubricas.id_rubrica'), nullable=False)
    nota = Column(Float, nullable=False)
    comentario = Column(String(255), nullable=True)
    nivel_logro = Column(String(50), nullable=True)
