from pydantic import BaseModel, Field
from typing import Optional, List

class CompetenciaBase(BaseModel):
    codigo: Optional[str] = Field(None, max_length=50, description="Código único de la competencia")
    nombre: str = Field(..., max_length=100)
    tipo: str = Field(
        ...,
        max_length=25,
        pattern="^(Competencia Especifica|Competencia Generica)$",
        description="Tipo de competencia: 'Competencia Especifica' o 'Competencia Generica'"
    )
    descripcion: Optional[str] = None
    documento_pdf: Optional[str] = None
    criterios_desempeno: Optional[List['CriterioDesempenoResponse']] = Field(default=None, description="Lista de criterios de desempeño")

class CompetenciaCreate(CompetenciaBase):
    nombre: str
    tipo: Optional[str]
    criterios_desempeno: Optional[List['CriterioDesempenoResponse']] = Field(default=None, description="Lista de criterios de desempeño")

class CompetenciaResponse(BaseModel):
    id_competencia: int
    codigo: Optional[str]
    nombre: Optional[str]
    tipo: Optional[str]
    descripcion: Optional[str]
    documento_pdf: Optional[str] = None
    criterios_desempeno: List['CriterioDesempenoResponse'] = []

    class Config:
        from_attributes = True

class CompetenciaClaseResponse(BaseModel):
    id_competencia: int
    codigo: Optional[str]
    nombre: str
    tipo: Optional[str] = None
    criterios_desempeno: List['CriterioDesempenoResponse'] = []

    class Config:
        from_attributes = True

class CriterioDesempenoBase(BaseModel):
    fk_competencia: int
    nombre: str = Field(..., max_length=255)

class CriterioDesempenoCreate(CriterioDesempenoBase):
    pass

class CriterioDesempenoResponse(BaseModel):
    id_criterio: int
    fk_competencia: int
    nombre: str

    class Config:
        from_attributes = True