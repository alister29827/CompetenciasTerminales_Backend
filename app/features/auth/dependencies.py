from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from app.core.config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

def get_current_user_role(token: str = Depends(oauth2_scheme)) -> str:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudo validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        rol: str = payload.get("rol")
        if rol is None:
            raise credentials_exception
        return rol
    except JWTError:
        raise credentials_exception

def require_profesor(rol: str = Depends(get_current_user_role)):
    if rol != "Profesor":
        raise HTTPException(status_code=403, detail="Solo permitido para docentes")

def require_supervisor(rol: str = Depends(get_current_user_role)):
    if rol != "Supervisor":
        raise HTTPException(status_code=403, detail="Solo permitido para supervisores")

def require_profesor_or_supervisor(rol: str = Depends(get_current_user_role)):
    if rol not in ("Profesor", "Supervisor"):
        raise HTTPException(status_code=403, detail="Solo permitido para docentes o supervisores")
