import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter
from app.features.generar_reporte.GenerarExel.Clases.Competencia_Generica import Competencia_Generica_3
from openpyxl.styles import PatternFill, Font, Border, Side, Alignment


from app.features.generar_reporte.GenerarExel.Clases.Competencia_Generica import (
    Competencia_Generica_1,
    Competencia_Generica_2,
    Competencia_Generica_3,
    Competencia_Generica_4,
    Competencia_Generica_5,
)

# Diccionario para mapear código a objeto
COMPETENCIAS_GENERICAS = {
    "C.G.1": Competencia_Generica_1,
    "C.G.2": Competencia_Generica_2,
    "C.G.3": Competencia_Generica_3,
    "C.G.4": Competencia_Generica_4,
    "C.G.5": Competencia_Generica_5,
}


def crear_plantilla_excel_por_codigo(nombre_archivo, datos, codigo_competencia):

    competencia_obj = COMPETENCIAS_GENERICAS.get(codigo_competencia)
    if not competencia_obj:
        raise ValueError(f"Código de competencia no válido: {codigo_competencia}")

    """
    Creamos un libro y la hoja activa
    """
    libro_exel = Workbook()
    pagina = libro_exel.active
    pagina.title = competencia_obj.codigo_competencia

    """
    Definimos los estilos que usaremos
    """
    Encabezado = PatternFill(start_color="D9D9D9", end_color="D9D9D9", fill_type="solid")
    Fuente_Titulo = Font(bold=True, size=12)
    Borde_Celda = Border(left=Side(style='thin'),
                    right=Side(style='thin'),
                    top=Side(style='thin'),
                    bottom=Side(style='thin'))
    Alineacion_Centro_Izquierda = Alignment(horizontal='left', vertical='center', wrap_text=True)
    Alineacion_Totalmente_Centrada = Alignment(horizontal='center', vertical='center', wrap_text=True)
    # --- Fuentes ---
    fuente_blanca_negrita = Font(bold=True, color="FFFFFF")
    fuente_negra_negrita = Font(bold=True, color="000000")

    # --- Colores de Fondo (Relleno) ---
    fondo_azul_oscuro = PatternFill(start_color="244062", end_color="244062", fill_type="solid")
    fondo_celeste_claro = PatternFill(start_color="E0F3FC", end_color="E0F3FC", fill_type="solid")
    fondo_azul_medio = PatternFill(start_color="95B3D7", end_color="95B3D7", fill_type="solid")

    """
    Establecemos los anchos de las columnas
    """
    pagina.column_dimensions['A'].width = 20
    pagina.column_dimensions['B'].width = 60
    pagina.column_dimensions['C'].width = 5
    pagina.column_dimensions['D'].width = 5
    pagina.column_dimensions['E'].width = 5
    pagina.column_dimensions['F'].width = 5
    pagina.column_dimensions['G'].width = 5
    pagina.column_dimensions['H'].width = 5
    pagina.column_dimensions['I'].width = 8
    pagina.column_dimensions['J'].width = 8
    pagina.column_dimensions['K'].width = 8
    pagina.column_dimensions['L'].width = 5
    pagina.column_dimensions['M'].width = 5
    pagina.column_dimensions['N'].width = 8
    pagina.column_dimensions['O'].width = 9
    pagina.column_dimensions['P'].width = 8
    pagina.column_dimensions['Q'].width = 10

    """
    Establecemos los alturas de las filas
    """
    pagina.row_dimensions[1].height = 15
    pagina.row_dimensions[2].height = 15
    pagina.row_dimensions[3].height = 60
    pagina.row_dimensions[4].height = 15
    pagina.row_dimensions[5].height = 15
    pagina.row_dimensions[6].height = 15
    pagina.row_dimensions[7].height = 15
    pagina.row_dimensions[8].height = 21
    pagina.row_dimensions[9].height = 21
    pagina.row_dimensions[10].height = 400
    pagina.row_dimensions[11].height = 18
    pagina.row_dimensions[12].height = 18
    pagina.row_dimensions[13].height = 15
    pagina.row_dimensions[14].height = 15
    pagina.row_dimensions[15].height = 15
    pagina.row_dimensions[16].height = 51
    pagina.row_dimensions[17].height = 18
    pagina.row_dimensions[18].height = 18
    pagina.row_dimensions[19].height = 18

    """
    Construimos la tabla
    """

    #Para el nombre del alumno
    pagina.merge_cells('A1:F1')
    pagina['A1'].value = "Nombres y apellidos del estudiante evaluado:"
    pagina.merge_cells('G1:Q1')
    pagina['G1'].value = ""

    #Para la asignatura
    pagina.merge_cells('A2:F2')
    pagina['A2'].value = "Asignatura:"
    pagina.merge_cells('G2:Q2')
    pagina['G2'].value = ""

    #para los datos generales
    pagina.merge_cells('A3:B3')
    pagina['A3'].value = "Ciclo académico:"
    pagina.merge_cells('C3:F3')
    pagina['C3'].value = competencia_obj.ciclo
    pagina.merge_cells('G3:H3')
    pagina['G3'].value = "Fecha:"
    pagina.merge_cells('I3')
    pagina['I3'].value = ""
    pagina.merge_cells('J3:L3')
    pagina['J3'].value = "Hora de inicio:"
    pagina.merge_cells('M3:N3')
    pagina['M3'].value = ""
    pagina.merge_cells('O3')
    pagina['O3'].value = "Hora de término:"
    pagina.merge_cells('P3:Q3')
    pagina['P3'].value = ""

    #Para el nombre del docente
    pagina.merge_cells('A4:F4')
    pagina['A4'].value = "Nombres y apellidos del docente evaluador:"
    pagina.merge_cells('G4:Q4')
    pagina['G4'].value = ""

    #Para los criterios de exclusión
    pagina.merge_cells('A5:F5')
    pagina['A5'].value = "Criterios de exclusión:"
    pagina.merge_cells('G5:Q5')
    pagina['G5'].value = ", ".join(competencia_obj.criterios_exclusion)

    #Para el título principal
    pagina.merge_cells('A6:Q6')
    pagina['A6'].value = "RÚBRICA - INSTRUMENTO PARA LA EVALUACIÓN DE COMPETENCIAS GENERALES DEL PERFIL DE EGRESO"

    #Para el nombre desempeño observado por niveles
    pagina.merge_cells('A7:Q7')
    pagina['A7'].value = "DESEMPEÑOS OBSERVADOS POR NIVELES"

    #Para los encabezados de la tabla
    pagina.merge_cells('A8:A9')
    pagina['A8'].value = "Código Competencia"
    pagina.merge_cells('B8:B9')
    pagina['B8'].value = "Código de criterio de desempeño"
    pagina.merge_cells('C8:F8')
    pagina['C8'].value = "ELEMENTAL"
    pagina.merge_cells('C9:F9')
    pagina['C9'].value = "1"
    pagina.merge_cells('G8:H8')
    pagina['G8'].value = "Rango"
    pagina.merge_cells('G9:H9')
    pagina['G9'].value = "0 - 10"
    pagina.merge_cells('I8:K8')
    pagina['I8'].value = "ACEPTABLE"
    pagina.merge_cells('I9:K9')
    pagina['I9'].value = "2"
    pagina.merge_cells('L8:M8')
    pagina['L8'].value = "Rango"
    pagina.merge_cells('L9:M9')
    pagina['L9'].value = "11 - 15"
    pagina.merge_cells('N8:P8')
    pagina['N8'].value = "DESTACADO"
    pagina.merge_cells('N9:P9')
    pagina['N9'].value = "3"
    pagina.merge_cells('Q8')
    pagina['Q8'].value = "Rango"
    pagina.merge_cells('Q9')
    pagina['Q9'].value = "16 - 20"

    #Para el relleno de los encabezados
    pagina.merge_cells('A10')
    pagina['A10'].value = competencia_obj.descripcion_competencia
    pagina.merge_cells('B10')
    # Concatenar descripciones de criterios
    criterios_descripciones = "\n".join([c['descripcion'] for c in competencia_obj.criterios])
    pagina['B10'].value = criterios_descripciones
    pagina.merge_cells('C10:F10')
    # Tomar el primer criterio y sus niveles
    if competencia_obj.criterios:
        niveles = competencia_obj.criterios[0]['niveles']
        pagina['C10'].value = niveles.get('ELEMENTAL', {}).get('descripcion', "")
        pagina.merge_cells('G10:H10')
        pagina['G10'].value = ""
        pagina.merge_cells('I10:K10')
        pagina['I10'].value = niveles.get('ACEPTABLE', {}).get('descripcion', "")
        pagina.merge_cells('L10:M10')
        pagina['L10'].value = ""
        pagina.merge_cells('N10:P10')
        pagina['N10'].value = niveles.get('DESTACADO', {}).get('descripcion', "")
        pagina.merge_cells('Q10')
        pagina['Q10'].value = ""
    else:
        pagina['C10'].value = ""
        pagina.merge_cells('G10:H10')
        pagina['G10'].value = ""
        pagina.merge_cells('I10:K10')
        pagina['I10'].value = ""
        pagina.merge_cells('L10:M10')
        pagina['L10'].value = ""
        pagina.merge_cells('N10:P10')
        pagina['N10'].value = ""
        pagina.merge_cells('Q10')
        pagina['Q10'].value = ""

    #Para el nivel de logro
    pagina.merge_cells('A11:C11')
    pagina['A11'].value = "Nivel de logro alcanzado"
    pagina.merge_cells('D11:Q11')
    pagina['D11'].value = ""

    #Para los comentarios del docente
    pagina.merge_cells('A12:C12')
    pagina['A12'].value = "Comentarios del docente"
    pagina.merge_cells('D12:Q12')
    pagina['D12'].value = ""

    #para la escala del nivel de logro
    pagina.merge_cells('A13:Q13')
    pagina['A13'].value = "ESCALA PARA VALORAR EL NIVEL DE LOGRO"

    #Para los numeros de los niveles
    pagina.merge_cells('A14:F14')
    pagina['A14'].value = "1"
    pagina.merge_cells('G14:M14')
    pagina['G14'].value = "2"
    pagina.merge_cells('N14:Q14')
    pagina['N14'].value = "3"

    #Para los niveles de logro
    pagina.merge_cells('A15:F15')
    pagina['A15'].value = "ELEMENTAL"
    pagina.merge_cells('G15:M15')
    pagina['G15'].value = "ACEPTABLE"
    pagina.merge_cells('N15:Q15')
    pagina['N15'].value = "DESTACADO"

    #Para el relleno de los niveles de logro
    pagina.merge_cells('A16:F16')
    pagina['A16'].value = competencia_obj.escala_valoracion["ELEMENTAL"]
    pagina.merge_cells('G16:M16')
    pagina['G16'].value = competencia_obj.escala_valoracion["ACEPTABLE"]
    pagina.merge_cells('N16:Q16')
    pagina['N16'].value = competencia_obj.escala_valoracion["DESTACADO"]

    #Para el nivel de dominio
    pagina.merge_cells('A17:Q17')
    pagina['A17'].value = "MEDICIÓN DEL NIVEL DE DOMINIO"

    #Para el rango de nota 
    pagina.merge_cells('A18:D18')
    pagina['A18'].value = "Rango de nota"
    pagina.merge_cells('E18:H18')
    pagina['E18'].value = "0 - 10"
    pagina.merge_cells('I18:M18')
    pagina['I18'].value = "11 - 15"
    pagina.merge_cells('N18:Q18')
    pagina['N18'].value = "16 - 20"

    #Para el nivel de dominio
    pagina.merge_cells('A19:D19')
    pagina['A19'].value = "Nivel de dominio"
    pagina.merge_cells('E19:H19')
    pagina['E19'].value = "ELEMENTAL"
    pagina.merge_cells('I19:M19')
    pagina['I19'].value = "ACEPTABLE"
    pagina.merge_cells('N19:Q19')
    pagina['N19'].value = "DESTACADO"

    for row in pagina.iter_rows(min_row=1, max_row=19, min_col=1, max_col=17):
        for cell in row:
            cell.border = Borde_Celda
            cell.alignment = Alineacion_Centro_Izquierda

    celdas_a_centrar = [
        'A6', 'A7', 'A8', 'B8', 'C8', 'C9', 'G8', 'G9', 'I8', 'I9', 'L8', 'L9', 'N8', 'N9', 'Q8', 'Q9', 'A13',
        'A14','G14','N14','A15','G15','N15','A17','A18','E18','I18','N18','A19','E19','I19','N19'
    ]

    # Aplicamos el estilo totalmente centrado a la lista de celdas
    for coord in celdas_a_centrar:
        pagina[coord].alignment = Alineacion_Totalmente_Centrada

    """
    ======================================================================
    APLICACIÓN DE ESTILOS Y COLORES
    ======================================================================
    """
    
    celdas_azul_oscuro = ['A6','A13']
    for coord in celdas_azul_oscuro:
        celda = pagina[coord]
        celda.fill = fondo_azul_oscuro
        celda.font = fuente_blanca_negrita
        # Para A6 y A13 que son títulos principales, aseguramos la negrita.
        if coord in ['A6', 'A13']:
            celda.font = Font(bold=True, color="FFFFFF", size=12)


    # Esquema 2: Celeste Claro
    celdas_celeste_claro = ['A1', 'A2', 'A3', 'A4', 'A5', 'G3', 'J3', 'O3','A7','G8','G9','L8','L9','Q8','Q9','G10','L10','Q10','A11','C11','A12']
    for coord in celdas_celeste_claro:
        pagina[coord].fill = fondo_celeste_claro

    # Esquema 5: Azul Medio
    celdas_azul_medio = ['A14', 'A15', 'G14', 'G15', 'N14', 'N15']
    for coord in celdas_azul_medio:
        celda = pagina[coord]
        celda.fill = fondo_azul_medio
        celda.font = fuente_negra_negrita

    # Guardar el archivo Excel
    libro_exel.save(nombre_archivo)
    print(f"Excel generado para {codigo_competencia}")

