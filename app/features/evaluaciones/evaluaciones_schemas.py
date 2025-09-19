from pydantic import BaseModel, field_validator
from typing import List, Optional, Union

# --- Esquemas para POST /calificar ---
class CalificarSimpleRequest(BaseModel):
    id_clase: int
    id_alumno: int
    id_competencia: int
    puntuacion: list[int] # Permite enviar varias notas, una por cada criterio
    comentario: str = "" # Comentario opcional

class CalificarSimpleResponse(BaseModel):
    id_evaluacion: int
    id_clase: int
    id_alumno: int
    id_competencia: int

# --- Esquemas para GET /evaluaciones ---
class CompetenciaEvaluacionInfo(BaseModel):
    id_competencia: int
    codigo: Optional[str]
    nombre: str
    tipo: str

# --- Esquema para los criterios con sus notas ---
class CriterioConNota(BaseModel):
    id_criterio: int
    nombre: str
    puntuacion: int
    nivel: str
    comentario: Optional[str] = None

class AlumnoEvaluadoResponse(BaseModel):
    id_alumno: int
    nombre_alumno: Optional[str]
    codigo_alumno: Optional[str]
    estado: Optional[str]
    competencia: CompetenciaEvaluacionInfo
    criterios: List[str]  # Para compatibilidad hacia atrás
    criterios_detallados: List[CriterioConNota]  # Nueva información detallada
    nota: Optional[float]
    nivel_logro: Optional[str]
    comentario: Optional[str]

class EvaluacionResponse(BaseModel):
    id_evaluacion: int
    competencia: str
    codigo_competencia: str
    tipo: str


# --- Esquema para respuesta de docente y alumnos evaluados en clase ---
class DocenteEvaluadorInfo(BaseModel):
    id_docente: int
    nombre_docente: str
    codigo_docente: Optional[str]

class AlumnoEvaluadoDocenteResponse(BaseModel):
    id_alumno: int
    nombre_alumno: Optional[str]
    codigo_alumno: Optional[str]
    nota: Optional[float]
    nivel_logro: Optional[str]

class EvaluadosDocenteClaseResponse(BaseModel):
    docente: DocenteEvaluadorInfo
    alumnos_evaluados: List[AlumnoEvaluadoDocenteResponse]

# --- Modificación solicitada: incluir campo nota en la respuesta de calificación ---
class CalificarSimpleResponse(BaseModel):
    id_evaluacion: int
    id_clase: int
    id_alumno: int
    id_competencia: int
    nota: Optional[float] = None  
