
from sqlalchemy import Column, Integer, String, ForeignKey
from app.models.base import Base
from app.models.criterios_desempeno_model import CriterioDesempeno

class Rubrica(Base):
    __tablename__ = 'rubricas'
    id_rubrica = Column(Integer, primary_key=True, autoincrement=True)
    fk_criterio = Column(Integer, ForeignKey('criterios_desempeno.id_criterio'), nullable=False)
    nivel_logro = Column(String(100), nullable=False)
    puntuacion = Column(Integer, nullable=False)
