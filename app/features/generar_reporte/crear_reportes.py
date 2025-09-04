import os
import io
from datetime import datetime
from typing import List
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from app.features.generar_reporte.generar_reporte_schemas import ReporteGeneradoResponse

def crear_excel_editable(reporte_data: ReporteGeneradoResponse) -> io.BytesIO:
    """
    Crea un archivo Excel manteniendo EXACTAMENTE el formato de la rúbrica institucional
    y completando solo los datos específicos del reporte
    """
    try:
        # Ruta al template original
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
        template_path = os.path.join(base_dir, 'p', 'RUBRICA COMPETENCIA GENERICA.xlsx')
        
        print(f"Buscando template en: {template_path}")
        print(f"Template existe: {os.path.exists(template_path)}")
        
        if os.path.exists(template_path):
            # Cargar el template existente manteniendo TODO el formato original
            wb = load_workbook(template_path)
            print(f"Template cargado exitosamente. Hojas disponibles: {wb.sheetnames}")
            
            # Trabajar con la hoja "Matriz CG" si existe, sino usar la activa
            if "Matriz CG" in wb.sheetnames:
                ws_principal = wb["Matriz CG"]
                # Completar datos básicos en la hoja principal también
                _completar_datos_matriz_cg(ws_principal, reporte_data)
                print("Datos completados en hoja Matriz CG")
            else:
                ws_principal = wb.active
                print("Usando hoja activa como principal")
            
            # Trabajar con la hoja "CG3" para completar datos específicos
            if "CG3" in wb.sheetnames:
                ws_cg3 = wb["CG3"]
                print("Completando datos específicos en hoja CG3")
                # SOLO completar los datos específicos SIN MODIFICAR la estructura:
                
                # Completar nombre del estudiante en la celda combinada G2:Q2
                if reporte_data.evaluaciones:
                    primer_estudiante = reporte_data.evaluaciones[0].nombre_estudiante
                    ws_cg3['G2'] = primer_estudiante
                    print(f"Nombre del estudiante completado: {primer_estudiante}")
                
                # Completar asignatura en la celda combinada G3:Q3
                ws_cg3['G3'] = reporte_data.nombre_curso
                print(f"Asignatura completada: {reporte_data.nombre_curso}")
                
                # Completar fecha en la celda I4
                ws_cg3['I4'] = reporte_data.fecha_reporte.strftime("%d/%m/%Y")
                print(f"Fecha completada: {reporte_data.fecha_reporte.strftime('%d/%m/%Y')}")
                
                # Completar docente en G5:Q5 si hay datos
                # Buscar el nombre del docente desde los datos disponibles
                nombre_docente = "Por definir"
                if reporte_data.evaluaciones:
                    # Buscar el primer docente que tenga nombre
                    for eval in reporte_data.evaluaciones:
                        if hasattr(eval, 'nombre_docente') and eval.nombre_docente:
                            nombre_docente = eval.nombre_docente
                            break
                ws_cg3['G5'] = nombre_docente
                print(f"Docente completado: {nombre_docente}")
                
                # Completar el nivel de logro alcanzado en D16:Q16 si hay evaluaciones
                if reporte_data.evaluaciones:
                    # Calcular el nivel predominante y estadísticas
                    niveles = [eval.nivel_logro for eval in reporte_data.evaluaciones if eval.nivel_logro]
                    notas = [eval.nota for eval in reporte_data.evaluaciones if eval.nota is not None]
                    
                    if niveles:
                        # Contar frecuencias de niveles
                        nivel_counts = {}
                        for nivel in niveles:
                            nivel_counts[nivel] = nivel_counts.get(nivel, 0) + 1
                        
                        nivel_predominante = max(nivel_counts, key=nivel_counts.get)
                        promedio_notas = sum(notas) / len(notas) if notas else 0
                        
                        resumen_nivel = f"Nivel predominante: {nivel_predominante} ({nivel_counts[nivel_predominante]} de {len(niveles)} evaluaciones)"
                        if notas:
                            resumen_nivel += f" - Promedio: {promedio_notas:.1f}"
                        
                        ws_cg3['D16'] = resumen_nivel
                        print(f"Nivel de logro completado: {resumen_nivel}")
                
                # Agregar comentarios del docente organizados por nivel de desempeño
                if reporte_data.evaluaciones:
                    # Separar comentarios por rango de notas
                    comentarios_elemental = []
                    comentarios_aceptable = []
                    comentarios_destacado = []
                    
                    for eval in reporte_data.evaluaciones:
                        if eval.comentario and eval.comentario.strip() and eval.nota is not None:
                            # Crear comentario con formato mejorado
                            comentario_formateado = f"• {eval.nombre_estudiante} (Nota: {eval.nota}): {eval.comentario.strip()}"
                            
                            if eval.nota <= 10:  # ELEMENTAL (0-10)
                                comentarios_elemental.append(comentario_formateado)
                            elif eval.nota <= 15:  # ACEPTABLE (11-15)
                                comentarios_aceptable.append(comentario_formateado)
                            else:  # DESTACADO (16-20)
                                comentarios_destacado.append(comentario_formateado)
                    
                    # Colocar comentarios en las celdas correspondientes con formato mejorado
                    if comentarios_elemental:
                        encabezado = f"OBSERVACIONES NIVEL ELEMENTAL ({len(comentarios_elemental)} estudiante(s)):\n"
                        comentarios_texto = encabezado + "\n".join(comentarios_elemental[:3])  # Máximo 3 comentarios
                        ws_cg3['C11'] = comentarios_texto  # Área ELEMENTAL (C11:F15)
                        # Configurar alineación para texto largo
                        ws_cg3['C11'].alignment = Alignment(wrap_text=True, vertical='top', horizontal='left')
                        print(f"Comentarios elemental agregados: {len(comentarios_elemental)}")
                    
                    if comentarios_aceptable:
                        encabezado = f"OBSERVACIONES NIVEL ACEPTABLE ({len(comentarios_aceptable)} estudiante(s)):\n"
                        comentarios_texto = encabezado + "\n".join(comentarios_aceptable[:3])  # Máximo 3 comentarios
                        ws_cg3['I11'] = comentarios_texto  # Área ACEPTABLE (I11:K15)
                        # Configurar alineación para texto largo
                        ws_cg3['I11'].alignment = Alignment(wrap_text=True, vertical='top', horizontal='left')
                        print(f"Comentarios aceptable agregados: {len(comentarios_aceptable)}")
                    
                    if comentarios_destacado:
                        encabezado = f"OBSERVACIONES NIVEL DESTACADO ({len(comentarios_destacado)} estudiante(s)):\n"
                        comentarios_texto = encabezado + "\n".join(comentarios_destacado[:3])  # Máximo 3 comentarios
                        ws_cg3['N11'] = comentarios_texto  # Área DESTACADO (N11:P15)
                        # Configurar alineación para texto largo
                        ws_cg3['N11'].alignment = Alignment(wrap_text=True, vertical='top', horizontal='left')
                        print(f"Comentarios destacado agregados: {len(comentarios_destacado)}")
                
                # Agregar observaciones generales del docente en D17:Q17
                comentarios_generales = []
                competencias_evaluadas = set()
                
                for eval in reporte_data.evaluaciones:
                    if eval.comentario and eval.comentario.strip():
                        comentarios_generales.append(eval.comentario.strip())
                    competencias_evaluadas.add(eval.nombre_competencia)
                
                if comentarios_generales or competencias_evaluadas:
                    observaciones_texto = ""
                    if competencias_evaluadas:
                        observaciones_texto += f"Competencias evaluadas: {', '.join(list(competencias_evaluadas)[:2])}. "
                    if comentarios_generales:
                        observaciones_texto += f"Observaciones principales: {' | '.join(comentarios_generales[:2])}"
                    
                    if observaciones_texto:
                        ws_cg3['D17'] = observaciones_texto[:200] + "..." if len(observaciones_texto) > 200 else observaciones_texto
                        print(f"Observaciones generales agregadas: {len(observaciones_texto)} caracteres")
            
            else:
                print("No se encontró la hoja CG3, usando formato básico")
            
            # Si hay más de 2 hojas, usar una existente para datos detallados
            # Si no, crear una nueva hoja para datos adicionales
            if len(wb.worksheets) >= 3:
                ws_datos = wb.worksheets[2]
                ws_datos.title = "Datos Evaluaciones Detalladas"
            else:
                ws_datos = wb.create_sheet("Datos Evaluaciones Detalladas")
            
            # Limpiar la hoja de datos y configurarla
            ws_datos.delete_rows(1, ws_datos.max_row)
            _agregar_datos_evaluaciones_completos(ws_datos, reporte_data)
            
        else:
            # Si no existe el template, crear estructura básica
            print(f"Template no encontrado en {template_path}, creando estructura básica")
            wb = _crear_excel_basico_completo(reporte_data)
        
        # Guardar en BytesIO
        output = io.BytesIO()
        wb.save(output)
        output.seek(0)
        print("Archivo Excel generado exitosamente")
        
        return output
        
    except Exception as e:
        # Si hay cualquier error, crear un archivo básico funcional
        print(f"Error al procesar template: {str(e)}")
        return _crear_excel_emergencia(reporte_data)

