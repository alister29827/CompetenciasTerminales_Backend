from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from app.db.session import SessionLocal
from app.features.auth.decorators import require_any_auth_dep
from app.features.generar_reporte.generar_reporte_schemas import (
    SesionEvaluacionCreate, 
    SesionEvaluacionResponse,
    DatosEvaluacionResponse,
    ReporteCompleto
)
from app.features.generar_reporte.generar_reporte_service import (
    obtener_datos_evaluacion,
    crear_sesion_evaluacion,
    generar_reporte_completo,
    listar_sesiones_evaluacion
)

generar_reporte_router = APIRouter(prefix="/generar-reporte", tags=["Generar Reporte"])

@generar_reporte_router.get("/datos-evaluacion/{id_evaluacion}", response_model=DatosEvaluacionResponse)
def obtener_datos_evaluacion_endpoint(
    id_evaluacion: int, 
    current_user: dict = Depends(require_any_auth_dep)
):
    """
    Obtiene los datos básicos de una evaluación: estudiante, nota, asignatura
    """
    return obtener_datos_evaluacion(id_evaluacion)

@generar_reporte_router.post("/sesion-evaluacion", response_model=SesionEvaluacionResponse)
def crear_sesion_evaluacion_endpoint(
    sesion: SesionEvaluacionCreate,
    current_user: dict = Depends(require_any_auth_dep)
):
    """
    Crea una sesión de evaluación con fecha, hora de inicio y hora de término
    """
    return crear_sesion_evaluacion(sesion)

@generar_reporte_router.get("/reporte-completo/{id_sesion}", response_model=ReporteCompleto)
def generar_reporte_completo_endpoint(
    id_sesion: int,
    current_user: dict = Depends(require_any_auth_dep)
):
    """
    Genera un reporte completo con todos los datos: evaluación + sesión
    """
    return generar_reporte_completo(id_sesion)

@generar_reporte_router.get("/evaluaciones-disponibles")
def listar_evaluaciones_disponibles(current_user: dict = Depends(require_any_auth_dep)):
    """
    Lista todas las evaluaciones disponibles para generar reportes
    """
    db = SessionLocal()
    query = text("""
    SELECT 
        e.id_evaluacion,
        CONCAT(a.nombres, ' ', a.apellidos) AS nombre_estudiante,
        e.nota,
        c.nombre AS nombre_asignatura,
        cl.nrc,
        comp.nombre AS nombre_competencia,
        e.fecha_evaluacion
    FROM 
        evaluaciones e
    JOIN 
        alumnos a ON e.fk_alumno = a.id_alumno
    JOIN 
        competencias comp ON e.fk_competencia = comp.id_competencia
    JOIN 
        clases cl ON e.fk_clase = cl.id_clase
    JOIN 
        cursos c ON cl.fk_curso = c.id_curso
    ORDER BY 
        e.fecha_evaluacion DESC, nombre_estudiante
    """)
    result = db.execute(query).fetchall()
    db.close()
    return [dict(row._mapping) for row in result]

@generar_reporte_router.get("/sesiones-evaluacion")
def listar_sesiones_evaluacion_endpoint(current_user: dict = Depends(require_any_auth_dep)):
    """
    Lista todas las sesiones de evaluación creadas
    """
    return listar_sesiones_evaluacion()
