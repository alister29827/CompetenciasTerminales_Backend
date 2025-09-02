from sqlalchemy import Column, Integer, String, Date, Time, Text, ForeignKey, DateTime
from app.models.base import Base
from datetime import datetime

class SesionEvaluacion(Base):
    __tablename__ = 'sesiones_evaluacion'
    
    id_sesion = Column(Integer, primary_key=True, autoincrement=True)
    fk_clase = Column(Integer, ForeignKey('clases.id_clase'), nullable=False)
    fk_docente_evaluador = Column(Integer, ForeignKey('usuarios.id_usuario'), nullable=False)
    fk_evaluacion = Column(Integer, ForeignKey('evaluaciones.id_evaluacion'), nullable=False)
    fecha_evaluacion = Column(Date, nullable=False)
    hora_inicio = Column(Time, nullable=True)
    hora_fin = Column(Time, nullable=True)

class DetalleSesionEvaluacion(Base):
    __tablename__ = 'detalle_sesion_evaluaciones'
    
    id_detalle = Column(Integer, primary_key=True, autoincrement=True)
    fk_sesion = Column(Integer, ForeignKey('sesiones_evaluacion.id_sesion'), nullable=False)
    fk_evaluacion = Column(Integer, ForeignKey('evaluaciones.id_evaluacion'), nullable=False)
    nombre_estudiante = Column(String(200), nullable=False)
    codigo_estudiante = Column(String(50), nullable=False)
    comentario = Column(Text, nullable=True)
    nombre_competencia = Column(String(200), nullable=False)