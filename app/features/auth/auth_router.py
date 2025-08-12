from fastapi import APIRouter, Depends, HTTPException, status
from fastapi import Request
from sqlalchemy.orm import Session
from app.db.session import get_db
from .auth_service import authenticate_user, create_access_token
from .auth_schemas import Token, UserLogin
from datetime import timedelta
from app.core.config import settings

auth_router = APIRouter()


@auth_router.post("/login", response_model=Token)
def login_for_access_token(user_login: UserLogin, db: Session = Depends(get_db)):
	try:
		codigo_docente = int(user_login.nombre_usuario)
	except Exception:
		raise HTTPException(status_code=400, detail="El campo 'nombre_usuario' debe ser el código de docente (entero)")
	user, rol = authenticate_user(db, codigo_docente, user_login.contraseña)
	if not user:
		raise HTTPException(
			status_code=status.HTTP_401_UNAUTHORIZED,
			detail="Código de docente o contraseña incorrectos",
			headers={"WWW-Authenticate": "Bearer"},
		)
	if not rol:
		raise HTTPException(
			status_code=status.HTTP_403_FORBIDDEN,
			detail="El usuario no tiene permisos de Profesor ni Supervisor",
		)
	access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
	access_token = create_access_token(
		data={"sub": str(user.codigo_docente), "rol": rol}, expires_delta=access_token_expires
	)
	return {"access_token": access_token, "token_type": "bearer", "rol": rol}
