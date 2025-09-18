from fastapi import HTTPException
from typing import List
import io
import zipfile
from app.db.session import SessionLocal
from app.models.evaluaciones_model import Evaluacion
from app.models.alumno_model import Alumno
from app.models.competencias_model import Competencia
from app.models.clases_model import Clase
from app.models.curso_model import Curso
from app.models.inscripcion_model import Inscripcion
from app.models.usuarios_model import Usuario
from app.models.generar_reportes_model import SesionEvaluacion, DetalleSesionEvaluacion
from app.features.generar_reporte.generar_reporte_schemas import (
    EvaluacionClase,
    GenerarReporteRequest,
    ReporteGeneradoResponse
)

def generar_zip_excel_sesiones(ids_sesion: List[int]) -> bytes:
    """
    Genera un archivo ZIP con los reportes Excel de las sesiones indicadas
    """
    from app.features.generar_reporte.GenerarExel.Cuerpo_Competencia_Generica import crear_plantilla_excel_por_codigo as crear_excel_generica
    from app.features.generar_reporte.GenerarExel.Cuerpo_Competencia_Especifica import crear_plantilla_excel_por_codigo as crear_excel_especifica
    import os

    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
        for id_sesion in ids_sesion:
            reporte = obtener_detalle_reporte(id_sesion)
            fecha_str = reporte.fecha_reporte.strftime("%Y%m%d")
            filename = f"Evaluaciones_NRC_{reporte.nrc}_{fecha_str}_sesion{id_sesion}.xlsx"

            # Determinar el tipo y código de competencia
            if not reporte.evaluaciones:
                continue
            tipo_competencia = reporte.evaluaciones[0].tipo_competencia
            codigo_competencia = getattr(reporte.evaluaciones[0], 'codigo_competencia', None)

            temp_path = f"temp_{filename}"
            if tipo_competencia and tipo_competencia.upper() == "GENERICA":
                crear_excel_generica(temp_path, {}, codigo_competencia)
            else:
                crear_excel_especifica(temp_path, {}, codigo_competencia)

            with open(temp_path, "rb") as f:
                file_bytes = f.read()
            os.remove(temp_path)
            zipf.writestr(filename, file_bytes)
    zip_buffer.seek(0)
    return zip_buffer.getvalue()
from fastapi import HTTPException
from app.db.session import SessionLocal
from app.models.evaluaciones_model import Evaluacion
from app.models.alumno_model import Alumno
from app.models.competencias_model import Competencia
from app.models.clases_model import Clase
from app.models.curso_model import Curso
from app.models.inscripcion_model import Inscripcion
from app.models.usuarios_model import Usuario
from app.models.generar_reportes_model import SesionEvaluacion, DetalleSesionEvaluacion
from app.features.generar_reporte.generar_reporte_schemas import (
    EvaluacionClase,
    GenerarReporteRequest,
    ReporteGeneradoResponse
)
from typing import List

def listar_evaluaciones_por_clase(id_clase: int) -> List[EvaluacionClase]:
    """
    Lista todas las evaluaciones de los estudiantes inscritos en una clase específica
    """
    db = SessionLocal()
    try:
        # Obtener todas las evaluaciones de los alumnos inscritos en la clase
        evaluaciones = db.query(
            Evaluacion.id_evaluacion,
            Alumno.id_alumno,
            Alumno.nombres.label('nombre_estudiante'),
            Alumno.codigo.label('codigo_estudiante'),
            Evaluacion.comentario,
            Competencia.nombre.label('nombre_competencia'),
            Competencia.id_competencia,
            Competencia.tipo.label('tipo_competencia'),
            Evaluacion.nota_final_competencia.label('nota'),
            Evaluacion.nivel_logro,
            Usuario.nombre.label('nombre_docente')
        ).join(
            Alumno, Evaluacion.fk_alumno == Alumno.id_alumno
        ).join(
            Competencia, Evaluacion.fk_competencia == Competencia.id_competencia
        ).join(
            Inscripcion, Inscripcion.fk_alumno == Alumno.id_alumno
        ).outerjoin(
            Usuario, Evaluacion.fk_docente_evaluador == Usuario.id_usuario
        ).filter(
                Inscripcion.fk_clase == id_clase,
                Evaluacion.fk_clase == id_clase
        ).all()
        
        if not evaluaciones:
            raise HTTPException(status_code=404, detail="No se encontraron evaluaciones para esta clase")
        
        return [
            EvaluacionClase(
                id_evaluacion=eval.id_evaluacion,
                id_alumno=eval.id_alumno,
                nombre_estudiante=eval.nombre_estudiante,
                codigo_estudiante=eval.codigo_estudiante,
                comentario=eval.comentario,
                nombre_competencia=eval.nombre_competencia,
                id_competencia=eval.id_competencia,
                tipo_competencia=eval.tipo_competencia,
                nota=eval.nota,
                nivel_logro=eval.nivel_logro,
                nombre_docente=eval.nombre_docente
            ) for eval in evaluaciones
        ]
    
    finally:
        db.close()

