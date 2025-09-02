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
class EvaluacionResponse(BaseModel):
    id_evaluacion: int
    competencia: str
    tipo: str

class EvaluacionesListResponse(BaseModel):
    success: bool
    data: List[EvaluacionResponse]
