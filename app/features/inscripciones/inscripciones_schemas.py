from pydantic import BaseModel
from typing import List, Optional

class InscripcionCreate(BaseModel):
    fk_alumno: int
    fk_clase: int

class AlumnoInscritoResponse(BaseModel):
    id_alumno: int
    nombre_alumno: str
    codigo_alumno: str
    estado: Optional[str] = None

class InscripcionesClaseResponse(BaseModel):
    clase: str
    alumnos_inscritos: List[AlumnoInscritoResponse]
class InscripcionEstadoUpdate(BaseModel):
    estado: str