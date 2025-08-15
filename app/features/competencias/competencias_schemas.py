from pydantic import BaseModel, Field
from typing import Optional, List

# --- Competencias Schemas ---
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
    documento_pdf: Optional[str] = None  # Ruta o nombre del PDF
    criterios_desempeno: Optional[List[str]] = Field(default=None, description="Lista de criterios de desempeño (solo nombres)")

class CompetenciaCreate(CompetenciaBase):
    nombre: str
    tipo: str
    criterios_desempeno: Optional[List[str]] = Field(default=None, description="Lista de criterios de desempeño (solo nombres)")

class CompetenciaResponse(BaseModel):
    id_competencia: int
    codigo: Optional[str]
    nombre: str
    tipo: str
    descripcion: Optional[str]
    documento_pdf: Optional[str] = None
    criterios_desempeno: List['CriterioDesempenoResponse'] = [] # Relación uno a muchos

    class Config:
        from_attributes = True

# --- Criterios de Desempeño Schemas ---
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