from sqlalchemy import Column, Integer, ForeignKey, Date, Float, String
from app.models.base import Base

class Evaluacion(Base):
    __tablename__ = 'evaluaciones'
    id_evaluacion = Column(Integer, primary_key=True, autoincrement=True)
    fk_alumno = Column(Integer, ForeignKey('alumnos.id_alumno'), nullable=False)
    fk_competencia = Column(Integer, ForeignKey('competencias.id_competencia'), nullable=False)
    fk_rubrica = Column(Integer, ForeignKey('rubricas.id_rubrica'), nullable=False)
    puntuacion = Column(Float, nullable=False)
    comentario = Column(String(255), nullable=True)
    # Si quieres mantener los campos anteriores, agrégalos aquí
    # fk_inscripcion = Column(Integer, ForeignKey('inscripciones.id_inscripcion'), nullable=True)
    # fk_docente_evaluador = Column(Integer, nullable=True)
    # fecha_evaluacion = Column(Date, nullable=True)
    # nota_final_competencia = Column(Float, nullable=True)
