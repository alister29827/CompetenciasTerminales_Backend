from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from db.session import Base # Importamos la clase Base desde session.py

class Competencia(Base):
    __tablename__ = "competencias"

    id_competencia = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), index=True)
    nombre = Column(String(100), index=True, nullable=False)
    tipo = Column(String(25), index=True, nullable=False)
    descripcion = Column(String(255))
    
    # Relación uno a muchos con Criterios de Desempeño
    criterios_desempeno = relationship("CriterioDesempeno", back_populates="competencia")