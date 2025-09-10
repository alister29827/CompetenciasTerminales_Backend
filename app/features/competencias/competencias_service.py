# -*- coding: utf-8 -*-
import os
import json
import re
import unicodedata
from datetime import datetime
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from fastapi.responses import FileResponse
from app.models import Competencia as CompetenciasModel
from app.models.criterios_desempeno_model import CriterioDesempeno

# --- CONFIGURACIÓN DE DIRECTORIO ESTÁTICO ---
STATIC_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "static", "competencias")
os.makedirs(STATIC_DIR, exist_ok=True)


# --- FUNCIÓN AUXILIAR PARA SANITIZAR NOMBRES DE ARCHIVOS ---
def _sanitize_filename(filename: str | None, competencia_id: int) -> str:
    """
    Sanitiza el nombre de archivo para que sea seguro para el sistema de archivos,
    pero manteniendo la mayor parte del nombre original posible.
    """
    if not filename:
        return f"{competencia_id}_archivo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    
    # Separar nombre y extensión
    name, ext = os.path.splitext(filename)
    if not ext:
        ext = '.pdf'  # Extensión por defecto si no tiene
    
    # Normalizar caracteres Unicode pero preservar caracteres acentuados
    name = unicodedata.normalize('NFC', name)  # Usar NFC en lugar de NFKD para preservar acentos
    
    # Remover solo caracteres que son problemáticos para el sistema de archivos
    # Mantener Unicode válido incluyendo acentos
    forbidden_chars = '<>:"/\\|?*'
    for char in forbidden_chars:
        name = name.replace(char, '_')
    
    # Remover caracteres de control (0x00-0x1f)
    name = re.sub(r'[\x00-\x1f]', '', name)
    
    # Limitar longitud pero mantener información importante
    max_length = 200  # Dejar espacio para el ID y extensión
    if len(name) > max_length:
        # Mantener el inicio y final del nombre
        middle_cut = max_length - 20
        name = name[:middle_cut//2] + "..." + name[-(middle_cut//2):]
    
    # Limpiar espacios múltiples y al inicio/final
    name = re.sub(r'\s+', ' ', name.strip())
    
    # Si después de la sanitización no queda nada útil, usar un nombre por defecto
    if not name or name.isspace():
        name = f"archivo_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    # Construir nombre final con ID y extensión
    safe_filename = f"{competencia_id}_{name}{ext}"
    
    return safe_filename


# --- FUNCIÓN AUXILIAR PARA PROCESAR CRITERIOS ---
def _parse_criterios(criterios_data: str | None) -> list[str]:
    """Convierte un string (JSON o separado por comas) a una lista de nombres de criterios."""
    if not criterios_data:
        return []
    try:
        criterios_list = json.loads(criterios_data)
        if isinstance(criterios_list, list):
            return [str(item).strip() for item in criterios_list if str(item).strip()]
        raise ValueError("El JSON no es una lista.")
    except (json.JSONDecodeError, ValueError):
        return [c.strip() for c in criterios_data.split(",") if c.strip()]


# --- OPERACIONES CRUD ---
def get_competencias(db: Session):
    """Obtiene todas las competencias y las prepara para el frontend."""
    competencias = db.query(CompetenciasModel).all()
    from .competencias_schemas import CompetenciaResponse, CriterioDesempenoResponse
    result = []
    for comp in competencias:
        criterios = getattr(comp, "criterios", [])
        criterios_list = [
            CriterioDesempenoResponse(
                id_criterio=c.id_criterio,
                fk_competencia=c.fk_competencia,
                nombre=c.nombre
            ) for c in criterios
        ]
        if comp.documento_pdf:
            pdf_url = f"/api/competencias/pdf/{comp.id_competencia}"
        else:
            pdf_url = None
        result.append(CompetenciaResponse(
            id_competencia=comp.id_competencia,
            codigo=comp.codigo,
            nombre=comp.nombre,
            tipo=comp.tipo,
            descripcion=comp.descripcion,
            documento_pdf=pdf_url,
            criterios_desempeno=criterios_list
        ))
    return result


def get_competencia(competencia_id: int, db: Session):
    """Obtiene una competencia por su ID y la prepara para el frontend."""
    from .competencias_schemas import CompetenciaResponse, CriterioDesempenoResponse
    comp = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not comp:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    criterios = getattr(comp, "criterios", [])
    criterios_list = [
        CriterioDesempenoResponse(
            id_criterio=c.id_criterio,
            fk_competencia=c.fk_competencia,
            nombre=c.nombre
        ) for c in criterios
    ]
    # Si existe documento_pdf, devolver la URL accesible para el frontend
    if comp.documento_pdf:
        pdf_url = f"/api/competencias/pdf/{comp.id_competencia}"
    else:
        pdf_url = None
    return CompetenciaResponse(
        id_competencia=comp.id_competencia,
        codigo=comp.codigo,
        nombre=comp.nombre,
        tipo=comp.tipo,
        descripcion=comp.descripcion,
        documento_pdf=pdf_url,
        criterios_desempeno=criterios_list
    )


def get_competencias_por_clase(id_clase: int, db: Session):
    """Obtiene todas las competencias asociadas a una clase específica a través del curso con sus criterios de desempeño."""
    from app.models.clases_model import Clase
    from app.models.curso_model import Curso
    from app.models.curso_competencia_model import CursoCompetencia
    from sqlalchemy.orm import joinedload
    
    # Verificar que la clase existe
    clase = db.query(Clase).filter(Clase.id_clase == id_clase).first()
    if not clase:
        raise HTTPException(status_code=404, detail="Clase no encontrada")
    
    # Obtener competencias asignadas al curso de la clase a través de curso_competencia
    # Esta es la relación correcta: Clase → Curso → CursoCompetencia → Competencias
    competencias = (
        db.query(CompetenciasModel)
        .options(joinedload(CompetenciasModel.criterios))
        .join(CursoCompetencia, CompetenciasModel.id_competencia == CursoCompetencia.fk_competencia)
        .join(Curso, CursoCompetencia.fk_curso == Curso.id_curso)
        .join(Clase, Curso.id_curso == Clase.fk_curso)
        .filter(Clase.id_clase == id_clase)
        .distinct()
        .all()
    )
    
    # Forzar la carga de criterios y crear objetos explícitos para la serialización
    result = []
    for competencia in competencias:
        # Forzar la carga de criterios
        criterios = competencia.criterios
        
        # Crear un objeto dict que Pydantic pueda serializar fácilmente
        comp_data = {
            'id_competencia': competencia.id_competencia,
            'codigo': competencia.codigo,
            'nombre': competencia.nombre,
            'tipo': competencia.tipo,
            'criterios_desempeno': [
                {
                    'id_criterio': c.id_criterio,
                    'fk_competencia': c.fk_competencia,
                    'nombre': c.nombre
                }
                for c in criterios
            ]
        }
        result.append(comp_data)
    
    return result


async def create_competencia(nombre: str, tipo: str, codigo: str, descripcion: str, criterios_desempeno: str | None, file: UploadFile | None, db: Session):
    """
    Crea una nueva competencia, sus criterios y sube un archivo PDF en una única transacción atómica.
    """
    criterios_list = _parse_criterios(criterios_desempeno)
    
    try:
        # 1. Crear la instancia del modelo Competencia
        nueva_competencia = CompetenciasModel(
            codigo=codigo,
            nombre=nombre,
            tipo=tipo,
            descripcion=descripcion
        )
        db.add(nueva_competencia)
        db.flush()  # Asigna un ID a nueva_competencia sin hacer commit

        # 2. Crear y añadir los criterios de desempeño
        if criterios_list:
            for nombre_criterio in criterios_list:
                criterio = CriterioDesempeno(fk_competencia=nueva_competencia.id_competencia, nombre=nombre_criterio)
                db.add(criterio)

        # 3. Guardar el archivo PDF si se proporciona
        if file:
            filename = _sanitize_filename(file.filename, nueva_competencia.id_competencia)
            file_path = os.path.join(STATIC_DIR, filename)
            
            # Crear el directorio si no existe
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            try:
                # Escribir archivo binario directamente (sin encoding)
                with open(file_path, "wb") as buffer:
                    content = await file.read()
                    buffer.write(content)
                nueva_competencia.documento_pdf = f"competencias/{filename}"
            except UnicodeEncodeError as unicode_error:
                raise HTTPException(
                    status_code=500,
                    detail=f"Error de codificación en el nombre del archivo: {str(unicode_error)}"
                )
            except Exception as file_error:
                raise HTTPException(
                    status_code=500, 
                    detail=f"Error al guardar el archivo: {str(file_error)}"
                )

        # 4. Confirmar todos los cambios en la base de datos
        db.commit()
        db.refresh(nueva_competencia)
        return nueva_competencia

    except Exception as e:
        # 5. Si algo falla, revertir todos los cambios
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al crear la competencia: {str(e)}")


async def update_competencia(competencia_id: int, nombre: str, tipo: str, codigo: str, descripcion: str, criterios_desempeno: str | None, file: UploadFile | None, db: Session):
    """
    Actualiza una competencia, sus criterios y su archivo PDF en una única transacción atómica.
    """
    competencia_db = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia_db:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")

    try:
        # 1. Actualizar los campos de la competencia
        competencia_db.codigo = codigo
        competencia_db.nombre = nombre
        competencia_db.tipo = tipo
        competencia_db.descripcion = descripcion

        # 2. Actualizar criterios (borrar los antiguos y crear los nuevos)
        if criterios_desempeno is not None:
            criterios_list = _parse_criterios(criterios_desempeno)
            # Borrar criterios existentes
            db.query(CriterioDesempeno).filter(CriterioDesempeno.fk_competencia == competencia_id).delete(synchronize_session=False)
            # Añadir nuevos criterios
            for nombre_criterio in criterios_list:
                criterio = CriterioDesempeno(fk_competencia=competencia_id, nombre=nombre_criterio)
                db.add(criterio)

        # 3. Actualizar el archivo PDF si se proporciona uno nuevo
        if file:
            filename = _sanitize_filename(file.filename, competencia_id)
            file_path = os.path.join(STATIC_DIR, filename)
            
            # Crear el directorio si no existe
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            try:
                # Escribir archivo binario directamente (sin encoding)
                with open(file_path, "wb") as buffer:
                    content = await file.read()
                    buffer.write(content)
                competencia_db.documento_pdf = f"competencias/{filename}"
            except UnicodeEncodeError as unicode_error:
                raise HTTPException(
                    status_code=500,
                    detail=f"Error de codificación en el nombre del archivo: {str(unicode_error)}"
                )
            except Exception as file_error:
                raise HTTPException(
                    status_code=500, 
                    detail=f"Error al guardar el archivo: {str(file_error)}"
                )

        # 4. Confirmar todos los cambios
        db.commit()
        db.refresh(competencia_db)
        return competencia_db

    except Exception as e:
        # 5. Si algo falla, revertir
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al actualizar la competencia: {str(e)}")


def delete_competencia(competencia_id: int, db: Session):
    """Elimina una competencia (los criterios se borran en cascada gracias a la relación)."""
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia:
        raise HTTPException(status_code=404, detail="Competencia no encontrada")
    # Opcional: Eliminar el archivo físico si existe
    if competencia.documento_pdf:
        file_path = os.path.join(os.path.dirname(STATIC_DIR), competencia.documento_pdf)
        if os.path.exists(file_path):
            os.remove(file_path)
    db.delete(competencia)
    db.commit()
    return {"detail": "Competencia eliminada exitosamente"}


def get_competencia_pdf(competencia_id: int, db: Session):
    """Obtiene y sirve el archivo PDF de una competencia."""
    competencia = db.query(CompetenciasModel).filter(CompetenciasModel.id_competencia == competencia_id).first()
    if not competencia or not competencia.documento_pdf:
        raise HTTPException(status_code=404, detail="La competencia no tiene un documento PDF asociado.")
    # Construye la ruta absoluta al archivo PDF
    file_path = os.path.join(STATIC_DIR, os.path.basename(competencia.documento_pdf))
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="El archivo PDF no existe en el servidor.")
    return FileResponse(file_path, media_type="application/pdf", filename=os.path.basename(file_path))