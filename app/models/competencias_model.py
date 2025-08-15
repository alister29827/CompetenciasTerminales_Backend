from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from app.models.base import Base

class Competencia(Base):
    __tablename__ = "competencias"

    id_competencia = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), unique=True, index=True)
    nombre = Column(String(100), index=True, nullable=False)
    tipo = Column(String(25), index=True, nullable=False)
    descripcion = Column(Text, nullable=True)
    documento_pdf = Column(String(255), nullable=True)

    
    criterios = relationship(
        "CriterioDesempeno", 
        back_populates="competencia",
        cascade="all, delete-orphan" 
    )
