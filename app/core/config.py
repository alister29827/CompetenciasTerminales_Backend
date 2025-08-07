import os
from pydantic_settings import BaseSettings
from pydantic import computed_field
from pathlib import Path

# Construye la ruta al archivo .env de forma segura
# Desde este archivo (config.py) -> encuentra '.env' en la misma carpeta 'core'
env_path = Path(__file__).parent / '.env'

class Settings(BaseSettings):
    """
    Clase para gestionar la configuración de la aplicación.
    Carga variables de entorno utilizando Pydantic.
    """
    # --- Configuración de la Base de Datos ---
    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASS: str
    DB_NAME: str
    
    # --- Configuración de JWT (Tokens de Autenticación) ---
    SECRET_KEY: str
    ALGORITHM: str 
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 # El token expira en 60 minutos
    
    # --- Campo Calculado para la URL de la Base de Datos ---
    # Pydantic construirá automáticamente esta URL a partir de las otras variables.
    @computed_field
    @property
    def DATABASE_URL(self) -> str:
        """
        Genera la URL de conexión a la base de datos PostgreSQL.
        """
        return f"postgresql://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    class Config:
        # Especifica la ruta del archivo .env que Pydantic debe leer
        env_file = env_path
        env_file_encoding = 'utf-8'

# Crea una única instancia de la configuración que será importada por otros módulos.
settings = Settings()

# --- Bloque de Prueba (opcional) ---
# Para verificar que la configuración se carga correctamente al ejecutar 'python config.py'
if __name__ == "__main__":
    print("✅ Configuración cargada correctamente:")
    print(f"   - Host de la BD: {settings.DB_HOST}")
    print(f"   - URL de la BD: {settings.DATABASE_URL}")
    print(f"   - Clave Secreta JWT: {'*' * len(settings.SECRET_KEY)}") # No imprimir la clave en logs reales
