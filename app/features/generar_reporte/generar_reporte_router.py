import io
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from app.features.auth.decorators import require_any_auth_dep
import os
from app.features.generar_reporte.GenerarExel.Cuerpo_Competencia_Generica import (
    crear_plantilla_excel_por_codigo as crear_excel_generica,
)
from app.features.generar_reporte.GenerarExel.Cuerpo_Competencia_Especifica import (
    crear_plantilla_excel_por_codigo as crear_excel_especifica,
)
from app.features.generar_reporte.generar_reporte_schemas import (
    EvaluacionClase,
    GenerarReporteRequest,
    ReporteGeneradoResponse,
)
from app.features.generar_reporte.generar_reporte_service import (
    generar_reporte_evaluaciones,
    generar_zip_excel_sesiones,
    listar_evaluaciones_por_clase,
    obtener_detalle_reporte,
    obtener_reportes_generados,
)

generar_reporte_router = APIRouter(
    prefix="/generar-reporte", tags=["Generar Reporte"]
)

@generar_reporte_router.get(
    "/evaluaciones/{id_clase}", response_model=List[EvaluacionClase]
)
def obtener_evaluaciones_por_clase(
    id_clase: int, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Lista todas las evaluaciones de los estudiantes inscritos en una clase específica.
    """
    return listar_evaluaciones_por_clase(id_clase)

@generar_reporte_router.get("/sesiones")
def listar_sesiones_evaluacion(
    id_clase: int = None, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Lista todas las sesiones de evaluación generadas, opcionalmente filtradas por clase.
    """
    return obtener_reportes_generados(id_clase)


@generar_reporte_router.get(
    "/sesiones/{id_sesion}", response_model=ReporteGeneradoResponse
)
def obtener_sesion_detalle(
    id_sesion: int, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Obtiene el detalle completo de una sesión de evaluación específica.
    """
    return obtener_detalle_reporte(id_sesion)






@generar_reporte_router.post("/generar-especifica", response_model=ReporteGeneradoResponse)
def generar_reporte_especifica(
    request: GenerarReporteRequest, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Genera un reporte de competencia específica y devuelve los datos del reporte.
    """
    reporte_data = generar_reporte_evaluaciones(request)
    # Aquí podrías llamar a crear_excel_especifica si quieres generar el archivo
    return reporte_data


@generar_reporte_router.post("/generar-generica", response_model=ReporteGeneradoResponse)
def generar_reporte_generica(
    request: GenerarReporteRequest, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Genera un reporte de competencia genérica y devuelve los datos del reporte.
    """
    reporte_data = generar_reporte_evaluaciones(request)
    return reporte_data



@generar_reporte_router.get("/descargar/excel/{id_sesion}")
def descargar_excel_reporte(
    id_sesion: int, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Descarga el reporte de una sesión de evaluación como archivo Excel usando el generador adecuado.
    """
    reporte_data = obtener_detalle_reporte(id_sesion)
    fecha_str = reporte_data.fecha_reporte.strftime("%Y%m%d")
    filename = f"Evaluaciones_NRC_{reporte_data.nrc}_{fecha_str}.xlsx"

    # Determinar el tipo y código de competencia
    if not reporte_data.evaluaciones:
        raise HTTPException(status_code=404, detail="No hay evaluaciones en la sesión.")

    tipo_competencia = reporte_data.evaluaciones[0].tipo_competencia
    codigo_competencia = getattr(reporte_data.evaluaciones[0], 'codigo_competencia', None)

    temp_path = f"temp_{filename}"
    if tipo_competencia and tipo_competencia.upper() == "GENERICA":
        crear_excel_generica(temp_path, {}, codigo_competencia)
    else:
        crear_excel_especifica(temp_path, {}, codigo_competencia)

    with open(temp_path, "rb") as f:
        file_bytes = f.read()
    os.remove(temp_path)

    return StreamingResponse(
        io.BytesIO(file_bytes),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )

@generar_reporte_router.get("/descargar/excel-zip")
def descargar_zip_excel(
    ids_sesion: str,  # IDs separados por comas
    current_user: dict = Depends(require_any_auth_dep),
):
    """
    Descarga un ZIP con los reportes Excel de múltiples sesiones.
    """
    try:
        ids = [int(x) for x in ids_sesion.split(",") if x.strip().isdigit()]
        if not ids:
            raise HTTPException(
                status_code=400, detail="No se proporcionaron IDs válidos."
            )
    except ValueError:
        raise HTTPException(
            status_code=400, detail="Formato de IDs inválido. Deben ser números separados por comas."
        )

    zip_bytes = generar_zip_excel_sesiones(ids)
    filename = "reportes_excel.zip"

    return StreamingResponse(
        io.BytesIO(zip_bytes),
        media_type="application/zip",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )