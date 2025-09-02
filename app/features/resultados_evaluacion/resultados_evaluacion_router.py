from fastapi import APIRouter, HTTPException, Body
from app.features.resultados_evaluacion.resultados_evaluacion_service import registrar_resultados_evaluacion, listar_resultados
from app.features.resultados_evaluacion.resultados_evaluacion_schemas import RegistrarResultadosRequest, RegistrarResultadosResponse

# --- Inicialización del router ---
resultados_evaluacion_router = APIRouter(prefix="/resultados_evaluacion", tags=["Resultados Evaluación"])

# --- Endpoint para registrar resultados de evaluación ---
@resultados_evaluacion_router.post("/resultados/calificar", response_model=RegistrarResultadosResponse)
def calificar_resultados(data: RegistrarResultadosRequest = Body(...)):
    try:
        respuesta = registrar_resultados_evaluacion(data.id_evaluacion, data.resultados)
        return RegistrarResultadosResponse(**respuesta)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# --- Endpoint para listar resultados ---
@resultados_evaluacion_router.get("/", response_model=list)
def obtener_resultados():
    return listar_resultados()