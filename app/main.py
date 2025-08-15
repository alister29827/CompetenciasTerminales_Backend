# Importaciones de la librería estándar de Python
import os
import sys
# Importaciones de librerías de terceros (third-party)
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, FileResponse
from app.db.session import engine
from app.models.base import Base
from app.features.cursos.cursos_router import cursos_router
from app.features.clases.clases_router import clases_router
from app.features.alumnos.alumnos_router import alumnos_router
from app.features.competencias.competencias_router import competencias_router
from app.features.inscripciones.inscripciones_router import inscripciones_router
from app.features.evaluaciones.evaluaciones_router import evaluaciones_router
from app.features.rubricas.rubricas_router import rubricas_router
from app.features.resultados_evaluacion.resultados_evaluacion_router import resultados_evaluacion_router
from app.features.usuarios.usuarios_router import usuarios_router, roles_router
from app.features.auth.auth_router import auth_router

def create_db_and_tables():
    """
    Crea todas las tablas en la base de datos definidas en los modelos de SQLAlchemy.
    Esta función se ejecuta una vez al iniciar la aplicación.
    """
    print("Intentando crear las tablas de la base de datos...")
    try:
        Base.metadata.create_all(bind=engine)
        print("Tablas de la base de datos creadas exitosamente (si no existían).")
    except Exception as e:
        print(f"Error al crear las tablas de la base de datos: {e}")

def seed_curso_competencia_data():
    """
    Puebla la tabla de relación 'CursoCompetencia' con datos iniciales.
    
    NOTA IMPORTANTE: Esta función está diseñada para ejecutarse una sola vez.
    Ejecutarla en cada reinicio del servidor es ineficiente. Se recomienda
    descomentar la llamada a esta función en el evento 'startup' solo la primera
    vez que se ejecuta la aplicación o cuando sea necesario repoblar los datos.
    """
    db = SessionLocal()
    try:
        print("Verificando y poblando datos de 'CursoCompetencia'...")
        cursos = db.query(curso_model.Curso).all()
        competencias = db.query(competencias_model.Competencia).all()
        
        if not cursos or not competencias:
            print("Advertencia: No se encontraron cursos o competencias para poblar. Saltando el proceso.")
            return

        for curso in cursos:
            for competencia in competencias:
                existe = db.query(curso_competencia_model.CursoCompetencia).filter_by(
                    fk_curso=curso.id_curso, 
                    fk_competencia=competencia.id_competencia
                ).first()
                if not existe:
                    relacion = curso_competencia_model.CursoCompetencia(
                        fk_curso=curso.id_curso, 
                        fk_competencia=competencia.id_competencia
                    )
                    db.add(relacion)
        
        db.commit()
        print("Población de datos de 'CursoCompetencia' completada.")
    except Exception as e:
        print(f"Ocurrió un error durante la población de datos: {e}")
        db.rollback()
    finally:
        db.close()


# --- 3. Inicialización de la Aplicación FastAPI ---
app = FastAPI(
    title="Backend Competencias terminales",
    description="Sistema de gestión de competencias terminales para alumnos",
    version="1.0.0",
)


# --- 4. Eventos de la Aplicación (Startup) ---
@app.on_event("startup")
def on_startup():
    """
    Define las acciones que se realizarán al iniciar la aplicación.
    """
    print("El servidor está iniciando...")
    create_db_and_tables()
    
    # Descomenta la siguiente línea SOLO si necesitas poblar la tabla de relación.
    # Es mejor ejecutar esto una sola vez y luego volver a comentarlo.
    # seed_curso_competencia_data()
    
    print("Inicio completado.")


# --- 5. Middleware ---
# Se configura CORS para permitir peticiones desde cualquier origen.
# En un entorno de producción, es recomendable restringir los orígenes.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todos los orígenes
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todas las cabeceras
)


# --- 6. Inclusión de Routers de la API ---
# Cada router agrupa los endpoints de una característica específica.
app.include_router(cursos_router, prefix="/api", tags=["Cursos"])
app.include_router(clases_router, prefix="/api", tags=["Clases"])
app.include_router(alumnos_router, prefix="/api/alumnos", tags=["Alumnos"])
app.include_router(competencias_router, prefix="/api/competencias", tags=["Competencias"])
app.include_router(inscripciones_router, prefix="/api/inscripciones", tags=["Inscripciones"])
app.include_router(evaluaciones_router, prefix="/api/evaluaciones", tags=["Evaluaciones"])
app.include_router(rubricas_router, prefix="/api/rubricas", tags=["Rúbricas"])
app.include_router(resultados_evaluacion_router, prefix="/api/resultados_evaluacion", tags=["Resultados Evaluación"])


