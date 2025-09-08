from pydantic import BaseModel
from typing import List, Optional

class CursoBase(BaseModel):
    nombre: str
    sede: str

class CompetenciaResponse(BaseModel):
    id_competencia: int
    codigo: str
<<<<<<< HEAD
    nombre: str
=======
    nombre: Optional[str]
>>>>>>> 2d103f4e02d68a1fd1083630fd917ccc12058343
    tipo: Optional[str]

    class Config:
        orm_mode = True

class CursoResponse(CursoBase):
    id_curso: int
    competencias: List[CompetenciaResponse] = []

    class Config:
        orm_mode = True

class CursoCreate(CursoBase):
    competencias_list: Optional[List[int]] = None

class EstudianteParaCarga(BaseModel):
    codigo: str
    nombres: str

class CursoCompletoCreate(BaseModel):
    nombre_curso: str
    sede: str
    nrc: str
    id_docente: int 
    estudiantes: List[EstudianteParaCarga] 

    class Config:
        orm_mode = True