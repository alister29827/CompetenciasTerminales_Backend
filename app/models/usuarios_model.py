from sqlalchemy import Column, Integer, String, ForeignKey
from app.models.base import Base

class Usuario(Base):
    __tablename__ = 'usuarios'
    id_usuario = Column(Integer, primary_key=True)
    nombre = Column(String(100))
    nombre_usuario = Column(String(100))
    contraseña_hash = Column(String(255))
    email = Column(String(100))
    codigo_docente = Column(String(20))  # String para códigos de docente