def _completar_datos_matriz_cg(ws, reporte_data):
    """
    Completa los datos en la hoja 'Matriz CG' manteniendo su estructura original
    """
    try:
        print("Completando datos en hoja Matriz CG...")
        
        # Buscar y completar nombre del estudiante
        if reporte_data.evaluaciones:
            primer_estudiante = reporte_data.evaluaciones[0].nombre_estudiante
            print(f"Buscando celda para estudiante: {primer_estudiante}")
            
            # Buscar celdas que contengan texto relacionado con estudiante
            for row in range(1, min(15, ws.max_row + 1)):
                for col in range(1, min(25, ws.max_column + 1)):
                    cell = ws.cell(row=row, column=col)
                    if cell.value and isinstance(cell.value, str):
                        valor_lower = cell.value.lower()
                        if any(palabra in valor_lower for palabra in ["estudiante", "alumno", "nombres", "apellidos"]):
                            print(f"Encontrada celda estudiante en {cell.coordinate}: {cell.value}")
                            # Buscar la celda de datos adyacente (generalmente a la derecha)
                            for offset in range(1, 8):
                                target_cell = ws.cell(row=row, column=col + offset)
                                if target_cell.value is None or (isinstance(target_cell.value, str) and len(target_cell.value.strip()) == 0):
                                    target_cell.value = primer_estudiante
                                    print(f"Estudiante completado en {target_cell.coordinate}")
                                    break
                            break
        
        # Buscar y completar nombre del curso/asignatura
        print(f"Buscando celda para curso: {reporte_data.nombre_curso}")
        for row in range(1, min(15, ws.max_row + 1)):
            for col in range(1, min(25, ws.max_column + 1)):
                cell = ws.cell(row=row, column=col)
                if cell.value and isinstance(cell.value, str):
                    valor_lower = cell.value.lower()
                    if any(palabra in valor_lower for palabra in ["asignatura", "curso", "materia", "subject"]):
                        print(f"Encontrada celda curso en {cell.coordinate}: {cell.value}")
                        # Buscar la celda de datos adyacente
                        for offset in range(1, 8):
                            target_cell = ws.cell(row=row, column=col + offset)
                            if target_cell.value is None or (isinstance(target_cell.value, str) and len(target_cell.value.strip()) == 0):
                                target_cell.value = reporte_data.nombre_curso
                                print(f"Curso completado en {target_cell.coordinate}")
                                break
                        break
        
        # Buscar y completar fecha
        fecha_formateada = reporte_data.fecha_reporte.strftime("%d/%m/%Y")
        print(f"Buscando celda para fecha: {fecha_formateada}")
        for row in range(1, min(15, ws.max_row + 1)):
            for col in range(1, min(25, ws.max_column + 1)):
                cell = ws.cell(row=row, column=col)
                if cell.value and isinstance(cell.value, str):
                    valor_lower = cell.value.lower()
                    if "fecha" in valor_lower:
                        print(f"Encontrada celda fecha en {cell.coordinate}: {cell.value}")
                        # Buscar la celda de datos adyacente
                        for offset in range(1, 8):
                            target_cell = ws.cell(row=row, column=col + offset)
                            if target_cell.value is None or (isinstance(target_cell.value, str) and len(target_cell.value.strip()) == 0):
                                target_cell.value = fecha_formateada
                                print(f"Fecha completada en {target_cell.coordinate}")
                                break
                        break
        
        # Buscar y completar docente
        nombre_docente = "Por definir"
        if reporte_data.evaluaciones:
            # Buscar el primer docente que tenga nombre
            for eval in reporte_data.evaluaciones:
                if hasattr(eval, 'nombre_docente') and eval.nombre_docente:
                    nombre_docente = eval.nombre_docente
                    break
        
        print(f"Buscando celda para docente: {nombre_docente}")
        for row in range(1, min(15, ws.max_row + 1)):
            for col in range(1, min(25, ws.max_column + 1)):
                cell = ws.cell(row=row, column=col)
                if cell.value and isinstance(cell.value, str):
                    valor_lower = cell.value.lower()
                    if any(palabra in valor_lower for palabra in ["docente", "profesor", "evaluador", "instructor"]):
                        print(f"Encontrada celda docente en {cell.coordinate}: {cell.value}")
                        # Buscar la celda de datos adyacente
                        for offset in range(1, 8):
                            target_cell = ws.cell(row=row, column=col + offset)
                            if target_cell.value is None or (isinstance(target_cell.value, str) and len(target_cell.value.strip()) == 0):
                                target_cell.value = nombre_docente
                                print(f"Docente completado en {target_cell.coordinate}")
                                break
                        break
        
        # Completar información estadística si hay evaluaciones
        if reporte_data.evaluaciones:
            # Calcular estadísticas
            notas = [eval.nota for eval in reporte_data.evaluaciones if eval.nota is not None]
            niveles = [eval.nivel_logro for eval in reporte_data.evaluaciones if eval.nivel_logro]
            
            if notas:
                promedio = sum(notas) / len(notas)
                print(f"Estadísticas calculadas - Promedio: {promedio:.1f}, Total evaluaciones: {len(notas)}")
                
                # Buscar lugar para colocar estadísticas
                for row in range(1, min(20, ws.max_row + 1)):
                    for col in range(1, min(25, ws.max_column + 1)):
                        cell = ws.cell(row=row, column=col)
                        if cell.value and isinstance(cell.value, str):
                            if any(palabra in cell.value.lower() for palabra in ["total", "promedio", "estadistica", "resumen"]):
                                print(f"Encontrada celda estadísticas en {cell.coordinate}")
                                # Colocar resumen estadístico
                                for offset in range(1, 8):
                                    target_cell = ws.cell(row=row, column=col + offset)
                                    if target_cell.value is None:
                                        resumen = f"Total: {len(notas)} evaluaciones, Promedio: {promedio:.1f}"
                                        target_cell.value = resumen
                                        print(f"Estadísticas completadas: {resumen}")
                                        break
                                break
        
        print("Completado el llenado de datos en Matriz CG")
                    
    except Exception as e:
        # Si hay algún error, continuar sin completar esta hoja
        print(f"Error al completar Matriz CG: {str(e)}")
        pass

