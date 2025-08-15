from fastapi import APIRouter
from app.features.resultados_evaluacion.resultados_evaluacion_schemas import ResultadoEvaluacionCreate, ResultadoEvaluacionOut
from app.features.resultados_evaluacion.resultados_evaluacion_service import crear_resultado_evaluacion, listar_resultados

resultados_evaluacion_router = APIRouter(prefix="/resultados_evaluacion", tags=["Resultados Evaluación"])

@resultados_evaluacion_router.post("/", response_model=ResultadoEvaluacionOut)
def registrar_resultado(resultado: ResultadoEvaluacionCreate):
    return crear_resultado_evaluacion(resultado)

@resultados_evaluacion_router.get("/", response_model=list[ResultadoEvaluacionOut])
def obtener_resultados():
    return listar_resultados()
