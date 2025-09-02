from sqlalchemy import Column, Integer, ForeignKey, String
from app.models.base import Base

class ResultadoEvaluacion(Base):
    __tablename__ = 'resultados_evaluacion'
    id_resultado = Column(Integer, primary_key=True, autoincrement=True)
    fk_evaluacion = Column(Integer, ForeignKey('evaluaciones.id_evaluacion'), nullable=False)
    fk_criterio = Column(Integer, ForeignKey('criterios_desempeno.id_criterio'), nullable=False)
    puntuacion = Column(Integer, nullable=False)
