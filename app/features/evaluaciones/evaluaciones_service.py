

from fastapi import HTTPException
from datetime import date
from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session

# MODELOS
from app.models.clases_model import Clase
from app.models.inscripcion_model import Inscripcion
from app.models.curso_competencia_model import CursoCompetencia
from app.models.competencias_model import Competencia
from app.models.evaluaciones_model import Evaluacion
from app.models.alumno_model import Alumno
from app.models.criterios_desempeno_model import CriterioDesempeno
from app.models.resultados_evaluacion_model import ResultadoEvaluacion
from app.models.usuarios_model import Usuario

# SCHEMAS
from app.features.evaluaciones.evaluaciones_schemas import (
    DocenteEvaluadorInfo,
    AlumnoEvaluadoDocenteResponse,
    EvaluadosDocenteClaseResponse
)

from app.db.session import SessionLocal

def listar_evaluados_docente_clase_service(db: Session, id_clase: int):
    """Devuelve el docente evaluador de la clase, los alumnos evaluados, su nota y nivel de logro."""
    clase = db.query(Clase).filter_by(id_clase=id_clase).first()
    if not clase:
        raise HTTPException(status_code=404, detail="Clase no encontrada")

    docente = db.query(Usuario).filter_by(id_usuario=clase.fk_docente).first()
    if not docente:
        raise HTTPException(status_code=404, detail="Docente no encontrado")

    docente_info = DocenteEvaluadorInfo(
        id_docente=docente.id_usuario,
        nombre_docente=docente.nombre,
        codigo_docente=docente.codigo_docente
    )

    evaluaciones = db.query(Evaluacion).filter_by(fk_clase=id_clase, fk_docente_evaluador=docente.id_usuario).all()

    alumnos_evaluados = []
    for ev in evaluaciones:
        alumno = db.query(Alumno).filter_by(id_alumno=ev.fk_alumno).first()
        alumnos_evaluados.append(AlumnoEvaluadoDocenteResponse(
            id_alumno=alumno.id_alumno if alumno else None,
            nombre_alumno=alumno.nombres if alumno else None,
            codigo_alumno=alumno.codigo if alumno else None,
            nota=ev.nota_final_competencia,
            nivel_logro=ev.nivel_logro
        ))

    return EvaluadosDocenteClaseResponse(
        docente=docente_info,
        alumnos_evaluados=alumnos_evaluados
    ).dict()

def crear_evaluaciones_para_alumno(clase_id, alumno_id):
    db = SessionLocal()
    # Validar existencia de la clase
    clase = db.query(Clase).filter_by(id_clase=clase_id).first()
    if not clase:
        db.close()
        raise HTTPException(status_code=404, detail="Clase no encontrada")

    # Validar existencia del alumno y su inscripción en la clase
    inscripcion = db.query(Inscripcion).filter_by(fk_clase=clase_id, fk_alumno=alumno_id).first()
    if not inscripcion:
        db.close()
        raise HTTPException(status_code=404, detail="El alumno no está inscrito en esta clase")

    # Obtener el curso de la clase
    curso_id = clase.fk_curso

    # Buscar las competencias asociadas al curso
    competencias_ids = db.query(CursoCompetencia.fk_competencia).filter_by(fk_curso=curso_id).all()
    competencias_ids = [c[0] for c in competencias_ids]
    competencias = db.query(Competencia).filter(Competencia.id_competencia.in_(competencias_ids), Competencia.tipo.in_(["genérica", "específica"])).all()

    if not competencias:
        db.close()
        raise HTTPException(status_code=400, detail="No se encontraron competencias para este curso")

    # Crear evaluaciones para cada competencia
    evaluaciones_creadas = []
    for competencia in competencias:
        evaluacion = Evaluacion(
            fk_clase=clase_id,
            fk_alumno=alumno_id,
            fk_competencia=competencia.id_competencia,
            fecha_evaluacion=date.today()
        )
        db.add(evaluacion)
        db.commit()
        db.refresh(evaluacion)
        evaluaciones_creadas.append({
            "id_evaluacion": evaluacion.id_evaluacion,
            "competencia": competencia.nombre,
            "tipo": competencia.tipo
        })

    db.close()
    return {"mensaje": "Evaluaciones creadas con éxito", "evaluaciones": evaluaciones_creadas}