def generar_reporte_evaluaciones(request: GenerarReporteRequest) -> ReporteGeneradoResponse:
    """
    Genera un reporte creando una sesión de evaluación y guardándolo en la base de datos
    """
    db = SessionLocal()
    try:
        # Verificar que la clase existe y obtener información
        clase_info = db.query(
            Clase.id_clase,
            Clase.nrc,
            Curso.nombre.label('nombre_curso')
        ).join(
            Curso, Clase.fk_curso == Curso.id_curso
        ).filter(
            Clase.id_clase == request.id_clase
        ).first()
        
        if not clase_info:
            raise HTTPException(status_code=404, detail="Clase no encontrada")
        
        # Obtener las evaluaciones seleccionadas
        evaluaciones_seleccionadas = db.query(
            Evaluacion.id_evaluacion,
            Alumno.id_alumno,
            Alumno.nombres.label('nombre_estudiante'),
            Alumno.codigo.label('codigo_estudiante'),
            Evaluacion.comentario,
            Competencia.nombre.label('nombre_competencia'),
            Competencia.id_competencia,
            Evaluacion.nota_final_competencia.label('nota'),
            Evaluacion.nivel_logro,
            Usuario.nombre.label('nombre_docente')
        ).join(
            Alumno, Evaluacion.fk_alumno == Alumno.id_alumno
        ).join(
            Competencia, Evaluacion.fk_competencia == Competencia.id_competencia
        ).outerjoin(
            Usuario, Evaluacion.fk_docente_evaluador == Usuario.id_usuario
        ).filter(
            Evaluacion.id_evaluacion.in_(request.evaluaciones_seleccionadas)
        ).all()
        
        if not evaluaciones_seleccionadas:
            raise HTTPException(status_code=404, detail="No se encontraron las evaluaciones seleccionadas")
        
        # Para cada evaluación, crear una sesión de evaluación
        evaluaciones_reporte = []
        for eval in evaluaciones_seleccionadas:
            # Crear sesión de evaluación (usando id_usuario = 1 como ejemplo, deberías usar current_user)
            nueva_sesion = SesionEvaluacion(
                fk_clase=request.id_clase,
                fk_docente_evaluador=1,  # Aquí deberías usar el ID del usuario actual
                fk_evaluacion=eval.id_evaluacion,
                fecha_evaluacion=request.fecha_reporte,
                hora_inicio=request.hora_inicio,
                hora_fin=request.hora_fin
            )
            
            db.add(nueva_sesion)
            db.commit()
            db.refresh(nueva_sesion)
            
            # Agregar a la respuesta
            evaluaciones_reporte.append(
                EvaluacionClase(
                    id_evaluacion=eval.id_evaluacion,
                    id_alumno=eval.id_alumno,
                    nombre_estudiante=eval.nombre_estudiante,
                    codigo_estudiante=eval.codigo_estudiante,
                    comentario=eval.comentario,
                    nombre_competencia=eval.nombre_competencia,
                    id_competencia=eval.id_competencia,
                    nota=eval.nota,
                    nivel_logro=eval.nivel_logro,
                    nombre_docente=eval.nombre_docente
                )
            )
        
        return ReporteGeneradoResponse(
            id_clase=clase_info.id_clase,
            nrc=clase_info.nrc,
            nombre_curso=clase_info.nombre_curso,
            total_evaluaciones=len(evaluaciones_reporte),
            fecha_reporte=request.fecha_reporte,
            evaluaciones=evaluaciones_reporte
        )
    
    except Exception as e:
        db.rollback()
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=500, detail=f"Error al generar el reporte: {str(e)}")
    
    finally:
        db.close()

