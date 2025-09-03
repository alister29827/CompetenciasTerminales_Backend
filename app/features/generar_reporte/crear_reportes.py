import os
import io
from datetime import datetime
from typing import List
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from fastapi.responses import StreamingResponse
from app.features.generar_reporte.generar_reporte_schemas import ReporteGeneradoResponse

def crear_excel_editable(reporte_data: ReporteGeneradoResponse) -> io.BytesIO:
    """
    Crea un archivo Excel editable con formato de rúbrica de evaluación
    """
    # Crear un nuevo workbook
    wb = Workbook()
    ws = wb.active
    ws.title = f"Evaluaciones_Clase_{reporte_data.nrc}"
    
    # Configurar estilos
    header_font = Font(bold=True, size=12)
    title_font = Font(bold=True, size=14)
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    header_fill = PatternFill(start_color="D3D3D3", end_color="D3D3D3", fill_type="solid")
    
    # Título principal
    ws.merge_cells('A1:H1')
    ws['A1'] = "RÚBRICA - INSTRUMENTO PARA LA EVALUACIÓN DE COMPETENCIAS GENERALES DEL PERFIL DE EGRESO"
    ws['A1'].font = title_font
    ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    ws['A1'].border = border
    ws['A1'].fill = header_fill
    
    # Información del curso
    row = 3
    ws.merge_cells(f'A{row}:B{row}')
    ws[f'A{row}'] = "Curso:"
    ws[f'C{row}'] = reporte_data.nombre_curso
    ws[f'A{row}'].font = header_font
    ws[f'A{row}'].border = border
    ws[f'C{row}'].border = border
    
    row += 1
    ws.merge_cells(f'A{row}:B{row}')
    ws[f'A{row}'] = "NRC:"
    ws[f'C{row}'] = reporte_data.nrc
    ws[f'A{row}'].font = header_font
    ws[f'A{row}'].border = border
    ws[f'C{row}'].border = border
    
    row += 1
    ws.merge_cells(f'A{row}:B{row}')
    ws[f'A{row}'] = "Fecha de Evaluación:"
    ws[f'C{row}'] = reporte_data.fecha_reporte.strftime("%d/%m/%Y")
    ws[f'A{row}'].font = header_font
    ws[f'A{row}'].border = border
    ws[f'C{row}'].border = border
    
    row += 1
    ws.merge_cells(f'A{row}:B{row}')
    ws[f'A{row}'] = "Total de Evaluaciones:"
    ws[f'C{row}'] = reporte_data.total_evaluaciones
    ws[f'A{row}'].font = header_font
    ws[f'A{row}'].border = border
    ws[f'C{row}'].border = border
    
    # Espacio
    row += 2
    
    # Encabezados de la tabla de evaluaciones
    headers = [
        "ID Evaluación",
        "Estudiante", 
        "Código",
        "Competencia",
        "ID Competencia",
        "Nota",
        "Nivel de Logro",
        "Comentarios"
    ]
    
    # Escribir encabezados
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=row, column=col, value=header)
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
        cell.border = border
        cell.fill = header_fill
    
    row += 1
    
    # Escribir datos de evaluaciones
    for evaluacion in reporte_data.evaluaciones:
        datos = [
            evaluacion.id_evaluacion,
            evaluacion.nombre_estudiante,
            evaluacion.codigo_estudiante,
            evaluacion.nombre_competencia,
            evaluacion.id_competencia,
            evaluacion.nota if evaluacion.nota else "",
            evaluacion.nivel_logro if evaluacion.nivel_logro else "",
            evaluacion.comentario if evaluacion.comentario else ""
        ]
        
        for col, dato in enumerate(datos, 1):
            cell = ws.cell(row=row, column=col, value=dato)
            cell.border = border
            if col == 6:  # Columna de nota
                cell.alignment = Alignment(horizontal='center')
        
        row += 1
    
    # Agregar sección de escala de valoración
    row += 2
    ws.merge_cells(f'A{row}:H{row}')
    ws[f'A{row}'] = "ESCALA PARA VALORAR EL NIVEL DE LOGRO"
    ws[f'A{row}'].font = title_font
    ws[f'A{row}'].alignment = Alignment(horizontal='center')
    ws[f'A{row}'].border = border
    ws[f'A{row}'].fill = header_fill
    
    row += 1
    
    # Escala de valoración
    escala_headers = ["NIVEL", "ELEMENTAL", "ACEPTABLE", "DESTACADO"]
    escala_datos = [
        ["Rango de nota", "0 - 10", "nov-15", "16 - 20"],
        ["Nivel de dominio", "ELEMENTAL", "ACEPTABLE", "DESTACADO"]
    ]
    
    # Escribir encabezados de escala
    for col, header in enumerate(escala_headers, 1):
        cell = ws.cell(row=row, column=col, value=header)
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center')
        cell.border = border
        cell.fill = header_fill
    
    row += 1
    
    # Escribir datos de escala
    for fila_datos in escala_datos:
        for col, dato in enumerate(fila_datos, 1):
            cell = ws.cell(row=row, column=col, value=dato)
            cell.border = border
            cell.alignment = Alignment(horizontal='center')
        row += 1
    
    # Ajustar ancho de columnas
    column_widths = [15, 25, 15, 30, 15, 10, 15, 40]
    for i, width in enumerate(column_widths, 1):
        ws.column_dimensions[chr(64 + i)].width = width
    
    # Guardar en BytesIO
    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    
    return output

