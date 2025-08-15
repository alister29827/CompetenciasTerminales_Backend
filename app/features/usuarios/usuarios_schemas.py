
from pydantic import BaseModel, EmailStr
from typing import Optional

class RolBase(BaseModel):
	nombre_rol: str

class RolCreate(RolBase):
	pass

class RolResponse(RolBase):
	id_rol: int
	class Config:
		from_attributes = True


class UsuarioBase(BaseModel):
	nombre: str
	nombre_usuario: str
	email: EmailStr
	codigo_docente: int
	roles_id: list[int]


class UsuarioCreate(UsuarioBase):
	contraseña_hash: str


class UsuarioResponse(UsuarioBase):
	id_usuario: int
	class Config:
		from_attributes = True