def obtener_reportes_generados(id_clase: int = None) -> List[dict]:
    """
    Obtiene la lista de sesiones de evaluación generadas, opcionalmente filtradas por clase
    """
    db = SessionLocal()
    try:
        query = db.query(
            SesionEvaluacion.id_sesion,
            SesionEvaluacion.fecha_evaluacion,
            SesionEvaluacion.hora_inicio,
            SesionEvaluacion.hora_fin,
            Clase.nrc,
            Curso.nombre.label('nombre_curso')
        ).join(
            Clase, SesionEvaluacion.fk_clase == Clase.id_clase
        ).join(
            Curso, Clase.fk_curso == Curso.id_curso
        )
        
        if id_clase:
            query = query.filter(SesionEvaluacion.fk_clase == id_clase)
        
        sesiones = query.order_by(SesionEvaluacion.fecha_evaluacion.desc()).all()

        # Para cada sesión, obtener el detalle completo usando obtener_detalle_reporte
        reportes_completos = []
        for sesion in sesiones:
            detalle = obtener_detalle_reporte(sesion.id_sesion)
            # Agregar el id_sesion al objeto de respuesta
            if isinstance(detalle, ReporteGeneradoResponse):
                detalle_dict = detalle.dict()
                detalle_dict["id_sesion"] = sesion.id_sesion
                reportes_completos.append(detalle_dict)
            else:
                # Si por alguna razón no es el tipo esperado, agregar como está
                reportes_completos.append(detalle)
        return reportes_completos
    
    finally:
        db.close()

def obtener_detalle_reporte(id_sesion: int) -> dict:
    """
    Obtiene el detalle completo de una sesión de evaluación específica
    """
    db = SessionLocal()
    try:
        # Obtener información de la sesión
        sesion_info = db.query(
            SesionEvaluacion.id_sesion,
            SesionEvaluacion.fecha_evaluacion,
            SesionEvaluacion.hora_inicio,
            SesionEvaluacion.hora_fin,
            Clase.id_clase,
            Clase.nrc,
            Curso.nombre.label('nombre_curso')
        ).join(
            Clase, SesionEvaluacion.fk_clase == Clase.id_clase
        ).join(
            Curso, Clase.fk_curso == Curso.id_curso
        ).filter(
            SesionEvaluacion.id_sesion == id_sesion
        ).first()
        
        if not sesion_info:
            raise HTTPException(status_code=404, detail="Sesión de evaluación no encontrada")
        
        # Obtener la evaluación asociada a esta sesión
        evaluacion = db.query(
            Evaluacion.id_evaluacion,
            Alumno.id_alumno,
            Alumno.nombres.label('nombre_estudiante'),
            Alumno.codigo.label('codigo_estudiante'),
            Evaluacion.comentario,
            Competencia.nombre.label('nombre_competencia'),
            Competencia.codigo.label('codigo_competencia'),
            Competencia.id_competencia,
            Competencia.tipo.label('tipo_competencia'),
            Evaluacion.nota_final_competencia.label('nota'),
            Evaluacion.nivel_logro,
            Usuario.nombre.label('nombre_docente')
        ).join(
            Alumno, Evaluacion.fk_alumno == Alumno.id_alumno
        ).join(
            Competencia, Evaluacion.fk_competencia == Competencia.id_competencia
        ).join(
            SesionEvaluacion, SesionEvaluacion.fk_evaluacion == Evaluacion.id_evaluacion
        ).outerjoin(
            Usuario, Evaluacion.fk_docente_evaluador == Usuario.id_usuario
        ).filter(
            SesionEvaluacion.id_sesion == id_sesion
        ).first()
        
        evaluaciones = []
        if evaluacion:
            evaluaciones.append(
                EvaluacionClase(
                    id_evaluacion=evaluacion.id_evaluacion,
                    id_alumno=evaluacion.id_alumno,
                    nombre_estudiante=evaluacion.nombre_estudiante,
                    codigo_estudiante=evaluacion.codigo_estudiante,
                    comentario=evaluacion.comentario,
                    nombre_competencia=evaluacion.nombre_competencia,
                    codigo_competencia=getattr(evaluacion, 'codigo_competencia', None),
                    id_competencia=evaluacion.id_competencia,
                    tipo_competencia=evaluacion.tipo_competencia,
                    nota=evaluacion.nota,
                    nivel_logro=evaluacion.nivel_logro,
                    nombre_docente=evaluacion.nombre_docente
                )
            )
        
        return ReporteGeneradoResponse(
            id_clase=sesion_info.id_clase,
            nrc=sesion_info.nrc,
            nombre_curso=sesion_info.nombre_curso,
            total_evaluaciones=len(evaluaciones),
            fecha_reporte=sesion_info.fecha_evaluacion,
            evaluaciones=evaluaciones
        )
    
    finally:
        db.close()
