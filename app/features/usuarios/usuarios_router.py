
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from .usuarios_service import (
	get_usuarios, get_usuario, create_usuario, update_usuario, delete_usuario,
	get_roles, get_rol, create_rol, delete_rol
)
from .usuarios_schemas import UsuarioCreate, UsuarioResponse, RolCreate, RolResponse

usuarios_router = APIRouter()
roles_router = APIRouter()

# --- Endpoints Roles ---
@roles_router.get("/roles", response_model=List[RolResponse])
def listar_roles(db: Session = Depends(get_db)):
	return get_roles(db)

@roles_router.get("/roles/{rol_id}", response_model=RolResponse)
def obtener_rol(rol_id: int, db: Session = Depends(get_db)):
	return get_rol(rol_id, db)

@roles_router.post("/roles", response_model=RolResponse, status_code=201)
def crear_rol(rol: RolCreate, db: Session = Depends(get_db)):
	return create_rol(rol.nombre_rol, db)

@roles_router.delete("/roles/{rol_id}", status_code=204)
def eliminar_rol(rol_id: int, db: Session = Depends(get_db)):
	delete_rol(rol_id, db)
	return

# --- Endpoints Usuarios ---
@usuarios_router.get("/usuarios", response_model=List[UsuarioResponse])
def listar_usuarios(db: Session = Depends(get_db)):
	return get_usuarios(db)

@usuarios_router.get("/usuarios/{usuario_id}", response_model=UsuarioResponse)
def obtener_usuario(usuario_id: int, db: Session = Depends(get_db)):
	return get_usuario(usuario_id, db)

@usuarios_router.post("/usuarios", response_model=UsuarioResponse, status_code=201)
def crear_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
	return create_usuario(usuario, db)

@usuarios_router.put("/usuarios/{usuario_id}", response_model=UsuarioResponse)
def actualizar_usuario(usuario_id: int, usuario: UsuarioCreate, db: Session = Depends(get_db)):
	return update_usuario(usuario_id, usuario, db)

@usuarios_router.delete("/usuarios/{usuario_id}", status_code=204)
def eliminar_usuario(usuario_id: int, db: Session = Depends(get_db)):
	delete_usuario(usuario_id, db)
	return

