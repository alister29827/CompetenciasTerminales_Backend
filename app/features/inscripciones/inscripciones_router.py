from fastapi import APIRouter, Depends, HTTPException
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep
from app.features.inscripciones.inscripciones_schemas import InscripcionCreate, InscripcionesClaseResponse
from app.features.inscripciones.inscripciones_service import crear_inscripcion, get_inscripciones_por_clase
from app.models.alumno_model import Alumno
from app.models.clases_model import Clase
from app.models.inscripcion_model import Inscripcion
from app.db.session import SessionLocal

inscripciones_router = APIRouter(prefix="/inscripciones", tags=["Inscripciones"])

@inscripciones_router.get("/clase/{id_clase}", response_model=InscripcionesClaseResponse)
def get_inscripciones_clase(id_clase: int, current_user: dict = Depends(require_any_auth_dep)):
    """Obtiene todas las inscripciones de una clase específica con información de los alumnos."""
    resultado = get_inscripciones_por_clase(id_clase)
    if not resultado:
        raise HTTPException(status_code=404, detail="Clase no encontrada")
    return resultado

@inscripciones_router.get("/poblar-automatico")
def poblar_inscripciones_automatico(current_user: dict = Depends(require_supervisor_dep)):
    db = SessionLocal()
    alumnos = db.query(Alumno).all()
    clases = db.query(Clase).all()
    resultado = []
    for alumno in alumnos:
        cursos_inscritos = set()
        for clase in clases:
            if clase.fk_curso not in cursos_inscritos:
                # Verifica si ya existe la inscripción
                existe = db.query(Inscripcion).filter_by(fk_alumno=alumno.id_alumno, fk_clase=clase.id_clase).first()
                if not existe:
                    insc = Inscripcion(fk_alumno=alumno.id_alumno, fk_clase=clase.id_clase, estado="Activo")
                    db.add(insc)
                    db.commit()
                    db.refresh(insc)
                    resultado.append({
                        "alumno": alumno.nombres,
                        "clase": clase.nrc,
                        "curso": clase.fk_curso
                    })
                cursos_inscritos.add(clase.fk_curso)
    db.close()
    return {"inscripciones_realizadas": resultado}
    
@inscripciones_router.post("/")
def registrar_inscripcion(inscripcion: InscripcionCreate, current_user: dict = Depends(require_supervisor_dep)):
    return crear_inscripcion(inscripcion.fk_alumno, inscripcion.fk_clase)