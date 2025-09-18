from pydantic import BaseModel
from datetime import date, time, datetime
from decimal import Decimal
from typing import List, Optional

# Esquema para datos de evaluación simplificado
class EvaluacionClase(BaseModel):
    id_evaluacion: int
    id_alumno: int
    nombre_estudiante: str
    codigo_estudiante: str
    comentario: str = None
    nombre_competencia: str
    codigo_competencia: Optional[str] = None
    id_competencia: int
    tipo_competencia: str = None
    nota: float = None
    nivel_logro: str = None
    nombre_docente: str = None
    
    class Config:
        from_attributes = True

# Esquema para datos de evaluación en reportes (alias de EvaluacionClase)
class EvaluacionReporte(BaseModel):
    id_evaluacion: int
    nombre_estudiante: str
    codigo_estudiante: str
    comentario: Optional[str] = None
    nombre_competencia: str
    codigo_competencia: Optional[str] = None
    id_competencia: int
    nota: Optional[float] = None
    nivel_logro: Optional[str] = None
    fecha_evaluacion: Optional[datetime] = None
    nombre_docente: Optional[str] = None
    
    class Config:
        from_attributes = True

# Esquema para generar reporte de evaluados seleccionados
class GenerarReporteRequest(BaseModel):
    id_clase: int
    evaluaciones_seleccionadas: List[int]  # Lista de IDs de evaluaciones
    fecha_reporte: date
    hora_inicio: time = None
    hora_fin: time = None
    
class ReporteGeneradoResponse(BaseModel):
    id_clase: Optional[int] = None
    nrc: str
    nombre_curso: str
    total_evaluaciones: int
    fecha_reporte: date
    evaluaciones: List[EvaluacionClase]
    
    class Config:
        from_attributes = True