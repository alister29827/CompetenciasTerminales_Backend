from sqlalchemy import Column, Integer, String
from app.models.base import Base

class Curso(Base):
    __tablename__ = 'cursos'
    id_curso = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    sede = Column(String(50))

