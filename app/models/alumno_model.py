
from sqlalchemy import Column, Integer, String
from app.models.base import Base

class Alumno(Base):
	__tablename__ = 'alumnos'
	id_alumno = Column(Integer, primary_key=True, autoincrement=True)
	codigo = Column(String(50), nullable=False)
	nombres = Column(String(100), nullable=False)
	estado = Column(String(20), nullable=False)