def _agregar_datos_evaluaciones_completos(ws, reporte_data):
    """
    Agrega los datos completos de evaluaciones en una hoja separada
    manteniendo un formato profesional y detallado
    """
    # Título principal
    ws['A1'] = "DATOS DETALLADOS DE EVALUACIONES REGISTRADAS"
    ws['A1'].font = Font(bold=True, size=16, color="FFFFFF")
    ws['A1'].fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    ws.merge_cells('A1:J1')
    
    # Información del reporte
    ws['A3'] = "INFORMACIÓN DEL REPORTE"
    ws['A3'].font = Font(bold=True, size=12, color="FFFFFF")
    ws['A3'].fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
    ws.merge_cells('A3:D3')
    
    info_data = [
        ["Curso:", reporte_data.nombre_curso],
        ["NRC:", reporte_data.nrc],
        ["Fecha del reporte:", reporte_data.fecha_reporte.strftime('%d/%m/%Y')],
        ["Total de evaluaciones:", reporte_data.total_evaluaciones],
        ["Competencias evaluadas:", len(set(eval.nombre_competencia for eval in reporte_data.evaluaciones))]
    ]
    
    # Información del reporte
    row = 4
    for label, value in info_data:
        ws.cell(row=row, column=1, value=label).font = Font(bold=True)
        ws.cell(row=row, column=2, value=str(value))
        row += 1
    
    # Título de la tabla de evaluaciones
    ws[f'A{row+1}'] = "EVALUACIONES REGISTRADAS"
    ws[f'A{row+1}'].font = Font(bold=True, size=12, color="FFFFFF")
    ws[f'A{row+1}'].fill = PatternFill(start_color="E7E6E6", end_color="E7E6E6", fill_type="solid")
    ws.merge_cells(f'A{row+1}:J{row+1}')
    
    # Encabezados de la tabla
    row += 2
    headers = [
        "ID Evaluación", "Estudiante", "Código Estudiante", 
        "Competencia Evaluada", "ID Competencia", "Nota Obtenida", 
        "Nivel de Logro", "Fecha Evaluación", "Docente", "Comentarios"
    ]
    
    for col, header in enumerate(headers, 1):
        celda = ws.cell(row=row, column=col)
        celda.value = header
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        celda.alignment = Alignment(horizontal='center', vertical='center')
        celda.border = Border(
            left=Side(style='thin'), right=Side(style='thin'),
            top=Side(style='thin'), bottom=Side(style='thin')
        )
    
    # Datos de evaluaciones
    row += 1
    for evaluacion in reporte_data.evaluaciones:
        datos = [
            evaluacion.id_evaluacion,
            evaluacion.nombre_estudiante,
            evaluacion.codigo_estudiante,
            evaluacion.nombre_competencia,
            evaluacion.id_competencia,
            evaluacion.nota if evaluacion.nota else "N/A",
            evaluacion.nivel_logro if evaluacion.nivel_logro else "N/A",
            evaluacion.fecha_evaluacion.strftime('%d/%m/%Y') if hasattr(evaluacion, 'fecha_evaluacion') and evaluacion.fecha_evaluacion else "N/A",
            evaluacion.nombre_docente if evaluacion.nombre_docente else 'N/A',
            evaluacion.comentario if evaluacion.comentario else "Sin comentarios"
        ]
        
        for col, dato in enumerate(datos, 1):
            celda = ws.cell(row=row, column=col)
            celda.value = dato
            celda.border = Border(
                left=Side(style='thin'), right=Side(style='thin'),
                top=Side(style='thin'), bottom=Side(style='thin')
            )
            celda.alignment = Alignment(horizontal='left', vertical='top', wrap_text=True)
            
            # Colorear filas alternadas
            if row % 2 == 0:
                celda.fill = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")
        row += 1
    
    # Resumen estadístico
    ws[f'A{row+2}'] = "RESUMEN ESTADÍSTICO"
    ws[f'A{row+2}'].font = Font(bold=True, size=12, color="FFFFFF")
    ws[f'A{row+2}'].fill = PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid")
    ws.merge_cells(f'A{row+2}:D{row+2}')
    
    # Calcular estadísticas
    notas = [eval.nota for eval in reporte_data.evaluaciones if eval.nota is not None]
    niveles = [eval.nivel_logro for eval in reporte_data.evaluaciones if eval.nivel_logro]
    
    stats_row = row + 3
    if notas:
        ws[f'A{stats_row}'] = f"Promedio de notas: {sum(notas)/len(notas):.2f}"
        ws[f'A{stats_row+1}'] = f"Nota máxima: {max(notas)}"
        ws[f'A{stats_row+2}'] = f"Nota mínima: {min(notas)}"
    
    if niveles:
        nivel_counts = {}
        for nivel in niveles:
            nivel_counts[nivel] = nivel_counts.get(nivel, 0) + 1
        
        ws[f'A{stats_row+4}'] = "Distribución de niveles:"
        for i, (nivel, count) in enumerate(nivel_counts.items()):
            ws[f'A{stats_row+5+i}'] = f"  • {nivel}: {count} evaluaciones"
    
    # Ajustar ancho de columnas
    column_widths = [12, 25, 15, 35, 12, 12, 15, 12, 20, 50]
    for i, width in enumerate(column_widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = width

def _agregar_datos_evaluaciones(ws, reporte_data):
    """
    Agrega los datos de evaluaciones en una hoja separada
    """
    # Título
    ws['A1'] = "DATOS DE EVALUACIONES REGISTRADAS"
    ws['A1'].font = Font(bold=True, size=14)
    ws.merge_cells('A1:H1')
    
    # Información del reporte
    ws['A3'] = f"Curso: {reporte_data.nombre_curso}"
    ws['A4'] = f"NRC: {reporte_data.nrc}"
    ws['A5'] = f"Fecha: {reporte_data.fecha_reporte.strftime('%d/%m/%Y')}"
    ws['A6'] = f"Total evaluaciones: {reporte_data.total_evaluaciones}"
    
    # Encabezados de la tabla
    row = 8
    headers = ["ID Evaluación", "Estudiante", "Código", "Competencia", "ID Competencia", "Nota", "Nivel de Logro", "Comentarios"]
    
    for col, header in enumerate(headers, 1):
        celda = ws.cell(row=row, column=col)
        celda.value = header
        celda.font = Font(bold=True)
        celda.fill = PatternFill(start_color="CCE5FF", end_color="CCE5FF", fill_type="solid")
        celda.border = Border(
            left=Side(style='thin'), right=Side(style='thin'),
            top=Side(style='thin'), bottom=Side(style='thin')
        )
    
    # Datos de evaluaciones
    row += 1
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
            celda = ws.cell(row=row, column=col)
            celda.value = dato
            celda.border = Border(
                left=Side(style='thin'), right=Side(style='thin'),
                top=Side(style='thin'), bottom=Side(style='thin')
            )
        row += 1
    
    # Ajustar ancho de columnas
    ws.column_dimensions['A'].width = 12
    ws.column_dimensions['B'].width = 25
    ws.column_dimensions['C'].width = 12
    ws.column_dimensions['D'].width = 30
    ws.column_dimensions['E'].width = 12
    ws.column_dimensions['F'].width = 8
    ws.column_dimensions['G'].width = 15
    ws.column_dimensions['H'].width = 40

def _crear_excel_basico_completo(reporte_data):
    """
    Crea la estructura completa de la rúbrica cuando no hay template
    """
    wb = Workbook()
    ws = wb.active
    ws.title = "Matriz CG"
    
    # Recrear la estructura básica de la rúbrica
    # Fila 2: Estudiante
    ws['A2'] = "Nombres y apellidos del estudiante evaluado:"
    ws.merge_cells('A2:F2')
    if reporte_data.evaluaciones:
        ws['G2'] = reporte_data.evaluaciones[0].nombre_estudiante
    ws.merge_cells('G2:Q2')
    
    # Fila 3: Asignatura
    ws['A3'] = "Asignatura:"
    ws.merge_cells('A3:F3')
    ws['G3'] = reporte_data.nombre_curso
    ws.merge_cells('G3:Q3')
    
    # Fila 4: Fecha y otros datos
    ws['A4'] = "Ciclo académico:"
    ws['C4'] = "IX"
    ws['G4'] = "Fecha:"
    ws['I4'] = reporte_data.fecha_reporte.strftime("%d/%m/%Y")
    
    # Fila 7: Título principal
    ws['A7'] = "RÚBRICA - INSTRUMENTO PARA LA EVALUACIÓN DE COMPETENCIAS GENERALES DEL PERFIL DE EGRESO"
    ws.merge_cells('A7:Q7')
    
    # Agregar los datos en una segunda hoja
    ws_datos = wb.create_sheet("Datos Evaluaciones")
    _agregar_datos_evaluaciones(ws_datos, reporte_data)
    
    return wb

def _crear_excel_emergencia(reporte_data):
    """
    Crea un archivo Excel mínimo en caso de emergencia
    """
    wb = Workbook()
    ws = wb.active
    ws.title = f"Evaluaciones_NRC_{reporte_data.nrc}"
    
    # Información básica
    ws['A1'] = "REPORTE DE EVALUACIONES"
    ws['A2'] = f"Curso: {reporte_data.nombre_curso}"
    ws['A3'] = f"NRC: {reporte_data.nrc}"
    ws['A4'] = f"Fecha: {reporte_data.fecha_reporte.strftime('%d/%m/%Y')}"
    
    # Encabezados
    headers = ["ID", "Estudiante", "Código", "Competencia", "Nota", "Nivel", "Comentarios"]
    for col, header in enumerate(headers, 1):
        ws.cell(row=6, column=col, value=header)
    
    # Datos
    for row, eval in enumerate(reporte_data.evaluaciones, 7):
        ws.cell(row=row, column=1, value=eval.id_evaluacion)
        ws.cell(row=row, column=2, value=eval.nombre_estudiante)
        ws.cell(row=row, column=3, value=eval.codigo_estudiante)
        ws.cell(row=row, column=4, value=eval.nombre_competencia)
        ws.cell(row=row, column=5, value=eval.nota)
        ws.cell(row=row, column=6, value=eval.nivel_logro)
        ws.cell(row=row, column=7, value=eval.comentario)
    
    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    return output

def crear_pdf_reporte(reporte_data: ReporteGeneradoResponse) -> io.BytesIO:
    """
    Crea un archivo PDF con el reporte de evaluaciones manteniendo el formato institucional
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=0.5*inch)
    elements = []
    
    # Estilos
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=14,
        spaceAfter=20,
        alignment=1,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=10,
        alignment=1,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6,
        fontName='Helvetica'
    )
    
    # Título principal
    title = Paragraph("RÚBRICA - INSTRUMENTO PARA LA EVALUACIÓN DE COMPETENCIAS GENERALES DEL PERFIL DE EGRESO", title_style)
    elements.append(title)
    
    subtitle = Paragraph("DESEMPEÑOS OBSERVADOS POR NIVELES", subtitle_style)
    elements.append(subtitle)
    elements.append(Spacer(1, 20))
    
    # Información del reporte
    info_data = [
        ["Curso:", reporte_data.nombre_curso],
        ["NRC:", reporte_data.nrc],
        ["Fecha:", reporte_data.fecha_reporte.strftime("%d/%m/%Y")],
        ["Total evaluaciones:", str(reporte_data.total_evaluaciones)]
    ]
    
    if reporte_data.evaluaciones:
        info_data.insert(0, ["Estudiante:", reporte_data.evaluaciones[0].nombre_estudiante])
    
    info_table = Table(info_data, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    
    elements.append(info_table)
    elements.append(Spacer(1, 20))
    
    # Escala de valoración
    elements.append(Paragraph("ESCALA PARA VALORAR EL NIVEL DE LOGRO", subtitle_style))
    
    escala_data = [
        ["NIVEL", "ELEMENTAL", "ACEPTABLE", "DESTACADO"],
        ["Rango de nota", "0 - 10", "11 - 15", "16 - 20"],
        ["Nivel de dominio", "ELEMENTAL", "ACEPTABLE", "DESTACADO"]
    ]
    
    escala_table = Table(escala_data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
    escala_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    
    elements.append(escala_table)
    elements.append(Spacer(1, 20))
    
    # Tabla de evaluaciones
    if reporte_data.evaluaciones:
        elements.append(Paragraph("EVALUACIONES REGISTRADAS", subtitle_style))
        
        eval_headers = ["Estudiante", "Competencia", "Nota", "Nivel", "Comentarios"]
        eval_data = [eval_headers]
        
        for evaluacion in reporte_data.evaluaciones:
            fila = [
                evaluacion.nombre_estudiante,
                evaluacion.nombre_competencia[:30] + "..." if len(evaluacion.nombre_competencia) > 30 else evaluacion.nombre_competencia,
                str(evaluacion.nota) if evaluacion.nota else "",
                evaluacion.nivel_logro if evaluacion.nivel_logro else "",
                evaluacion.comentario[:50] + "..." if evaluacion.comentario and len(evaluacion.comentario) > 50 else (evaluacion.comentario or "")
            ]
            eval_data.append(fila)
        
        eval_table = Table(eval_data, colWidths=[1.5*inch, 2*inch, 0.8*inch, 1*inch, 1.7*inch])
        eval_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        
        elements.append(eval_table)
    
    # Construir el PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer

def generar_respuesta_archivo(buffer: io.BytesIO, filename: str, media_type: str):
    """
    Genera una respuesta de streaming para descargar archivos
    """
    try:
        # Importar aquí para evitar problemas de circular import
        from fastapi.responses import StreamingResponse
        
        buffer.seek(0)
        
        def iter_file():
            yield buffer.read()
        
        return StreamingResponse(
            iter_file(),
            media_type=media_type,
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
    except ImportError:
        # Si FastAPI no está disponible, retornar el buffer directamente
        return buffer
