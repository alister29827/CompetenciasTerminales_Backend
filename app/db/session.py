from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from app.core.config import settings

# La URL de la base de datos ahora viene directamente del objeto de configuración.
DATABASE_URL = settings.DATABASE_URL

# Valida que la URL de la base de datos se haya cargado.
if not DATABASE_URL:
    raise ValueError("La URL de la base de datos no está configurada. Verifique su archivo .env y config.py")

# Crea el engine de SQLAlchemy usando la URL centralizada.
engine = create_engine(DATABASE_URL, echo=False)

# Define la fábrica de sesiones.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Define la clase base declarativa de SQLAlchemy.
# Esta es la clase que se importa en tus archivos de modelo.
Base = declarative_base()

# Define la dependencia para inyectar la sesión en las rutas.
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
        
        # Se usan las variables desde el objeto 'settings'
        print(f"¡Conexión exitosa a la base de datos '{settings.DB_NAME}' en '{settings.DB_HOST}'!")
        
        # Cierra la conexión de prueba
        connection.close()
        print("Conexión cerrada.")
    except Exception as e:
        print("Error: No se pudo conectar a la base de datos.")
        print(f"Detalles del error: {e}")