# --- 7. Endpoints de la Raíz y Estáticos ---
@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def read_root():
    """
    Endpoint principal que muestra una página de bienvenida en HTML.
    """
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Backend Competencias Terminales</title>
        <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700&display=swap" rel="stylesheet">
        <style>
            body {
                font-family: 'Montserrat', Arial, sans-serif;
                margin: 0;
                padding: 20px;
                background: linear-gradient(135deg, #e3f0ff 0%, #fafcff 100%);
                min-height: 100vh;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                box-sizing: border-box;
            }
            .container {
                background: #fff;
                border-radius: 18px;
                box-shadow: 0 4px 24px rgba(25, 118, 210, 0.10), 0 1.5px 6px rgba(25, 118, 210, 0.08);
                padding: 2.5em 3em;
                max-width: 520px;
                width: 100%;
                text-align: center;
            }
            h1 {
                color: #1976d2;
                margin-bottom: 0.5em;
                font-size: 2.2em;
                font-weight: 700;
            }
            p {
                color: #333;
                margin-bottom: 2em;
                font-size: 1.1em;
                line-height: 1.6;
            }
            .links {
                margin-bottom: 2em;
                display: flex;
                flex-direction: column;
                gap: 1em;
            }
            .links a {
                font-weight: 600;
                color: #1976d2;
                text-decoration: none;
                border-bottom: 2px solid transparent;
                transition: all 0.3s ease;
                font-size: 1.1em;
                padding: 0.5em 0;
            }
            .links a:hover {
                color: #0d47a1;
                border-bottom: 2px solid #1976d2;
            }
            .devs {
                background: #f5faff;
                border-radius: 10px;
                padding: 1.5em;
                margin-top: 1.5em;
                font-size: 1em;
                color: #1976d2;
                box-shadow: 0 1px 4px rgba(25, 118, 210, 0.07);
            }
            .devs strong {
                display: block;
                color: #0d47a1;
                font-weight: 700;
                margin-top: 0.5em;
            }
            @media (max-width: 600px) {
                .container {
                    padding: 2em 1.5em;
                }
                h1 {
                    font-size: 1.8em;
                }
                p {
                    font-size: 1em;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Bienvenido al Backend de Competencias Terminales</h1>
            <p>Este es el sistema para la gestión de competencias. Utiliza los siguientes enlaces para acceder a la documentación de la API.</p>
            <div class="links">
                <a href="/docs" target="_blank">Swagger UI (Documentación interactiva)</a>
                <a href="/redoc" target="_blank">Redoc (Documentación alternativa)</a>
            </div>
            <div class="devs">
                <span>Desarrollado por:</span>
                <strong>Adrian Ruiz, Whinter Lopes & Alixter Vasquez</strong>
            </div>
        </div>
    </body>
    </html>
    """

@app.get("/favicon.ico", response_class=FileResponse, include_in_schema=False)
def favicon():
  
    """
    Sirve el archivo favicon.ico. Asegúrate de que la ruta sea correcta.
    """
    favicon_path = "static/favicon.ico"
    if os.path.exists(favicon_path):
        return FileResponse(favicon_path)
    return Response(status_code=404)
    return FileResponse("static/favicon.ico")   


# Rutas del API



app.include_router(auth_router, prefix="/api/auth", tags=["Auth"])
app.include_router(cursos_router, prefix="/api", tags=["Cursos"])
app.include_router(clases_router, prefix="/api", tags=["Clases"])
app.include_router(alumnos_router, prefix="/api/alumnos", tags=["Alumnos"])
app.include_router(competencias_router, prefix="/api/competencias", tags=["Competencias"])
app.include_router(usuarios_router, prefix="/api", tags=["Usuarios"])
app.include_router(roles_router, prefix="/api", tags=["Roles"])


# --- 8. Bloque de Ejecución Principal ---
# Este bloque permite ejecutar la aplicación directamente con `python main.py`.
if __name__ == "__main__":
    print("Iniciando servidor de desarrollo con Uvicorn...")
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        reload_excludes=["db/*"]  # Evita que el servidor se reinicie si cambian archivos de la BD
    )
