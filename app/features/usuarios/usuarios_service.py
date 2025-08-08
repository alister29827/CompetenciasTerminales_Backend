
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.usuarios_model import Usuario
from app.models.roles_model import Rol

# --- CRUD Roles ---
def get_roles(db: Session):
	return db.query(Rol).all()

def get_rol(rol_id: int, db: Session):
	rol = db.query(Rol).filter(Rol.id_rol == rol_id).first()
	if not rol:
		raise HTTPException(status_code=404, detail="Rol no encontrado")
	return rol

def create_rol(nombre_rol: str, db: Session):
	if db.query(Rol).filter(Rol.nombre_rol == nombre_rol).first():
		raise HTTPException(status_code=400, detail="El rol ya existe")
	nuevo_rol = Rol(nombre_rol=nombre_rol)
	db.add(nuevo_rol)
	db.commit()
	db.refresh(nuevo_rol)
	return nuevo_rol

def delete_rol(rol_id: int, db: Session):
	rol = db.query(Rol).filter(Rol.id_rol == rol_id).first()
	if not rol:
		raise HTTPException(status_code=404, detail="Rol no encontrado")
	db.delete(rol)
	db.commit()

# --- CRUD Usuarios ---
def get_usuarios(db: Session):
	return db.query(Usuario).all()

def get_usuario(usuario_id: int, db: Session):
	usuario = db.query(Usuario).filter(Usuario.id_usuario == usuario_id).first()
	if not usuario:
		raise HTTPException(status_code=404, detail="Usuario no encontrado")
	return usuario

def create_usuario(usuario_data, db: Session):
	nuevo_usuario = Usuario(
		nombre=usuario_data.nombre,
		nombre_usuario=usuario_data.nombre_usuario,
		contraseña_hash=usuario_data.contraseña_hash,
		email=usuario_data.email
	)
	db.add(nuevo_usuario)
	db.commit()
	db.refresh(nuevo_usuario)
	return nuevo_usuario

def update_usuario(usuario_id: int, usuario_data, db: Session):
	usuario = db.query(Usuario).filter(Usuario.id_usuario == usuario_id).first()
	if not usuario:
		raise HTTPException(status_code=404, detail="Usuario no encontrado")
	usuario.nombre = usuario_data.nombre
	usuario.nombre_usuario = usuario_data.nombre_usuario
	usuario.contraseña_hash = usuario_data.contraseña_hash
	usuario.email = usuario_data.email
	db.commit()
	db.refresh(usuario)
	return usuario

def delete_usuario(usuario_id: int, db: Session):
	usuario = db.query(Usuario).filter(Usuario.id_usuario == usuario_id).first()
	if not usuario:
		raise HTTPException(status_code=404, detail="Usuario no encontrado")
	db.delete(usuario)
	db.commit()
