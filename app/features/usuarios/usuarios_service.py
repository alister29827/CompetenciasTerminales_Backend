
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
	from app.models.usuario_roles_model import UsuarioRol
	usuarios = db.query(Usuario).all()
	usuarios_respuesta = []
	for usuario in usuarios:
		roles = db.query(UsuarioRol).filter(UsuarioRol.fk_usuario == usuario.id_usuario).all()
		roles_id = [r.fk_rol for r in roles]
		usuario_dict = {
			'id_usuario': usuario.id_usuario,
			'nombre': usuario.nombre,
			'nombre_usuario': usuario.nombre_usuario,
			'email': usuario.email,
			'codigo_docente': usuario.codigo_docente,
			'roles_id': roles_id
		}
		usuarios_respuesta.append(usuario_dict)
	return usuarios_respuesta

def get_usuario(usuario_id: int, db: Session):
	from app.models.usuario_roles_model import UsuarioRol
	usuario = db.query(Usuario).filter(Usuario.id_usuario == usuario_id).first()
	if not usuario:
		raise HTTPException(status_code=404, detail="Usuario no encontrado")
	roles = db.query(UsuarioRol).filter(UsuarioRol.fk_usuario == usuario.id_usuario).all()
	roles_id = [r.fk_rol for r in roles]
	usuario_dict = {
		'id_usuario': usuario.id_usuario,
		'nombre': usuario.nombre,
		'nombre_usuario': usuario.nombre_usuario,
		'email': usuario.email,
		'codigo_docente': usuario.codigo_docente,
		'roles_id': roles_id
	}
	return usuario_dict


def create_usuario(usuario_data, db: Session):
	# Validar que se proporcionen roles y codigo_docente
	if not usuario_data.roles_id or not isinstance(usuario_data.roles_id, list) or len(usuario_data.roles_id) == 0:
		raise HTTPException(status_code=400, detail="Se debe proporcionar al menos un rol para el usuario")
	if usuario_data.codigo_docente is None:
		raise HTTPException(status_code=400, detail="Se debe proporcionar el codigo_docente")

	# Validar que el nombre_usuario sea único
	if db.query(Usuario).filter(Usuario.nombre_usuario == usuario_data.nombre_usuario).first():
		raise HTTPException(status_code=400, detail="El nombre de usuario ya existe")

	# Validar que todos los roles existan
	roles = db.query(Rol).filter(Rol.id_rol.in_(usuario_data.roles_id)).all()
	if len(roles) != len(usuario_data.roles_id):
		raise HTTPException(status_code=404, detail="Uno o más roles no existen")

	from app.features.auth.auth_service import get_password_hash
	hashed_password = get_password_hash(usuario_data.contraseña_hash)
	nuevo_usuario = Usuario(
		nombre=usuario_data.nombre,
		nombre_usuario=usuario_data.nombre_usuario,
		contraseña_hash=hashed_password,
		email=usuario_data.email,
		codigo_docente=usuario_data.codigo_docente
	)
	db.add(nuevo_usuario)
	db.commit()
	db.refresh(nuevo_usuario)

	# Crear registros en usuario_roles
	from app.models.usuario_roles_model import UsuarioRol
	for rol_id in usuario_data.roles_id:
		usuario_rol = UsuarioRol(fk_usuario=nuevo_usuario.id_usuario, fk_rol=rol_id)
		db.add(usuario_rol)
	db.commit()

	# Respuesta con roles_id
	usuario_dict = {
		'id_usuario': nuevo_usuario.id_usuario,
		'nombre': nuevo_usuario.nombre,
		'nombre_usuario': nuevo_usuario.nombre_usuario,
		'email': nuevo_usuario.email,
		'codigo_docente': nuevo_usuario.codigo_docente,
		'roles_id': usuario_data.roles_id
	}
	return usuario_dict


def update_usuario(usuario_id: int, usuario_data, db: Session):
	usuario = db.query(Usuario).filter(Usuario.id_usuario == usuario_id).first()
	if not usuario:
		raise HTTPException(status_code=404, detail="Usuario no encontrado")


	# Validar que todos los roles existan
	roles = db.query(Rol).filter(Rol.id_rol.in_(usuario_data.roles_id)).all()
	if len(roles) != len(usuario_data.roles_id):
		raise HTTPException(status_code=404, detail="Uno o más roles no existen")

	# Hashear la contraseña antes de actualizar
	from app.features.auth.auth_service import get_password_hash
	hashed_password = get_password_hash(usuario_data.contraseña_hash)

	usuario.nombre = usuario_data.nombre
	usuario.nombre_usuario = usuario_data.nombre_usuario
	usuario.contraseña_hash = hashed_password
	usuario.email = usuario_data.email
	usuario.codigo_docente = usuario_data.codigo_docente
	db.commit()
	db.refresh(usuario)
	
	# Actualizar roles: eliminar los actuales y agregar los nuevos
	from app.models.usuario_roles_model import UsuarioRol
	db.query(UsuarioRol).filter(UsuarioRol.fk_usuario == usuario_id).delete()
	for rol_id in usuario_data.roles_id:
		usuario_rol = UsuarioRol(fk_usuario=usuario_id, fk_rol=rol_id)
		db.add(usuario_rol)
	db.commit()

	# Obtener los roles actuales para la respuesta
	roles_actuales = db.query(UsuarioRol).filter(UsuarioRol.fk_usuario == usuario_id).all()
	roles_id = [r.fk_rol for r in roles_actuales]

	usuario_dict = {
		'id_usuario': usuario.id_usuario,
		'nombre': usuario.nombre,
		'nombre_usuario': usuario.nombre_usuario,
		'email': usuario.email,
		'codigo_docente': usuario.codigo_docente,
		'roles_id': roles_id
	}
	return usuario_dict

def delete_usuario(usuario_id: int, db: Session):
	usuario = db.query(Usuario).filter(Usuario.id_usuario == usuario_id).first()
	if not usuario:
		raise HTTPException(status_code=404, detail="Usuario no encontrado")
	db.delete(usuario)
	db.commit()
