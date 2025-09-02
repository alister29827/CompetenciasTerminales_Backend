from pydantic import BaseModel
from datetime import date, time
from decimal import Decimal

# Esquemas para sesiones de evaluación
class SesionEvaluacionBase(BaseModel):
    fk_clase: int
    fk_docente_evaluador: int
    fk_evaluacion: int
    fecha_evaluacion: date
    hora_inicio: time
    hora_fin: time

class SesionEvaluacionCreate(SesionEvaluacionBase):
    pass

class SesionEvaluacionUpdate(SesionEvaluacionBase):
    pass

class SesionEvaluacionResponse(SesionEvaluacionBase):
    id_sesion: int 
    
    class Config:
        from_attributes = True

# Esquemas para datos de evaluación
class DatosEvaluacionResponse(BaseModel):
    id_evaluacion: int
    nombre_estudiante: str
    nota: Decimal
    nombre_asignatura: str
    nrc: str
    nombre_competencia: str
    fecha_evaluacion: date
    
    class Config:
        from_attributes = True

# Esquema para reporte completo
class ReporteCompleto(BaseModel):
    # Datos de la evaluación
    id_evaluacion: int
    nombre_estudiante: str
    nota: Decimal
    nombre_asignatura: str
    nrc: str
    nombre_competencia: str
    fecha_evaluacion_original: date
    
    # Datos de la sesión
    id_sesion: int
    fecha_sesion: date
    hora_inicio: time
    hora_fin: time
    nombre_docente_evaluador: str
    
    class Config:
        from_attributes = True

# Esquema para listar evaluaciones disponibles
class EvaluacionDisponible(BaseModel):
    id_evaluacion: int
    nombre_estudiante: str
    nota: Decimal
    nombre_asignatura: str
    nrc: str
    nombre_competencia: str
    fecha_evaluacion: date
    
    class Config:
        from_attributes = True