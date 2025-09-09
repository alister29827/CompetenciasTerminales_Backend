from sqlalchemy.orm import Session
from app.models.alumno_model import Alumno
from .alumnos_schemas import AlumnoCreate, AlumnoUpdate

def eliminar_alumno(db: Session, id_alumno: int):
    alumno = db.query(Alumno).filter(Alumno.id_alumno == id_alumno).first()
    if not alumno:
        return False
    db.delete(alumno)
    db.commit()
    return True
    
def eliminar_inscripcion(db: Session, id_alumno: int, id_clase: int):
    from app.models.inscripcion_model import Inscripcion

    inscripcion = db.query(Inscripcion).filter_by(fk_alumno=id_alumno, fk_clase=id_clase).first()
    if not inscripcion:
        return False
    db.delete(inscripcion)
    db.commit()
    return True

def crear_alumno(db: Session, alumno_data: AlumnoCreate):
    nuevo_alumno = Alumno(
        codigo=alumno_data.codigo,
        nombres=alumno_data.nombres,
        estado=alumno_data.estado
    )
    db.add(nuevo_alumno)
    db.commit()
    db.refresh(nuevo_alumno)
    return nuevo_alumno

def listar_alumnos(db: Session):
    return db.query(Alumno).all()

def actualizar_alumno(db: Session, id_alumno: int, alumno_update: AlumnoUpdate):
    alumno = db.query(Alumno).filter(Alumno.id_alumno == id_alumno).first()
    if not alumno:
        return None
    if alumno_update.codigo is not None:
        alumno.codigo = alumno_update.codigo
    if alumno_update.nombres is not None:
        alumno.nombres = alumno_update.nombres
    if alumno_update.estado is not None:
        alumno.estado = alumno_update.estado
    db.commit()
    db.refresh(alumno)
    return alumno

def obtener_alumno_por_id(db: Session, id_alumno: int):
    return db.query(Alumno).filter(Alumno.id_alumno == id_alumno).first()

def listar_alumnos_por_clase(db: Session, id_clase: int):
    from app.models.inscripcion_model import Inscripcion
    from app.models.alumno_model import Alumno

    inscripciones = db.query(Inscripcion).filter(Inscripcion.fk_clase == id_clase).all()
    alumnos_ids = [insc.fk_alumno for insc in inscripciones]
    return db.query(Alumno).filter(Alumno.id_alumno.in_(alumnos_ids)).all()

def crear_alumnos_e_inscribir(db: Session, alumnos_data: list[AlumnoCreate], id_clase: int):
    from app.models.inscripcion_model import Inscripcion
    from app.models.alumno_model import Alumno

    alumnos_creados = []
    for alumno_data in alumnos_data:
        # Buscar si ya existe el alumno por código
        alumno = db.query(Alumno).filter_by(codigo=alumno_data.codigo).first()
        if not alumno:
            alumno = Alumno(
                codigo=alumno_data.codigo,
                nombres=alumno_data.nombres,
                estado=alumno_data.estado
            )
            db.add(alumno)
            db.flush()  # Para obtener el id_alumno

        # Verificar si ya está inscrito en la clase
        inscripcion_existente = db.query(Inscripcion).filter_by(fk_alumno=alumno.id_alumno, fk_clase=id_clase).first()
        if not inscripcion_existente:
            inscripcion = Inscripcion(
                fk_alumno=alumno.id_alumno,
                fk_clase=id_clase,
                estado=alumno.estado  # Estado inicial igual al del alumno
            )
            db.add(inscripcion)

        alumnos_creados.append(alumno)

    db.commit()
    for alumno in alumnos_creados:
        db.refresh(alumno)
    return alumnos_creados