from fastapi import APIRouter, HTTPException, Depends
from app.features.auth.decorators import require_supervisor_dep, require_any_auth_dep
from app.features.evaluaciones.evaluaciones_schemas import EvaluacionCreate, EvaluacionOut
from app.features.evaluaciones.evaluaciones_service import crear_evaluacion
from app.models.evaluaciones_model import Evaluacion
from app.db.session import SessionLocal

evaluaciones_router = APIRouter(prefix="/evaluaciones", tags=["Evaluaciones"])

@evaluaciones_router.post("/", response_model=EvaluacionOut)
def registrar_evaluacion(evaluacion: EvaluacionCreate, current_user: dict = Depends(require_any_auth_dep)):
    return crear_evaluacion(evaluacion)

@evaluaciones_router.get("/", response_model=list[EvaluacionOut])
def listar_evaluaciones(current_user: dict = Depends(require_any_auth_dep)):
    db = SessionLocal()
    evaluaciones = db.query(Evaluacion).all()
    db.close()
    return evaluaciones

@evaluaciones_router.put("/{id_evaluacion}", response_model=EvaluacionOut)
def actualizar_evaluacion(id_evaluacion: int, evaluacion: EvaluacionCreate, current_user: dict = Depends(require_any_auth_dep)):
    db = SessionLocal()
    evaluacion_db = db.query(Evaluacion).filter(Evaluacion.id_evaluacion == id_evaluacion).first()
    if not evaluacion_db:
        db.close()
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")
    for key, value in evaluacion.dict().items():
        setattr(evaluacion_db, key, value)
    db.commit()
    db.refresh(evaluacion_db)
    db.close()
    return evaluacion_db

@evaluaciones_router.delete("/{id_evaluacion}")
def eliminar_evaluacion(id_evaluacion: int, current_user: dict = Depends(require_supervisor_dep)):
    db = SessionLocal()
    evaluacion = db.query(Evaluacion).filter(Evaluacion.id_evaluacion == id_evaluacion).first()
    if not evaluacion:
        db.close()
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")
    db.delete(evaluacion)
    db.commit()
    db.close()
    return {"mensaje": "Evaluación eliminada correctamente"}
