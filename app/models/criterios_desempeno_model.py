from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.session import Base # Importamos la clase Base desde session.py

class CriterioDesempeno(Base):
    __tablename__ = "criterios_desempeno"

    id_criterio = Column(Integer, primary_key=True, index=True)
    fk_competencia = Column(Integer, ForeignKey("competencias.id_competencia"), nullable=False)
    nombre = Column(String(255), index=True, nullable=False)
    
    # Relación de vuelta a la competencia
    competencia = relationship("Competencia", back_populates="criterios_desempeno")