def get_todas_evaluaciones(db: Session) -> List[Dict[str, Any]]:
    """Obtiene todas las evaluaciones con información completa de competencias incluyendo código y tipo."""
    # Join entre evaluaciones y competencias para obtener toda la información
    evaluaciones = (
        db.query(Evaluacion, Competencia)
        .join(Competencia, Evaluacion.fk_competencia == Competencia.id_competencia)
        .all()
    )
    
    resultado = []
    for evaluacion, competencia in evaluaciones:
        resultado.append({
            "id_evaluacion": evaluacion.id_evaluacion,
            "fk_clase": evaluacion.fk_clase,
            "fk_alumno": evaluacion.fk_alumno,
            "fk_docente_evaluador": evaluacion.fk_docente_evaluador,
            "fecha_evaluacion": evaluacion.fecha_evaluacion,
            "nota_final_competencia": evaluacion.nota_final_competencia,
            "nivel_logro": evaluacion.nivel_logro,
            "comentario": evaluacion.comentario,
            "competencia": {
                "id_competencia": competencia.id_competencia,
                "codigo": competencia.codigo,
                "nombre": competencia.nombre,
                "tipo": competencia.tipo,
                "descripcion": competencia.descripcion
            }
        })
    
    return resultado


def calificar_competencia_service(db: Session, data) -> Dict[str, Any]:
    """Registra la evaluación de un alumno en una competencia, con notas por criterio."""
    inscripcion = db.query(Inscripcion).filter_by(fk_clase=data.id_clase, fk_alumno=data.id_alumno).first()
    if not inscripcion:
        raise HTTPException(status_code=404, detail="El alumno no está inscrito en la clase")
    
    competencia = db.query(Competencia).filter_by(id_competencia=data.id_competencia).first()
    if not competencia:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    
    criterios = db.query(CriterioDesempeno).filter_by(fk_competencia=data.id_competencia).all()
    cantidad_criterios = len(criterios)
    if cantidad_criterios == 0:
        raise HTTPException(status_code=400, detail="La competencia no tiene criterios definidos")
    
    # Validar cantidad de notas
    if not hasattr(data, "puntuacion") or not isinstance(data.puntuacion, list) or len(data.puntuacion) != cantidad_criterios:
        return {
            "error": True,
            "detalle": f"Esta competencia requiere {cantidad_criterios} notas (criterios) para ser calificada.",
            "criterios": [c.nombre for c in criterios]
        }
    
    # Calcular nota final
    nota_final = round(sum(data.puntuacion) / cantidad_criterios)
    
    # Asignar nivel de logro
    if nota_final >= 18:
        nivel_logro = "Excelente"
    elif 13 <= nota_final <= 17:
        nivel_logro = "Bueno"
    elif 8 <= nota_final <= 12:
        nivel_logro = "Regular"
    else:
        nivel_logro = "Insuficiente"
    
    comentario = data.comentario or ""
    clase = db.query(Clase).filter_by(id_clase=data.id_clase).first()
    id_docente = clase.fk_docente if clase else None
    
    evaluacion = Evaluacion(
        fk_clase=data.id_clase,
        fk_alumno=data.id_alumno,
        fk_competencia=data.id_competencia,
        fk_docente_evaluador=id_docente,
        fecha_evaluacion=date.today(),
        nota_final_competencia=nota_final,
        nivel_logro=nivel_logro,
        comentario=comentario
    )
    db.add(evaluacion)
    db.commit()
    db.refresh(evaluacion)
    
    # Guardar las puntuaciones por criterio
    for i, criterio in enumerate(criterios):
        resultado_criterio = ResultadoEvaluacion(
            fk_evaluacion=evaluacion.id_evaluacion,
            fk_criterio=criterio.id_criterio,
            puntuacion=data.puntuacion[i]
        )
        db.add(resultado_criterio)
    
    db.commit()
    
    return {
        "error": False,
        "id_evaluacion": evaluacion.id_evaluacion,
        "id_clase": evaluacion.fk_clase,
        "id_alumno": evaluacion.fk_alumno,
        "id_competencia": evaluacion.fk_competencia
    }


