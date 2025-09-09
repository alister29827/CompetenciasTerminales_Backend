from app.models.inscripcion_model import Inscripcion
from app.models.alumno_model import Alumno
from app.models.clases_model import Clase
from app.db.session import SessionLocal

def crear_inscripcion(fk_alumno: int, fk_clase: int):
    db = SessionLocal()
    nueva = Inscripcion(fk_alumno=fk_alumno, fk_clase=fk_clase, estado="Activo")
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    db.close()
    return nueva

def actualizar_estado_inscripcion_por_alumno_clase(id_alumno: int, id_clase: int, nuevo_estado: str):
    db = SessionLocal()
    insc = db.query(Inscripcion).filter_by(fk_alumno=id_alumno, fk_clase=id_clase).first()
    if not insc:
        db.close()
        return False
    insc.estado = nuevo_estado
    db.commit()
    db.close()
    return True

def eliminar_inscripcion_por_alumno_clase(id_alumno: int, id_clase: int):
    db = SessionLocal()
    insc = db.query(Inscripcion).filter_by(fk_alumno=id_alumno, fk_clase=id_clase).first()
    if not insc:
        db.close()
        return False
    db.delete(insc)
    db.commit()
    db.close()
    return True

def get_inscripciones_por_clase(id_clase: int):
    """Obtiene todas las inscripciones de una clase con información de los alumnos."""
    db = SessionLocal()
    try:
        # Obtener información de la clase
        clase = db.query(Clase).filter(Clase.id_clase == id_clase).first()
        if not clase:
            return None
        
        # Obtener inscripciones con información de alumnos usando campos específicos
        inscripciones = (
            db.query(
                Inscripcion.id_inscripcion,
                Inscripcion.estado.label('estado_inscripcion'),
                Alumno.id_alumno,
                Alumno.nombres,
                Alumno.codigo
            )
            .join(Alumno, Inscripcion.fk_alumno == Alumno.id_alumno)
            .filter(Inscripcion.fk_clase == id_clase)
            .all()
        )
        
        alumnos_inscritos = []
        for inscripcion in inscripciones:
            alumnos_inscritos.append({
                "id_alumno": inscripcion.id_alumno,
                "nombre_alumno": inscripcion.nombres,
                "codigo_alumno": inscripcion.codigo,
                "estado": inscripcion.estado_inscripcion  # Estado desde inscripciones
            })
        
        return {
            "clase": clase.nrc,
            "alumnos_inscritos": alumnos_inscritos
        }
    finally:
        db.close()
