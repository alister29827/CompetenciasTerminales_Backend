from sqlalchemy.orm import Session
from app.models.clases_model import Clase
from .clases_schemas import ClaseCreate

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
            'fk_curso': r.fk_curso,
            'fk_docente': r.fk_docente
        }
        for r in results
    ]