def listar_alumnos_evaluados_por_clase_service(db: Session, id_clase: int) -> Dict[str, Any]:
    """Lista los alumnos evaluados en una clase, con detalles de evaluación incluyendo código y tipo de competencia y notas por criterio."""
    clase = db.query(Clase).filter_by(id_clase=id_clase).first()
    nombre_clase = clase.nrc if clase else None
    evaluaciones = db.query(Evaluacion).filter_by(fk_clase=id_clase).all()
    alumnos_evaluados = []
    
    for ev in evaluaciones:
        alumno = db.query(Alumno).filter_by(id_alumno=ev.fk_alumno).first()
        competencia = db.query(Competencia).filter_by(id_competencia=ev.fk_competencia).first()
        criterios = db.query(CriterioDesempeno).filter_by(fk_competencia=ev.fk_competencia).all()
        
        # Obtener los resultados por criterio
        resultados_criterios = db.query(ResultadoEvaluacion).filter_by(fk_evaluacion=ev.id_evaluacion).all()
        
        competencia_info = {
            "id_competencia": competencia.id_competencia if competencia else None,
            "codigo": competencia.codigo if competencia else None,
            "nombre": competencia.nombre if competencia else None,
            "tipo": competencia.tipo if competencia else None
        }
        
        criterios_detallados = []
        criterios_nombres = []  
        
        for criterio in criterios:
            criterios_nombres.append(criterio.nombre)
            
            resultado = next(
                (r for r in resultados_criterios if r.fk_criterio == criterio.id_criterio), 
                None
            )
            
            puntuacion = resultado.puntuacion if resultado else None
            nivel = "Sin evaluar"

            if puntuacion is not None:
                if puntuacion >= 18:
                    nivel = "Logro destacado"
                elif 13 <= puntuacion <= 17:
                    nivel = "Logro esperado"
                elif 8 <= puntuacion <= 12:
                    nivel = "En proceso"
                else:
                    nivel = "En inicio"
            
            criterios_detallados.append({
                "id_criterio": criterio.id_criterio,
                "nombre": criterio.nombre,
                "puntuacion": puntuacion,
                "nivel": nivel,
                "comentario": None  
            })
        
        alumnos_evaluados.append({
            "id_alumno": ev.fk_alumno,
            "nombre_alumno": alumno.nombres if alumno else None,
            "codigo_alumno": alumno.codigo if alumno else None,
            "estado": alumno.estado if alumno else None,
            "competencia": competencia_info,
            "criterios": criterios_nombres,
            "criterios_detallados": criterios_detallados,
            "nota": ev.nota_final_competencia,
            "nivel_logro": ev.nivel_logro,
            "comentario": ev.comentario
        })
        
    return {
        "clase": {"nrc": nombre_clase, "id_clase": id_clase}, # Estructura más completa para el frontend
        "alumnos_evaluados": alumnos_evaluados
    }


def actualizar_evaluacion_service(db: Session, data) -> Dict[str, Any]:
    """Actualiza la nota de cada criterio, el comentario y la nota final de una evaluación existente."""
    
    # 1. Encontrar la evaluación principal usando también la competencia
    evaluacion = db.query(Evaluacion).filter_by(
        fk_clase=data.id_clase, 
        fk_alumno=data.id_alumno,
        fk_competencia=data.id_competencia
    ).first()

    if not evaluacion:
        raise HTTPException(status_code=404, detail="Evaluación no encontrada para ese alumno, clase y competencia")
    
    # 2. Obtener los criterios que pertenecen a esa competencia
    criterios = db.query(CriterioDesempeno).filter_by(fk_competencia=data.id_competencia).order_by(CriterioDesempeno.id_criterio).all()
    
    if len(data.notas) != len(criterios):
        raise HTTPException(status_code=400, detail=f"Se esperaban {len(criterios)} notas, pero se recibieron {len(data.notas)}")

    # 3. Actualizar la puntuación de cada criterio en la tabla ResultadoEvaluacion
    for i, criterio in enumerate(criterios):
        resultado_criterio = db.query(ResultadoEvaluacion).filter_by(
            fk_evaluacion=evaluacion.id_evaluacion,
            fk_criterio=criterio.id_criterio
        ).first()
        
        # Si ya existe un resultado para ese criterio, se actualiza. Si no, se crea.
        if resultado_criterio:
            resultado_criterio.puntuacion = data.notas[i]
        else:
            nuevo_resultado = ResultadoEvaluacion(
                fk_evaluacion=evaluacion.id_evaluacion,
                fk_criterio=criterio.id_criterio,
                puntuacion=data.notas[i]
            )
            db.add(nuevo_resultado)
            
    # 4. Calcular y actualizar la nota final y el comentario en la tabla Evaluacion
    # Filtramos por si alguna nota es None (el frontend puede enviar campos vacíos como null)
    notas_validas = [nota for nota in data.notas if nota is not None]
    if not notas_validas: # Si todas las notas son null, la nota final es null
        nota_final = None
        evaluacion.nivel_logro = None
    else:
        nota_final = round(sum(notas_validas) / len(notas_validas))
        # 5. Actualizar el nivel de logro basado en la nueva nota final
        if 16 <= nota_final <= 20:
            evaluacion.nivel_logro = "DESTACADO"
        elif 11 <= nota_final <= 15:
            evaluacion.nivel_logro = "ACEPTABLE"
        elif 0 <= nota_final <= 10:
            evaluacion.nivel_logro = "ELEMENTAL"


    evaluacion.nota_final_competencia = nota_final
    evaluacion.comentario = data.comentario or ""
    evaluacion.fecha_evaluacion = date.today() # Actualizamos la fecha de la última modificación
    
    # 6. Guardar todos los cambios en la base de datos
    db.commit()
    
    return {"mensaje": "Evaluación actualizada correctamente", "nota_final": nota_final}


