from pydantic import BaseModel
from typing import Optional

class ResultadoEvaluacionCreate(BaseModel):
    fk_evaluacion: int
    fk_criterio: int
    fk_rubrica: int
    comentario: Optional[str] = None

class ResultadoEvaluacionOut(BaseModel):
    id_resultado: int
    fk_evaluacion: int
    fk_criterio: int
    fk_rubrica: int
    comentario: Optional[str]

    class Config:
        from_attributes = True
