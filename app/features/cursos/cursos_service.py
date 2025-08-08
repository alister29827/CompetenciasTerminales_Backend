from sqlalchemy.orm import Session
from app.models.curso_model import Curso
from app.models.curso_competencia_model import CursoCompetencia
from app.models.competencias_model import Competencia
from .cursos_schemas import CursoCreate

def asociar_competencia_a_curso(db: Session, id_curso: int, id_competencia: int):
    # Verificar que el curso y la competencia existan
    curso = db.query(Curso).filter(Curso.id_curso == id_curso).first()
    competencia = db.query(Competencia).filter(Competencia.id_competencia == id_competencia).first()
    if not curso or not competencia:
        return None
    # Verificar que la relación no exista ya
    existe = db.query(CursoCompetencia).filter_by(fk_curso=id_curso, fk_competencia=id_competencia).first()
    if existe:
        return "exists"
    relacion = CursoCompetencia(fk_curso=id_curso, fk_competencia=id_competencia)
    db.add(relacion)
    db.commit()
    db.refresh(relacion)
    return relacion

# Servicio para eliminar la relación curso-competencia
def eliminar_competencia_de_curso(db: Session, id_curso: int, id_competencia: int):
    relacion = db.query(CursoCompetencia).filter_by(fk_curso=id_curso, fk_competencia=id_competencia).first()
    print(f"Buscando relacion: fk_curso={id_curso}, fk_competencia={id_competencia}")
    print(f"Relacion encontrada: {relacion}")
    if not relacion:
        print("No se encontró la relación para eliminar.")
        return False
    db.delete(relacion)
    db.commit()
    print("Relación eliminada correctamente.")
    return True




def crear_curso(db: Session, curso_data: CursoCreate):
    # Validar que se permita una o dos competencias
    if getattr(curso_data, 'competencias_list', None):
        if len(curso_data.competencias_list) not in [1, 2]:
            raise ValueError("Debes asociar una o dos competencias al crear un curso.")

    nuevo_curso = Curso(
        nombre=curso_data.nombre,
        sede=curso_data.sede
    )
    db.add(nuevo_curso)
    db.commit()
    db.refresh(nuevo_curso)

    # Asociar competencias si se envía la lista
    if getattr(curso_data, 'competencias_list', None):
        for comp_id in curso_data.competencias_list:
            existe = db.query(CursoCompetencia).filter_by(fk_curso=nuevo_curso.id_curso, fk_competencia=comp_id).first()
            if not existe:
                relacion = CursoCompetencia(fk_curso=nuevo_curso.id_curso, fk_competencia=comp_id)
                db.add(relacion)
        db.commit()

    return nuevo_curso


# Actualizar nombre, sede y competencias asociadas a un curso
def actualizar_curso_y_competencias(db: Session, id_curso: int, body):
    if len(body.competencias_list) not in [1, 2]:
        raise ValueError("Debes asociar una o dos competencias al actualizar el curso.")
    curso = db.query(Curso).filter(Curso.id_curso == id_curso).first()
    if not curso:
        return None
    # Actualizar nombre y sede
    curso.nombre = body.nombre
    curso.sede = body.sede
    db.commit()
    # Eliminar relaciones actuales
    db.query(CursoCompetencia).filter_by(fk_curso=id_curso).delete()
    # Agregar nuevas relaciones
    for comp_id in body.competencias_list:
        relacion = CursoCompetencia(fk_curso=id_curso, fk_competencia=comp_id)
        db.add(relacion)
    db.commit()
    return True


def listar_cursos(db: Session):
    cursos = db.query(Curso).all()
    resultado = []
    for curso in cursos:
        competencias = []
        for comp in curso.competencias:
            competencias.append({
                "id_competencia": comp.id_competencia,
                "codigo": comp.codigo,
                "nombre": comp.nombre,
                "tipo": comp.tipo
            })
        resultado.append({
            "id_curso": curso.id_curso,
            "nombre": curso.nombre,
            "sede": curso.sede,
            "competencias": competencias
        })
    return resultado

# Obtener competencias de un curso específico
def obtener_competencias_de_curso(db: Session, id_curso: int):
    curso = db.query(Curso).filter(Curso.id_curso == id_curso).first()
    if not curso:
        return []
    resultado = []
    for comp in curso.competencias:
        resultado.append({
            "id_curso": curso.id_curso,
            "nombre": curso.nombre,
            "sede": curso.sede,
            "codigo": comp.codigo,
            "nombre_competencia": comp.nombre,
            "tipo": comp.tipo
        })
    return resultado