def eliminar_evaluacion_service(db: Session, id_evaluacion: int) -> Dict[str, str]:
    """Elimina una evaluación por su ID."""
    evaluacion = db.query(Evaluacion).filter(Evaluacion.id_evaluacion == id_evaluacion).first()
    if not evaluacion:
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")
    
    # También eliminar los resultados asociados
    db.query(ResultadoEvaluacion).filter_by(fk_evaluacion=id_evaluacion).delete()
    
    db.delete(evaluacion)
    db.commit()
    return {"mensaje": "Evaluación eliminada correctamente"}
def get_alumnos_evaluados_por_codigo_docente(db: Session, codigo_docente: str):
    """Devuelve los alumnos evaluados por el docente indicado por su código."""
    from app.features.evaluaciones.evaluaciones_schemas import AlumnoEvaluadoResponse, CompetenciaEvaluacionInfo, CriterioConNota
    docente = db.query(Usuario).filter_by(codigo_docente=codigo_docente).first()
    if not docente:
        raise HTTPException(status_code=404, detail="Docente no encontrado con ese código")
    id_docente = docente.id_usuario
    evaluaciones = db.query(Evaluacion).filter_by(fk_docente_evaluador=id_docente).all()
    alumnos = []
    for ev in evaluaciones:
        alumno = db.query(Alumno).filter_by(id_alumno=ev.fk_alumno).first()
        competencia = db.query(Competencia).filter_by(id_competencia=ev.fk_competencia).first()
        criterios = db.query(CriterioDesempeno).filter_by(fk_competencia=ev.fk_competencia).all()
        resultados_criterios = db.query(ResultadoEvaluacion).filter_by(fk_evaluacion=ev.id_evaluacion).all()

        competencia_info = CompetenciaEvaluacionInfo(
            id_competencia=competencia.id_competencia if competencia else None,
            codigo=competencia.codigo if competencia else None,
            nombre=competencia.nombre if competencia else None,
            tipo=competencia.tipo if competencia else None
        )

        criterios_detallados = []
        criterios_nombres = []
        for criterio in criterios:
            criterios_nombres.append(criterio.nombre)
            resultado = next((r for r in resultados_criterios if r.fk_criterio == criterio.id_criterio), None)
            puntuacion = resultado.puntuacion if resultado else None
            nivel = "Sin evaluar"
            if puntuacion is not None:
                if puntuacion >= 18:
                    nivel = "Logro destacado"
                elif 13 <= puntuacion <= 17:
                    nivel = "Logro esperado"
                elif 8 <= puntuacion <= 12:
                    nivel = "En proceso"
                else:
                    nivel = "En inicio"
            criterios_detallados.append(CriterioConNota(
                id_criterio=criterio.id_criterio,
                nombre=criterio.nombre,
                puntuacion=puntuacion,
                nivel=nivel,
                comentario=None
            ))

        alumnos.append(AlumnoEvaluadoResponse(
            id_alumno=alumno.id_alumno if alumno else None,
            nombre_alumno=alumno.nombres if alumno else None,
            codigo_alumno=alumno.codigo if alumno else None,
            estado=alumno.estado if alumno else None,
            competencia=competencia_info,
            criterios=criterios_nombres,
            criterios_detallados=criterios_detallados,
            nota=ev.nota_final_competencia,
            nivel_logro=ev.nivel_logro,
            comentario=ev.comentario
        ))
    return alumnos


# --- Servicio para obtener todos los alumnos inscritos en una clase ---
def obtener_alumnos_de_clase_service(db: Session, id_clase: int):
    """
    Devuelve la lista de todos los alumnos inscritos en una clase específica.
    """
    inscripciones = db.query(Inscripcion).filter_by(fk_clase=id_clase).all()
    alumnos = []
    for insc in inscripciones:
        alumno = db.query(Alumno).filter_by(id_alumno=insc.fk_alumno).first()
        if alumno:
            alumnos.append({
                "id_alumno": alumno.id_alumno,
                "nombre_alumno": alumno.nombres,
                "codigo_alumno": alumno.codigo,
                "estado": alumno.estado
            })
    return alumnos