from sqlalchemy import Column, Integer, String
from app.models.base import Base

class Clase(Base):
    __tablename__ = 'clases'
    id_clase = Column(Integer, primary_key=True)
    nrc = Column(String(50), nullable=False)
    fk_curso = Column(Integer, nullable=False)
    fk_docente = Column(Integer, nullable=False)
