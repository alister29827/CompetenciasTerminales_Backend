from sqlalchemy import Column, Integer, ForeignKey, Date, String, Text, Numeric
from app.models.base import Base

class Evaluacion(Base):
    __tablename__ = 'evaluaciones'
    id_evaluacion = Column(Integer, primary_key=True, autoincrement=True)

    fk_clase = Column(Integer, ForeignKey('clases.id_clase', ondelete="CASCADE"), nullable=False)
    fk_alumno = Column(Integer, ForeignKey('alumnos.id_alumno', ondelete="CASCADE"), nullable=False)
    fk_docente_evaluador = Column(Integer, ForeignKey('usuarios.id_usuario', ondelete="SET NULL"), nullable=True)
    fk_competencia = Column(Integer, ForeignKey('competencias.id_competencia', ondelete="RESTRICT"), nullable=False)
    fecha_evaluacion = Column(Date, nullable=False)
    nota_final_competencia = Column(Numeric(5,2), nullable=True)
    nivel_logro = Column(String(50), nullable=True)
    comentario = Column(Text, nullable=True)

