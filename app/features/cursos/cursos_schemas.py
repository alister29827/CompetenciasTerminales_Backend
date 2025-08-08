from pydantic import BaseModel
from typing import List, Optional

# Esquema para la información de un estudiante a cargar
class EstudianteParaCarga(BaseModel):
    codigo: str
    nombres: str
    # puedes añadir más campos si los necesitas

# Esquema principal para la creación desde el formulario
class CursoCompletoCreate(BaseModel):
    nombre_curso: str
    sede: str
    nrc: str
    id_docente: int # El ID del docente a cargo
    estudiantes: List[EstudianteParaCarga] # Una lista de estudiantes

    class Config:
        orm_mode = True

class CursoBase(BaseModel):
    nombre: str
    sede: str

class CursoCreate(CursoBase):
    pass

class CursoResponse(CursoBase):
    id_curso: int
    class Config:
        orm_mode = True