def crear_pdf_reporte(reporte_data: ReporteGeneradoResponse) -> io.BytesIO:
    """
    Crea un archivo PDF con el reporte de evaluaciones
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    
    # Estilos
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=14,
        spaceAfter=30,
        alignment=1  # Centrado
    )
    
    header_style = ParagraphStyle(
        'CustomHeader',
        parent=styles['Normal'],
        fontSize=12,
        spaceBefore=10,
        spaceAfter=10
    )
    
    # Título
    title = Paragraph(
        "RÚBRICA - INSTRUMENTO PARA LA EVALUACIÓN DE COMPETENCIAS GENERALES DEL PERFIL DE EGRESO",
        title_style
    )
    elements.append(title)
    
    # Información del curso
    info_data = [
        ["Curso:", reporte_data.nombre_curso],
        ["NRC:", reporte_data.nrc],
        ["Fecha de Evaluación:", reporte_data.fecha_reporte.strftime("%d/%m/%Y")],
        ["Total de Evaluaciones:", str(reporte_data.total_evaluaciones)]
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('BACKGROUND', (1, 0), (1, -1), colors.white),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(info_table)
    elements.append(Spacer(1, 20))
    
    # Tabla de evaluaciones
    data = [["ID", "Estudiante", "Código", "Competencia", "ID Comp", "Nota", "Nivel", "Comentarios"]]
    
    for evaluacion in reporte_data.evaluaciones:
        data.append([
            str(evaluacion.id_evaluacion),
            evaluacion.nombre_estudiante,
            evaluacion.codigo_estudiante,
            evaluacion.nombre_competencia[:30] + "..." if len(evaluacion.nombre_competencia) > 30 else evaluacion.nombre_competencia,
            str(evaluacion.id_competencia),
            str(evaluacion.nota) if evaluacion.nota else "",
            evaluacion.nivel_logro if evaluacion.nivel_logro else "",
            evaluacion.comentario[:20] + "..." if evaluacion.comentario and len(evaluacion.comentario) > 20 else (evaluacion.comentario or "")
        ])
    
    # Crear tabla con anchos específicos
    table = Table(data, colWidths=[0.5*inch, 1.5*inch, 0.8*inch, 2*inch, 0.6*inch, 0.6*inch, 0.8*inch, 1.5*inch])
    
    # Estilo de la tabla
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table)
    elements.append(Spacer(1, 20))
    
    # Escala de valoración
    escala_title = Paragraph("ESCALA PARA VALORAR EL NIVEL DE LOGRO", header_style)
    elements.append(escala_title)
    
    escala_data = [
        ["NIVEL", "ELEMENTAL", "ACEPTABLE", "DESTACADO"],
        ["Rango de nota", "0 - 10", "11 - 15", "16 - 20"],
        ["Nivel de dominio", "ELEMENTAL", "ACEPTABLE", "DESTACADO"]
    ]
    
    escala_table = Table(escala_data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
    escala_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(escala_table)
    
    # Construir PDF
    doc.build(elements)
    buffer.seek(0)
    
    return buffer

def generar_respuesta_archivo(buffer: io.BytesIO, filename: str, media_type: str) -> StreamingResponse:
    """
    Genera una respuesta de streaming para descargar el archivo
    """
    return StreamingResponse(
        io.BytesIO(buffer.read()),
        media_type=media_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )
