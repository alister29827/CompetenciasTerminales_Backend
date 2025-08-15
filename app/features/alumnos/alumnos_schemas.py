from pydantic import BaseModel

class AlumnoBase(BaseModel):
    codigo: str
    nombres: str
    estado: str

class AlumnoCreate(AlumnoBase):
    pass

class AlumnoUpdate(BaseModel):
    codigo: str | None = None
    nombres: str | None = None
    estado: str | None = None

class AlumnoResponse(AlumnoBase):
    id_alumno: int

    class Config:
        from_attributes = True
