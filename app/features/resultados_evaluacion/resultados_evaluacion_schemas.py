from pydantic import BaseModel
from typing import Optional

class ResultadoEvaluacionCreate(BaseModel):
    fk_evaluacion: int
    fk_criterio: int
    puntuacion: int

class ResultadoEvaluacionOut(BaseModel):
    id_resultado: int
    fk_evaluacion: int
    fk_criterio: int
    puntuacion: int

    class Config:
        from_attributes = True
        

# Nuevas clases para el import solicitado en el router
class RegistrarResultadosRequest(BaseModel):
    id_evaluacion: int
    fk_evaluacion: int
    fk_criterio: int
    puntuacion: int

class RegistrarResultadosResponse(BaseModel):
    id_resultado: int
    fk_evaluacion: int
    fk_criterio: int
    puntuacion: int