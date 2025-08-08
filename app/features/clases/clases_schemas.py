from pydantic import BaseModel


class ClaseBase(BaseModel):
    nrc: str
    fk_curso: int
    fk_docente: int

class ClaseCreate(ClaseBase):
    pass

class ClaseEnrichedResponse(BaseModel):
    id_clase: int
    nrc: str
    nombre_curso: str
    sede: str
    nombre_docente: str
    fk_curso: int
    fk_docente: int

    class Config:
        from_attributes = True
