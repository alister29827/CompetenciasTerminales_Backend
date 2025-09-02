from sqlalchemy.orm import Session, joinedload
from app.models.curso_model import Curso
from app.models.curso_competencia_model import CursoCompetencia
from app.models.competencias_model import Competencia
from .cursos_schemas import CursoCreate

def crear_curso(db: Session, curso_data: CursoCreate):
    """
    Crea un nuevo curso y asocia sus competencias en una única transacción atómica.
    """
    if getattr(curso_data, 'competencias_list', None):
        if len(curso_data.competencias_list) not in [1, 2]:
            raise ValueError("Debes asociar una o dos competencias al crear un curso.")

    try:
        nuevo_curso = Curso(
            nombre=curso_data.nombre,
            sede=curso_data.sede
        )
        db.add(nuevo_curso)
        db.flush()  
        if getattr(curso_data, 'competencias_list', None):
            for comp_id in curso_data.competencias_list:
                if not db.get(Competencia, comp_id):
                    raise ValueError(f"La competencia con ID {comp_id} no existe.")
                relacion = CursoCompetencia(fk_curso=nuevo_curso.id_curso, fk_competencia=comp_id)
                db.add(relacion)
        
        db.commit()
        db.refresh(nuevo_curso)
        return nuevo_curso

    except Exception as e:
        db.rollback()
        print(f"Error al crear curso: {e}")  # Esto imprime el error en la consola
        raise 

def listar_cursos(db: Session):
    """
    Lista todos los cursos y sus competencias de forma eficiente.
    `joinedload` evita el problema de N+1 queries.
    """
    return db.query(Curso).options(joinedload(Curso.competencias)).all()

def obtener_competencias_de_curso(db: Session, id_curso: int):
    """Obtiene las competencias de un curso específico."""
    curso = db.query(Curso).filter(Curso.id_curso == id_curso).first()
    if not curso:
        return []
    
    resultado = []
    for comp in curso.competencias:
        resultado.append({
            "id_curso": curso.id_curso,
            "nombre_curso": curso.nombre,
            "sede": curso.sede,
            "id_competencia": comp.id_competencia,
            "codigo_competencia": comp.codigo,
            "nombre_competencia": comp.nombre,
            "tipo_competencia": comp.tipo
        })
    return resultado


def actualizar_curso_y_competencias(db: Session, id_curso: int, body):
    """Actualiza un curso y sus competencias en una única transacción atómica."""
    if len(body.competencias_list) not in [1, 2]:
        raise ValueError("Debes asociar una o dos competencias al actualizar el curso.")
    
    try:
        curso = db.query(Curso).filter(Curso.id_curso == id_curso).first()
        if not curso:
            return None
        curso.nombre = body.nombre
        curso.sede = body.sede
        db.query(CursoCompetencia).filter_by(fk_curso=id_curso).delete(synchronize_session=False)
        for comp_id in body.competencias_list:
            if not db.get(Competencia, comp_id):
                 raise ValueError(f"La competencia con ID {comp_id} no existe.")
            relacion = CursoCompetencia(fk_curso=id_curso, fk_competencia=comp_id)
            db.add(relacion)
        db.commit()
        return True

    except Exception:
        db.rollback()
        raise

def eliminar_curso(db: Session, id_curso: int):
    """Busca un curso por su ID y lo elimina de la base de datos."""
    curso = db.get(Curso, id_curso)
    if not curso:
        return None
        
    db.delete(curso)
    db.commit()
    return curso

def eliminar_todas_competencias_de_curso(db: Session, id_curso: int):
    """Elimina todas las relaciones de competencias de un curso."""
    curso = db.get(Curso, id_curso)
    if not curso:
        return 0

    eliminadas = db.query(CursoCompetencia).filter_by(fk_curso=id_curso).delete()
    db.commit()
    return eliminadas

def asociar_competencia_a_curso(db: Session, id_curso: int, id_competencia: int):
    """Asocia una competencia individual a un curso."""
    curso = db.get(Curso, id_curso)
    competencia = db.get(Competencia, id_competencia)
    
    if not curso or not competencia:
        return None
        
    existe = db.query(CursoCompetencia).filter_by(fk_curso=id_curso, fk_competencia=id_competencia).first()
    if existe:
        return "exists"
        
    relacion = CursoCompetencia(fk_curso=id_curso, fk_competencia=id_competencia)
    db.add(relacion)
    db.commit()
    db.refresh(relacion)
    return relacion