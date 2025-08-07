from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# 1. Importa la instancia de configuración desde el módulo de config
#    Se usa una ruta absoluta desde la raíz del paquete 'app'
from app.core.config import settings

# 2. La URL de la base de datos ahora viene directamente del objeto de configuración.
DATABASE_URL = settings.DATABASE_URL

# Valida que la URL de la base de datos se haya cargado.
if not DATABASE_URL:
    raise ValueError("La URL de la base de datos no está configurada. Verifique su archivo .env y config.py")

# 3. Crea el engine de SQLAlchemy usando la URL centralizada.
engine = create_engine(DATABASE_URL, echo=False)

# 4. Define la fábrica de sesiones y la clase base para los modelos.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 5. Define la dependencia para inyectar la sesión en las rutas.
def get_db():
    """
    Generador de sesión de base de datos.
    Se encarga de abrir y cerrar la conexión de forma segura.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Bloque de Prueba ---
# Este bloque se ejecuta solo cuando corres este archivo directamente (python session.py)
# Sirve para verificar que la conexión a la base de datos es exitosa.
if __name__ == "__main__":
    print("Intentando conectar a la base de datos...")
    try:
        # Intenta obtener una conexión del engine
        connection = engine.connect()
        
        # CORRECCIÓN: Se usan las variables desde el objeto 'settings'
        print(f"¡Conexión exitosa a la base de datos '{settings.DB_NAME}' en '{settings.DB_HOST}'!")
        
        # Cierra la conexión de prueba
        connection.close()
        print("Conexión cerrada.")
    except Exception as e:
        print("Error: No se pudo conectar a la base de datos.")
        print(f"Detalles del error: {e}")