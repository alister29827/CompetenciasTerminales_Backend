from functools import wraps
from fastapi import Request, HTTPException, status
from jose import jwt, JWTError
from app.core.config import settings # Asumo que aquí tienes SECRET_KEY y ALGORITHM

def require_role(*allowed_roles: str):
    """
    Decorador de FastAPI para requerir uno o más roles de usuario.

    Verifica el token JWT de la cabecera de autorización, extrae el rol
    y comprueba si está en la lista de roles permitidos.

    Uso:
        @app.get("/ruta")
        @require_role("Profesor")
        async def ruta_para_profesores():
            ...

        @app.get("/otra_ruta")
        @require_role("Profesor", "Supervisor")
        async def ruta_para_profesores_y_supervisores():
            ...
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