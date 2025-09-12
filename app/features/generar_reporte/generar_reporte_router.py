import io
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse

from app.features.auth.decorators import require_any_auth_dep
from app.features.generar_reporte.crear_reportes import (
    crear_excel_editable,
    crear_pdf_reporte,
    generar_respuesta_archivo,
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
    Lista todas las evaluaciones de los estudiantes inscritos en una clase específica
    """
    return listar_evaluaciones_por_clase(id_clase)


@generar_reporte_router.get("/sesiones")
def listar_sesiones_evaluacion(
    id_clase: int = None, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Lista todas las sesiones de evaluación generadas, opcionalmente filtradas por clase
    """
    return obtener_reportes_generados(id_clase)


@generar_reporte_router.get(
    "/sesiones/{id_sesion}", response_model=ReporteGeneradoResponse
)
def obtener_sesion_detalle(
    id_sesion: int, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Obtiene el detalle completo de una sesión de evaluación específica
    """
    return obtener_detalle_reporte(id_sesion)


@generar_reporte_router.post("/generar", response_model=ReporteGeneradoResponse)
def generar_reporte_evaluaciones_endpoint(
    request: GenerarReporteRequest, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Genera un reporte con las evaluaciones seleccionadas de una clase
    """
    return generar_reporte_evaluaciones(request)


@generar_reporte_router.post("/generar-con-archivo")
def generar_reporte_con_archivo(
    request: GenerarReporteRequest,
    formato: str = "excel",  # "excel" o "pdf"
    current_user: dict = Depends(require_any_auth_dep),
):
    """
    Genera un reporte y devuelve directamente el archivo Excel o PDF para descarga
    """
    # Generar el reporte
    reporte_data = generar_reporte_evaluaciones(request)

    # Generar nombre del archivo
    fecha_str = reporte_data.fecha_reporte.strftime("%Y%m%d")

    if formato.lower() == "pdf":
        # Crear PDF
        pdf_buffer = crear_pdf_reporte(reporte_data)
        filename = f"Evaluaciones_NRC_{reporte_data.nrc}_{fecha_str}.pdf"
        return generar_respuesta_archivo(pdf_buffer, filename, "application/pdf")
    else:
        # Crear Excel (por defecto)
        excel_buffer = crear_excel_editable(reporte_data)
        filename = f"Evaluaciones_NRC_{reporte_data.nrc}_{fecha_str}.xlsx"
        return generar_respuesta_archivo(
            excel_buffer,
            filename,
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )


@generar_reporte_router.get("/descargar/excel/{id_sesion}")
def descargar_excel_reporte(
    id_sesion: int, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Descarga el reporte de una sesión de evaluación como archivo Excel editable
    """
    # Obtener los datos del reporte
    reporte_data = obtener_detalle_reporte(id_sesion)

    # Crear el archivo Excel
    excel_buffer = crear_excel_editable(reporte_data)

    # Generar nombre del archivo
    fecha_str = reporte_data.fecha_reporte.strftime("%Y%m%d")
    filename = f"Evaluaciones_NRC_{reporte_data.nrc}_{fecha_str}.xlsx"

    return generar_respuesta_archivo(
        excel_buffer,
        filename,
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


@generar_reporte_router.get("/descargar/pdf/{id_sesion}")
def descargar_pdf_reporte(
    id_sesion: int, current_user: dict = Depends(require_any_auth_dep)
):
    """
    Descarga el reporte de una sesión de evaluación como archivo PDF
    """
    # Obtener los datos del reporte
    reporte_data = obtener_detalle_reporte(id_sesion)

    # Crear el archivo PDF
    pdf_buffer = crear_pdf_reporte(reporte_data)

    # Generar nombre del archivo
    fecha_str = reporte_data.fecha_reporte.strftime("%Y%m%d")
    filename = f"Evaluaciones_NRC_{reporte_data.nrc}_{fecha_str}.pdf"

    return generar_respuesta_archivo(pdf_buffer, filename, "application/pdf")


@generar_reporte_router.get("/descargar/excel-zip")
def descargar_zip_excel(
    ids_sesion: str,  # IDs separados por coma en el query param
    current_user: dict = Depends(require_any_auth_dep),
):
    """
    Descarga un ZIP con los reportes Excel de las sesiones indicadas
    """
    ids = [int(x) for x in ids_sesion.split(",") if x.strip().isdigit()]
    zip_bytes = generar_zip_excel_sesiones(ids)
    filename = "reportes_excel.zip"
    return StreamingResponse(
        io.BytesIO(zip_bytes),
        media_type="application/zip",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )