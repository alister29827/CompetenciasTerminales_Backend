from functools import wraps
from fastapi import Request, HTTPException, status, Depends, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from app.core.config import settings
from typing import Optional

# Esquema de seguridad para la documentación
security = HTTPBearer()

def get_current_user_role(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """
    Extrae y valida el rol del usuario desde el token JWT.
    Esta función aparecerá en la documentación de FastAPI.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudo validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(credentials.credentials, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        rol: str = payload.get("rol")
        codigo_docente: str = payload.get("sub")
        
        if rol is None or codigo_docente is None:
            raise credentials_exception
            
        return {"rol": rol, "codigo_docente": codigo_docente}
    
    except JWTError:
        raise credentials_exception

def require_supervisor_dep(current_user: dict = Depends(get_current_user_role)) -> dict:
    """
    Dependencia que requiere rol de Supervisor.
    Aparecerá como protegida en la documentación de FastAPI.
    """
    if current_user["rol"] != "Supervisor":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado. Esta ruta requiere rol de Supervisor."
        )
    return current_user

def require_profesor_dep(current_user: dict = Depends(get_current_user_role)) -> dict:
    """
    Dependencia que requiere rol de Profesor.
    Aparecerá como protegida en la documentación de FastAPI.
    """
    if current_user["rol"] != "Profesor":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado. Esta ruta requiere rol de Profesor."
        )
    return current_user

def require_any_auth_dep(current_user: dict = Depends(get_current_user_role)) -> dict:
    """
    Dependencia que requiere cualquier usuario autenticado (Profesor o Supervisor).
    Aparecerá como protegida en la documentación de FastAPI.
    """
    if current_user["rol"] not in ["Profesor", "Supervisor"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado. Se requiere autenticación válida."
        )
    return current_user

# Mantener los decoradores originales para compatibilidad hacia atrás
def require_role(*allowed_roles: str):
    """
    Decorador de FastAPI para requerir uno o más roles de usuario.

    Verifica el token JWT de la cabecera de autorización, extrae el rol
    y comprueba si está en la lista de roles permitidos.

    """
    def decorator(func):
        @wraps(func)
        async def wrapper(request: Request, *args, **kwargs):
            # 1. Definir la excepción estándar para fallos de autenticación
            credentials_exception = HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="No se pudo validar las credenciales",
                headers={"WWW-Authenticate": "Bearer"},
            )

            # 2. Extraer el token de la cabecera
            auth_header = request.headers.get("Authorization")
            if not auth_header or not auth_header.startswith("Bearer "):
                raise credentials_exception
            
            token = auth_header.split("Bearer ")[1]

            # 3. Decodificar el token y verificar el rol
            try:
                payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
                rol: str = payload.get("rol")
                if rol is None:
                    raise credentials_exception
                
                # 4. Comprobar si el rol está permitido
                if rol not in allowed_roles:
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail=f"Acceso denegado. Se requiere el rol: {', '.join(allowed_roles)}."
                    )
            
            except JWTError:
                raise credentials_exception
            
            # 5. Si todo es correcto, ejecutar la función original de la ruta
            return await func(request=request, *args, **kwargs)
        return wrapper
    return decorator


def require_profesor():
    """
    Decorador específico para rutas que requieren rol de Profesor.
    Los profesores tienen acceso limitado - NO pueden crear usuarios.
    
    Uso:
        @app.get("/mis_competencias")
        @require_profesor()
        async def ver_mis_competencias(request: Request):
            ...
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(request: Request, *args, **kwargs):
            credentials_exception = HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="No se pudo validar las credenciales",
                headers={"WWW-Authenticate": "Bearer"},
            )

            # Extraer el token
            auth_header = request.headers.get("Authorization")
            if not auth_header or not auth_header.startswith("Bearer "):
                raise credentials_exception
            
            token = auth_header.split("Bearer ")[1]

            # Verificar token y rol
            try:
                payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
                rol: str = payload.get("rol")
                
                if rol != "Profesor":
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail="Acceso denegado. Esta ruta requiere rol de Profesor."
                    )
                
                # Agregar información del usuario al request para uso posterior
                request.state.user_codigo = payload.get("sub")
                request.state.user_rol = rol
                
            except JWTError:
                raise credentials_exception
            
            return await func(request=request, *args, **kwargs)
        return wrapper
    return decorator


def require_supervisor():
    """
    Decorador específico para rutas que requieren rol de Supervisor.
    Los supervisores tienen acceso completo - pueden crear usuarios y acceder a todo.
    
    Uso:
        @app.post("/crear_usuario")
        @require_supervisor()
        async def crear_usuario(request: Request):
            ...
            
        @app.get("/todos_los_docentes")
        @require_supervisor()
        async def listar_todos_docentes(request: Request):
            ...
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(request: Request, *args, **kwargs):
            credentials_exception = HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="No se pudo validar las credenciales",
                headers={"WWW-Authenticate": "Bearer"},
            )

            # Extraer el token
            auth_header = request.headers.get("Authorization")
            if not auth_header or not auth_header.startswith("Bearer "):
                raise credentials_exception
            
            token = auth_header.split("Bearer ")[1]

            # Verificar token y rol
            try:
                payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
                rol: str = payload.get("rol")
                
                if rol != "Supervisor":
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail="Acceso denegado. Esta ruta requiere rol de Supervisor."
                    )
                
                # Agregar información del usuario al request para uso posterior
                request.state.user_codigo = payload.get("sub")
                request.state.user_rol = rol
                
            except JWTError:
                raise credentials_exception
            
            return await func(request=request, *args, **kwargs)
        return wrapper
    return decorator


def require_any_auth():
    """
    Decorador para rutas que requieren cualquier usuario autenticado (Profesor o Supervisor).
    
    Uso:
        @app.get("/perfil")
        @require_any_auth()
        async def ver_perfil(request: Request):
            # Acceder al rol con: request.state.user_rol
            # Acceder al código con: request.state.user_codigo
            ...
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(request: Request, *args, **kwargs):
            credentials_exception = HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="No se pudo validar las credenciales",
                headers={"WWW-Authenticate": "Bearer"},
            )

            # Extraer el token
            auth_header = request.headers.get("Authorization")
            if not auth_header or not auth_header.startswith("Bearer "):
                raise credentials_exception
            
            token = auth_header.split("Bearer ")[1]

            # Verificar token
            try:
                payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
                rol: str = payload.get("rol")
                
                if rol not in ["Profesor", "Supervisor"]:
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail="Acceso denegado. Se requiere autenticación válida."
                    )
                
                # Agregar información del usuario al request
                request.state.user_codigo = payload.get("sub")
                request.state.user_rol = rol
                
            except JWTError:
                raise credentials_exception
            
            return await func(request=request, *args, **kwargs)
        return wrapper
    return decorator