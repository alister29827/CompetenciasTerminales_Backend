
from pydantic import BaseModel
from typing import Optional, List

class CompetenciaInfo(BaseModel):
	id_competencia: int
	codigo: Optional[str]
	nombre: str
	tipo: str

class DocenteInfo(BaseModel):
	id_usuario: int
	nombre: str
	nombre_usuario: str
	email: str
	codigo_docente: str
	competencias: List[CompetenciaInfo] = []

class Token(BaseModel):
	access_token: str
	token_type: str
	rol: str
	docente: DocenteInfo

class TokenData(BaseModel):
	codigo_docente: str | None = None

class UserLogin(BaseModel):
	codigo_docente: str 
	contraseña: str
