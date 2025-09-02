from sqlalchemy import text
from fastapi import HTTPException
from app.db.session import SessionLocal
from app.features.generar_reporte.generar_reporte_schemas import (
    SesionEvaluacionCreate,
    SesionEvaluacionResponse,
    DatosEvaluacionResponse,
    ReporteCompleto
)

def obtener_datos_evaluacion(id_evaluacion: int):
    """
    Obtiene los datos básicos de una evaluación específica
    """
    db = SessionLocal()
    try:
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
        WHERE 
            e.id_evaluacion = :id_evaluacion
        """)
        
        result = db.execute(query, {"id_evaluacion": id_evaluacion}).fetchone()
        
        if not result:
            raise HTTPException(status_code=404, detail="Evaluación no encontrada")
        
        return DatosEvaluacionResponse(**dict(result._mapping))
    
    finally:
        db.close()

def crear_sesion_evaluacion(sesion_data: SesionEvaluacionCreate):
    """
    Crea una nueva sesión de evaluación
    """
    db = SessionLocal()
    try:
        # Verificar que la evaluación existe
        verificar_query = text("SELECT id_evaluacion FROM evaluaciones WHERE id_evaluacion = :id_evaluacion")
        evaluacion_existe = db.execute(verificar_query, {"id_evaluacion": sesion_data.fk_evaluacion}).fetchone()
        
        if not evaluacion_existe:
            raise HTTPException(status_code=404, detail="La evaluación especificada no existe")
        
        # Insertar la nueva sesión
        insert_query = text("""
        INSERT INTO sesiones_evaluacion 
        (fk_clase, fk_docente_evaluador, fk_evaluacion, fecha_evaluacion, hora_inicio, hora_fin)
        VALUES (:fk_clase, :fk_docente_evaluador, :fk_evaluacion, :fecha_evaluacion, :hora_inicio, :hora_fin)
        RETURNING id_sesion
        """)
        
        result = db.execute(insert_query, {
            "fk_clase": sesion_data.fk_clase,
            "fk_docente_evaluador": sesion_data.fk_docente_evaluador,
            "fk_evaluacion": sesion_data.fk_evaluacion,
            "fecha_evaluacion": sesion_data.fecha_evaluacion,
            "hora_inicio": sesion_data.hora_inicio,
            "hora_fin": sesion_data.hora_fin
        })
        
        db.commit()
        id_sesion = result.fetchone()[0]
        
        # Retornar la sesión creada
        return SesionEvaluacionResponse(
            id_sesion=id_sesion,
            fk_clase=sesion_data.fk_clase,
            fk_docente_evaluador=sesion_data.fk_docente_evaluador,
            fk_evaluacion=sesion_data.fk_evaluacion,
            fecha_evaluacion=sesion_data.fecha_evaluacion,
            hora_inicio=sesion_data.hora_inicio,
            hora_fin=sesion_data.hora_fin
        )
    
    except Exception as e:
        db.rollback()
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=500, detail=f"Error al crear la sesión: {str(e)}")
    
    finally:
        db.close()

def generar_reporte_completo(id_sesion: int):
    """
    Genera un reporte completo combinando datos de evaluación y sesión
    """
    db = SessionLocal()
    try:
        query = text("""
        SELECT 
            -- Datos de la evaluación
            e.id_evaluacion,
            CONCAT(a.nombres, ' ', a.apellidos) AS nombre_estudiante,
            e.nota,
            c.nombre AS nombre_asignatura,
            cl.nrc,
            comp.nombre AS nombre_competencia,
            e.fecha_evaluacion AS fecha_evaluacion_original,
            
            -- Datos de la sesión
            s.id_sesion,
            s.fecha_evaluacion AS fecha_sesion,
            s.hora_inicio,
            s.hora_fin,
            CONCAT(u.nombre, ' - ', u.nombre_usuario) AS nombre_docente_evaluador
        FROM 
            sesiones_evaluacion s
        JOIN 
            evaluaciones e ON s.fk_evaluacion = e.id_evaluacion
        JOIN 
            alumnos a ON e.fk_alumno = a.id_alumno
        JOIN 
            competencias comp ON e.fk_competencia = comp.id_competencia
        JOIN 
            clases cl ON e.fk_clase = cl.id_clase
        JOIN 
            cursos c ON cl.fk_curso = c.id_curso
        JOIN 
            usuarios u ON s.fk_docente_evaluador = u.id_usuario
        WHERE 
            s.id_sesion = :id_sesion
        """)
        
        result = db.execute(query, {"id_sesion": id_sesion}).fetchone()
        
        if not result:
            raise HTTPException(status_code=404, detail="Sesión de evaluación no encontrada")
        
        return ReporteCompleto(**dict(result._mapping))
    
    finally:
        db.close()

def listar_sesiones_evaluacion():
    """
    Lista todas las sesiones de evaluación creadas
    """
    db = SessionLocal()
    try:
        query = text("""
        SELECT 
            s.id_sesion,
            s.fecha_evaluacion AS fecha_sesion,
            s.hora_inicio,
            s.hora_fin,
            CONCAT(a.nombres, ' ', a.apellidos) AS nombre_estudiante,
            c.nombre AS nombre_asignatura,
            comp.nombre AS nombre_competencia,
            CONCAT(u.nombre, ' - ', u.nombre_usuario) AS nombre_docente_evaluador
        FROM 
            sesiones_evaluacion s
        JOIN 
            evaluaciones e ON s.fk_evaluacion = e.id_evaluacion
        JOIN 
            alumnos a ON e.fk_alumno = a.id_alumno
        JOIN 
            competencias comp ON e.fk_competencia = comp.id_competencia
        JOIN 
            clases cl ON e.fk_clase = cl.id_clase
        JOIN 
            cursos c ON cl.fk_curso = c.id_curso
        JOIN 
            usuarios u ON s.fk_docente_evaluador = u.id_usuario
        ORDER BY 
            s.fecha_evaluacion DESC, s.hora_inicio DESC
        """)
        
        result = db.execute(query).fetchall()
        return [dict(row._mapping) for row in result]
    
    finally:
        db.close()
