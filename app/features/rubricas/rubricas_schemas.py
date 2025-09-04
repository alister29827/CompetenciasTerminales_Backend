from pydantic import BaseModel

class RubricaCreate(BaseModel):
    fk_criterio: int
    nivel_logro: str
    puntuacion: int

class RubricaOut(BaseModel):
    id_rubrica: int
    fk_criterio: int
    nivel_logro: str
    puntuacion: int

    class Config:
        from_attributes = True
