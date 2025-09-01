
from pydantic import BaseModel
from typing import Optional

class Token(BaseModel):
	access_token: str
	token_type: str
	rol: str

class TokenData(BaseModel):
	username: str | None = None

class UserLogin(BaseModel):
	nombre_usuario: str 
	contraseña: str
