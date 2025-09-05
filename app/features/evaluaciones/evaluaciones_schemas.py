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

class AlumnoEvaluadoResponse(BaseModel):
    id_alumno: int
    nombre_alumno: Optional[str]
    codigo_alumno: Optional[str]
    estado: Optional[str]
    competencia: CompetenciaEvaluacionInfo
    criterios: List[str]
    nota: Optional[float]
    nivel_logro: Optional[str]
    comentario: Optional[str]

class EvaluacionResponse(BaseModel):
    id_evaluacion: int
    competencia: str
    codigo_competencia: str
    tipo: str

class EvaluacionesListResponse(BaseModel):
    success: bool
    data: List[EvaluacionResponse]