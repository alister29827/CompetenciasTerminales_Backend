from pydantic import BaseModel

class InscripcionCreate(BaseModel):
    fk_alumno: int
    fk_clase: int
