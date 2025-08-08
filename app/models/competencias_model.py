from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class Competencia(Base):
    __tablename__ = "competencias"

    id_competencia = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), index=True)
    nombre = Column(String(100), index=True, nullable=False)
    tipo = Column(String(25), index=True, nullable=False)
    descripcion = Column(String(255))
    documento_pdf = Column(String(255), nullable=True)  # Ruta o nombre del PDF
    nota = Column(String(20), nullable=True)  # Puedes cambiar a Float si lo prefieres
    
    # Relación uno a muchos con Criterios de Desempeño (comentada para evitar error de importación)
    # criterios_desempeno = relationship("CriterioDesempeno", back_populates="competencia")