from pydantic import BaseModel
from typing import Optional
from datetime import date

class EvaluacionCreate(BaseModel):
    fk_alumno: int
    fk_competencia: int
    fk_rubrica: int
    puntuacion: float
    comentario: Optional[str] = None

class EvaluacionOut(BaseModel):
    id_evaluacion: int
    fk_alumno: int
    fk_competencia: int
    fk_rubrica: int
    puntuacion: float
    comentario: Optional[str]

    class Config:
        from_attributes = True
