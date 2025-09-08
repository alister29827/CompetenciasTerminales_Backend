from sqlalchemy import Column, Integer, ForeignKey, String
from app.models.base import Base

class Inscripcion(Base):
    __tablename__ = 'inscripciones'
    id_inscripcion = Column(Integer, primary_key=True, autoincrement=True)
    fk_alumno = Column(Integer, ForeignKey('alumnos.id_alumno'), nullable=False)
    fk_clase = Column(Integer, ForeignKey('clases.id_clase'), nullable=False)
    estado = Column(String(50), nullable=True)
