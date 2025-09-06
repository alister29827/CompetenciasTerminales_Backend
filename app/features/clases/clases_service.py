from sqlalchemy.orm import Session
from app.models.clases_model import Clase
from .clases_schemas import ClaseCreate, ClaseUpdate

def eliminar_clase(db: Session, id_clase: int):
    clase = db.query(Clase).filter(Clase.id_clase == id_clase).first()
    if not clase:
        return False
    db.delete(clase)
    db.commit()
    return True
def update_clase(db: Session, id_clase: int, clase_update: ClaseUpdate):
    clase = db.query(Clase).filter(Clase.id_clase == id_clase).first()
    if not clase:
        return None
    if clase_update.nrc is not None:
        clase.nrc = clase_update.nrc
    if clase_update.fk_curso is not None:
        clase.fk_curso = clase_update.fk_curso
    if clase_update.fk_docente is not None:
        clase.fk_docente = clase_update.fk_docente
    db.commit()
    db.refresh(clase)
    return clase

def crear_clase(db: Session, clase_data: ClaseCreate):
    nueva_clase = Clase(
        nrc=clase_data.nrc,
        fk_curso=clase_data.fk_curso,
        fk_docente=clase_data.fk_docente
    )
    db.add(nueva_clase)
    db.commit()
    db.refresh(nueva_clase)
    return nueva_clase

def listar_clases(db: Session):
    return db.query(Clase).all()
from app.models.curso_model import Curso
from app.models.usuarios_model import Usuario

def listar_clases_enriched(db: Session):
    results = (
        db.query(
            Clase.id_clase,
            Clase.nrc,
            Curso.nombre.label('nombre_curso'),
            Curso.sede,
            Usuario.nombre.label('nombre_docente'),
            Usuario.codigo_docente.label('codigo_docente'),
            Clase.fk_curso,
            Clase.fk_docente
        )
        .join(Curso, Clase.fk_curso == Curso.id_curso)
        .join(Usuario, Clase.fk_docente == Usuario.id_usuario)
        .all()
    )
    return [
        {
            'id_clase': r.id_clase,
            'nrc': r.nrc,
            'nombre_curso': r.nombre_curso,
            'sede': r.sede,
            'nombre_docente': r.nombre_docente,
            'codigo_docente': r.codigo_docente,
            'fk_curso': r.fk_curso,
            'fk_docente': r.fk_docente
        }
        for r in results
    ]

def listar_clases_por_docente(db: Session, id_docente: int):
    results = (
        db.query(
            Clase.id_clase,
            Clase.nrc,
            Curso.nombre.label('nombre_curso'),
            Curso.sede,
            Usuario.nombre.label('nombre_docente'),
            Usuario.codigo_docente.label('codigo_docente'),
            Clase.fk_curso,
            Clase.fk_docente
        )
        .join(Curso, Clase.fk_curso == Curso.id_curso)
        .join(Usuario, Clase.fk_docente == Usuario.id_usuario)
        .filter(Clase.fk_docente == id_docente)
        .all()
    )
    return [
        {
            'id_clase': r.id_clase,
            'nrc': r.nrc,
            'nombre_curso': r.nombre_curso,
            'sede': r.sede,
            'nombre_docente': r.nombre_docente,
            'codigo_docente': r.codigo_docente,
            'fk_curso': r.fk_curso,
            'fk_docente': r.fk_docente
        }
        for r in results
    ]
def get_clases(db: Session):
    return listar_clases(db)