from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.models.base import Base 

class CriterioDesempeno(Base):
    __tablename__ = "criterios_desempeno"
    id_criterio_desempeno = Column(Integer, primary_key=True, index=True) 
    fk_competencia = Column(Integer, ForeignKey("competencias.id_competencia"), nullable=False)
    nombre = Column(Text, nullable=False)
    competencia = relationship("Competencia", back_populates="criterios")