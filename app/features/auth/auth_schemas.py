
from pydantic import BaseModel
from typing import Optional

class Token(BaseModel):
	access_token: str
	token_type: str
	rol: str

class TokenData(BaseModel):
	codigo_docente: str | None = None

class UserLogin(BaseModel):
	codigo_docente: str 
	contraseña: str
