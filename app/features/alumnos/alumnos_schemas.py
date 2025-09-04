from typing import List
from pydantic import BaseModel

class AlumnoBase(BaseModel):
    codigo: str
    nombres: str
    estado: str


class AlumnoCreate(AlumnoBase):
    pass

class AlumnosCreateRequest(BaseModel):
    alumnos: List[AlumnoCreate]
    id_clase: int

class AlumnoCreateResponse(BaseModel):
    id_alumno: int
    codigo: str
    nombres: str
    estado: str

    class Config:
        from_attributes = True

        
class AlumnoUpdate(BaseModel):
    codigo: str | None = None
    nombres: str | None = None
    estado: str | None = None

class AlumnoResponse(AlumnoBase):
    id_alumno: int

    class Config:
        from_attributes = True
