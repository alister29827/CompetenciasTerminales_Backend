import sys
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, FileResponse

from app.features.cursos.cursos_router import cursos_router
from app.features.clases.clases_router import clases_router
from app.models.base import Base
from app.db.session import engine
from app.features.alumnos.alumnos_router import alumnos_router
from app.features.competencias.competencias_router import competencias_router
from app.features.usuarios.usuarios_router import usuarios_router, roles_router
from app.features.auth.auth_router import auth_router

import uvicorn 

app = FastAPI(
    title="Backend Competencias terminales",
    description="Sistema de gestión de competencias terminales para alumnos",
    version="1.0.0",   
)


app.add_middleware(CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
def read_root():
    return """
    <!DOCTYPE html>
    <html lang="es">
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Backend Competencias Terminales</title>
        <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700&display=swap" rel="stylesheet">
        <style>
            body {
                font-family: 'Montserrat', Arial, sans-serif;
                margin: 0;
                padding: 0;
                background: linear-gradient(135deg, #e3f0ff 0%, #fafcff 100%);
                min-height: 100vh;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
            }
            .container {
                background: #fff;
                border-radius: 18px;
                box-shadow: 0 4px 24px rgba(25, 118, 210, 0.10), 0 1.5px 6px rgba(25, 118, 210, 0.08);
                padding: 2.5em 3em 2em 3em;
                max-width: 480px;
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
            }
            .links {
                margin-bottom: 2em;
            }
            .links a {
                margin: 0 1em;
                font-weight: 600;
                color: #1976d2;
                text-decoration: none;
                border-bottom: 2px solid transparent;
                transition: border 0.2s, color 0.2s;
                font-size: 1.08em;
            }
            .links a:hover {
                color: #0d47a1;
                border-bottom: 2px solid #1976d2;
            }
            .devs {
                background: #f5faff;
                border-radius: 10px;
                padding: 1em 0.5em 0.5em 0.5em;
                margin-top: 1.5em;
                font-size: 1em;
                color: #1976d2;
                box-shadow: 0 1px 4px rgba(25, 118, 210, 0.07);
            }
            .devs strong {
                display: block;
                color: #0d47a1;
                font-weight: 700;
                margin-bottom: 0.2em;
            }
            @media (max-width: 600px) {
                .container {
                    padding: 1.2em 0.5em;
                    max-width: 98vw;
                }
                h1 {
                    font-size: 1.3em;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Bienvenido al Backend de Competencias Terminales</h1>
            <p>Este es el backend para gestionar competencias terminales de alumnos.</p>
            <div class="links">
                <a href="/docs" target="_blank">Swagger UI (Documentación interactiva)</a>
                <a href="/redoc" target="_blank">Redoc (Documentación alternativa)</a>
            </div>
            <div class="devs">
                <span>Desarrolladores:</span>
                <strong>Adrian Ruiz</strong>
                <strong>Whinter Lopes</strong>
                <strong>Alixter Vasquez</strong>
            </div>
        </div>
    </body>
    </html>
    """

@app.get("/favicon.ico", response_class=FileResponse, include_in_schema=False)
def favicon():
    return FileResponse("static/favicon.ico")   


# Rutas del API



app.include_router(auth_router, prefix="/api/auth", tags=["Auth"])
app.include_router(cursos_router, prefix="/api", tags=["Cursos"])
app.include_router(clases_router, prefix="/api", tags=["Clases"])
app.include_router(alumnos_router, prefix="/api/alumnos", tags=["Alumnos"])
app.include_router(competencias_router, prefix="/api/competencias", tags=["Competencias"])
app.include_router(usuarios_router, prefix="/api", tags=["Usuarios"])
app.include_router(roles_router, prefix="/api", tags=["Roles"])


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True, reload_excludes=["db/*"])
