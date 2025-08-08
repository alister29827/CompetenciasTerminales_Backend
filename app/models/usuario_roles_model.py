from sqlalchemy import Column, Integer, ForeignKey, Table
from app.models.base import Base

class UsuarioRol(Base):
    __tablename__ = 'usuario_roles'
    fk_usuario = Column(Integer, ForeignKey('usuarios.id_usuario', ondelete='CASCADE'), primary_key=True)
    fk_rol = Column(Integer, ForeignKey('roles.id_rol', ondelete='CASCADE'), primary_key=True)
