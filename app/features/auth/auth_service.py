
from datetime import datetime, timedelta
from jose import jwt, JWTError
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from sqlalchemy.orm import Session
from app.models.usuarios_model import Usuario
from app.db.session import get_db
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
	return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
	return pwd_context.hash(password)

def authenticate_user(db: Session, codigo_docente: str, contraseña: str):
	# Ya es string, no necesita conversión
	user = db.query(Usuario).filter(Usuario.codigo_docente == codigo_docente).first()
	if not user:
		return None, None
	if not verify_password(contraseña, user.contraseña_hash):
		return None, None
	# Obtener roles del usuario
	from app.models.usuario_roles_model import UsuarioRol
	from app.models.roles_model import Rol
	roles = db.query(UsuarioRol).filter(UsuarioRol.fk_usuario == user.id_usuario).all()
	roles_id = [r.fk_rol for r in roles]
	roles_nombres = db.query(Rol).filter(Rol.id_rol.in_(roles_id)).all()
	roles_nombres = [r.nombre_rol for r in roles_nombres]
	# Validar si es Profesor o Supervisor
	if "Profesor" in roles_nombres:
		rol = "Profesor"
	elif "Supervisor" in roles_nombres:
		rol = "Supervisor"
	else:
		rol = None
	
	# Obtener competencias del docente
	from app.models.clases_model import Clase
	from app.models.curso_model import Curso
	from app.models.curso_competencia_model import CursoCompetencia
	from app.models.competencias_model import Competencia
	
	competencias_query = (
		db.query(Competencia)
		.join(CursoCompetencia, Competencia.id_competencia == CursoCompetencia.fk_competencia)
		.join(Curso, CursoCompetencia.fk_curso == Curso.id_curso)
		.join(Clase, Curso.id_curso == Clase.fk_curso)
		.filter(Clase.fk_docente == user.id_usuario)
		.distinct()
	)
	
	competencias = competencias_query.all()
	competencias_info = [
		{
			"id_competencia": comp.id_competencia,
			"codigo": comp.codigo,
			"nombre": comp.nombre,
			"tipo": comp.tipo
		}
		for comp in competencias
	]
	
	# Crear un diccionario con la información del docente (sin contraseña)
	docente_info = {
		"id_usuario": user.id_usuario,
		"nombre": user.nombre,
		"nombre_usuario": user.nombre_usuario,
		"email": user.email,
		"codigo_docente": user.codigo_docente,
		"competencias": competencias_info
	}
	
	return user, rol, docente_info

def create_access_token(data: dict, expires_delta: timedelta | None = None):
	to_encode = data.copy()
	if expires_delta:
		expire = datetime.utcnow() + expires_delta
	else:
		expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
	to_encode.update({"exp": expire})
	encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
	return encoded_jwt
