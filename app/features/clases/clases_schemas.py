from pydantic import BaseModel


class ClaseBase(BaseModel):
    nrc: str
    fk_curso: int
    fk_docente: int

class ClaseCreate(ClaseBase):
    pass

class ClaseUpdate(BaseModel):
    nrc: str | None = None
    fk_curso: int | None = None
    fk_docente: int | None = None

class ClaseEnrichedResponse(BaseModel):
    id_clase: int
    nrc: str
    nombre_curso: str
    sede: str
    nombre_docente: str
    codigo_docente: str
    fk_curso: int
    fk_docente: int


    class Config:
        from_attributes = True
