import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter
from app.features.generar_reporte.GenerarExel.Clases.Competencia_Especifica import Competencia_Especifica_1


from app.features.generar_reporte.GenerarExel.Clases.Competencia_Especifica import (
    Competencia_Especifica_1,
    Competencia_Especifica_2,
    Competencia_Especifica_3,
    Competencia_Especifica_4,
    Competencia_Especifica_5,
)

# Diccionario para mapear código a objeto
COMPETENCIAS_ESPECIFICAS = {
    "C.E.1": Competencia_Especifica_1,
    "C.E.2": Competencia_Especifica_2,
    "C.E.3": Competencia_Especifica_3,
    "C.E.4": Competencia_Especifica_4,
    "C.E.5": Competencia_Especifica_5,
}


def crear_plantilla_excel_por_codigo(nombre_archivo, datos, codigo_competencia):

    competencia_obj = COMPETENCIAS_ESPECIFICAS.get(codigo_competencia)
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
    from openpyxl.styles import Border, Side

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
    fuente_roja_negrita = Font(bold=True, color="FF0000")

    # --- Colores de Fondo (Relleno) ---
    fondo_azul_oscuro = PatternFill(start_color="244062", end_color="244062", fill_type="solid")
    fondo_celeste_claro = PatternFill(start_color="E0F3FC", end_color="E0F3FC", fill_type="solid")
    fondo_azul_medio = PatternFill(start_color="95B3D7", end_color="95B3D7", fill_type="solid")
    fondo_amarillo_claro = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
    fondo_verde_claro = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
    fondo_beige = PatternFill(start_color="AAD8E4", end_color="AAD8E4", fill_type="solid")
            
    """
    Establecemos los anchos de las columnas
    """

    pagina.column_dimensions['A'].width = 20
    pagina.column_dimensions['B'].width = 60
    pagina.column_dimensions['C'].width = 10
    pagina.column_dimensions['D'].width = 10
    pagina.column_dimensions['E'].width = 10
    pagina.column_dimensions['F'].width = 5
    pagina.column_dimensions['G'].width = 5
    pagina.column_dimensions['H'].width = 5
    pagina.column_dimensions['I'].width = 12
    pagina.column_dimensions['J'].width = 12
    pagina.column_dimensions['K'].width = 12
    pagina.column_dimensions['L'].width = 5
    pagina.column_dimensions['M'].width = 5
    pagina.column_dimensions['N'].width = 12
    pagina.column_dimensions['O'].width = 12
    pagina.column_dimensions['P'].width = 12
    pagina.column_dimensions['Q'].width = 10

        # Alturas de filas desplazadas
    pagina.row_dimensions[1].height = 15
    pagina.row_dimensions[2].height = 15
    pagina.row_dimensions[3].height = 15
    pagina.row_dimensions[4].height = 15
    pagina.row_dimensions[5].height = 15
    pagina.row_dimensions[6].height = 15
    pagina.row_dimensions[7].height = 15
    pagina.row_dimensions[8].height = 15
    pagina.row_dimensions[9].height = 15
    pagina.row_dimensions[10].height = 40
    pagina.row_dimensions[11].height = 21
    pagina.row_dimensions[12].height = 21
    pagina.row_dimensions[13].height = 240
    pagina.row_dimensions[14].height = 240
    pagina.row_dimensions[15].height = 18
    pagina.row_dimensions[16].height = 15
    pagina.row_dimensions[17].height = 15
    pagina.row_dimensions[18].height = 15
    pagina.row_dimensions[19].height = 18
    pagina.row_dimensions[20].height = 15
    pagina.row_dimensions[21].height = 18
    pagina.row_dimensions[22].height = 50
    pagina.row_dimensions[23].height = 15
    pagina.row_dimensions[24].height = 15
    pagina.row_dimensions[25].height = 15

        # Merge cells desplazados
    pagina.merge_cells('A2:Q2')
    pagina['A2'].value = "INSTRUMENTO DE VERIFICACIÓN DEL LOGRO DE LAS COMPETENCIAS ESPECÍFICAS DEL PERFIL DEL EGRESO "
    pagina.merge_cells('A3:Q3')
    pagina['A3'].value = "PROGRAMA DE ESTUDIO"
    pagina.merge_cells('A4:F4')
    pagina['A4'].value = "Nombres y apellidos del estudiante evaluado: "
    pagina.merge_cells('G4:Q4')
    pagina['G4'].value = f"Nombres y apellidos del estudiante evaluado: {datos.get('')}"
    pagina.merge_cells('A5:F5')
    pagina['A5'].value = "Asignatura: "
    pagina.merge_cells('G5:Q5')
    pagina['G5'].value = competencia_obj.asignatura
    pagina.merge_cells('A6:F6')
    pagina['A6'].value = "Ciclo académico: "
    pagina.merge_cells('G6:Q6')
    pagina['G6'].value = competencia_obj.ciclo
    pagina.merge_cells('A7:F7')
    pagina['A7'].value = "Nombres y apellidos del docente evaluador: "
    pagina.merge_cells('G7:Q7')
    pagina['G7'].value = ""
    pagina.merge_cells('A8:F8')
    pagina['A8'].value = "Criterios de exclusión: "
    pagina.merge_cells('G8:Q8')
    pagina['G8'].value = "\n".join(competencia_obj.criterios_exclusion)
    pagina.merge_cells('A9:Q9')
    pagina['A9'].value = "RÚBRICA - INSTRUMENTO PARA LA EVALUACIÓN DE COMPETENCIAS ESPECÍFICAS DEL PERFIL DE EGRESO "
    pagina.merge_cells('A10:B10')
    pagina['A10'].value = "COMPETENCIA/CRITERIO DE DESEMPEÑO"
    pagina.merge_cells('C10:Q10')
    pagina['C10'].value = "DESEMPEÑOS OBSERVADOS POR NIVELES"
    pagina.merge_cells('A11:A12')
    pagina['A11'].value = "COMPETENCIA DEL PERFIL DE EGRESO"
    pagina.merge_cells('B11:B12')
    pagina['B11'].value = "CRITERIOS DE DESEMPEÑO"
    pagina.merge_cells('C11:F11')
    pagina['C11'].value = "ELEMENTAL"
    pagina.merge_cells('C12:F12')
    pagina['C12'].value = "1"
    pagina.merge_cells('G11:H11')
    pagina['G11'].value = "Rango"
    pagina.merge_cells('G12:H12')
    pagina['G12'].value = "0 - 10"
    pagina.merge_cells('I11:K11')
    pagina['I11'].value = "ACEPTABLE"
    pagina.merge_cells('I12:K12')
    pagina['I12'].value = "2"
    pagina.merge_cells('L11:M11')
    pagina['L11'].value = "Rango"
    pagina.merge_cells('L12:M12')
    pagina['L12'].value = "11 - 15"
    pagina.merge_cells('N11:P11')
    pagina['N11'].value = "DESTACADO"
    pagina.merge_cells('N12:P12')
    pagina['N12'].value = "3"
    pagina.merge_cells('Q11')
    pagina['Q11'].value = "Rango"
    pagina.merge_cells('Q12')
    pagina['Q12'].value = "16 - 20"
    pagina.merge_cells('A13:A14')
    pagina['A13'].value = competencia_obj.descripcion_competencia
    pagina.merge_cells('B13')
    criterio_cd1 = competencia_obj.criterios[0]
    pagina['B13'].value = criterio_cd1['descripcion']
    pagina.merge_cells('B14')
    criterio_cd2 = competencia_obj.criterios[1]
    pagina['B14'].value = criterio_cd2['descripcion']
    pagina.merge_cells('C13:F13')
    criterio_cd1 = competencia_obj.criterios[0]
    descripcion_elemental = criterio_cd1['niveles']['ELEMENTAL']['descripcion']
    pagina['C13'].value = descripcion_elemental
    pagina.merge_cells('G13:H13')
    pagina['G13'].value = ""
    pagina.merge_cells('I13:K13')
    criterio_cd2 = competencia_obj.criterios[0]
    descripcion_elemental = criterio_cd2['niveles']['ELEMENTAL']['descripcion']
    pagina['I13'].value = descripcion_elemental
    pagina.merge_cells('L13:M13')
    pagina['G14'].value = ""
    pagina.merge_cells('N13:P13')
    criterio_cd3 = competencia_obj.criterios[0]
    descripcion_elemental = criterio_cd3['niveles']['ELEMENTAL']['descripcion']
    pagina['N13'].value = descripcion_elemental
    pagina.merge_cells('Q13')
    pagina.merge_cells('C14:F14')
    criterio_cd1 = competencia_obj.criterios[1]
    descripcion_elemental = criterio_cd1['niveles']['ELEMENTAL']['descripcion']
    pagina['C14'].value = descripcion_elemental
    pagina.merge_cells('G14:H14')
    pagina['G14'].value = ""
    pagina.merge_cells('I14:K14')
    criterio_cd2 = competencia_obj.criterios[1]
    descripcion_elemental = criterio_cd2['niveles']['ELEMENTAL']['descripcion']
    pagina['I14'].value = descripcion_elemental
    pagina.merge_cells('L14:M14')
    pagina['L14'].value = ""
    pagina.merge_cells('N14:P14')
    criterio_cd3 = competencia_obj.criterios[1]
    descripcion_elemental = criterio_cd3['niveles']['ELEMENTAL']['descripcion']
    pagina['N14'].value = descripcion_elemental
    pagina.merge_cells('A15:B15')
    pagina['A15'].value = "Promedio"
    pagina.merge_cells('C15:F15')
    pagina['C15'].value = ""
    pagina.merge_cells('G15:H15')
    pagina['G15'].value = ""
    pagina.merge_cells('I15:K15')
    pagina['I15'].value = ""
    pagina.merge_cells('L15:M15')
    pagina['L15'].value = ""
    pagina.merge_cells('N15:P15')
    pagina['N15'].value = ""
    pagina.merge_cells('Q15')
    pagina['Q15'].value = ""
    pagina.merge_cells('A16:F16')
    pagina['A16'].value = "Promedio general de nivel de logro de la " + competencia_obj.codigo_competencia
    pagina.merge_cells('G16:Q16')
    pagina['G16'].value = ""
    pagina.merge_cells('A17:B17')
    pagina['A17'].value = "Nivel de logro alcanzado: "
    pagina.merge_cells('C17:Q17')
    pagina['C17'].value = ""
    pagina.merge_cells('A18:B18')
    pagina['A18'].value = "Comentarios del docente: "
    pagina.merge_cells('C18:Q18')
    pagina['C18'].value = ""
    pagina.merge_cells('A19:Q19')
    pagina['A19'].value = "ESCALA PARA VALORAR EL NIVEL DE LOGRO"
    pagina.merge_cells('A20:B20')
    pagina['A20'].value = "1"
    pagina.merge_cells('C20:K20')
    pagina['C20'].value = "2"
    pagina.merge_cells('L20:Q20')
    pagina['L20'].value = "3"
    pagina.merge_cells('A21:B21')
    pagina['A21'].value = "ELEMENTAL"
    pagina.merge_cells('C21:K21')
    pagina['C21'].value = "ACEPTABLE"
    pagina.merge_cells('L21:Q21')
    pagina['L21'].value = "DESTACADO"
    pagina.merge_cells('A22:B22')
    pagina['A22'].value = competencia_obj.escala_valoracion["ELEMENTAL"]
    pagina.merge_cells('C22:K22')
    pagina['C22'].value = competencia_obj.escala_valoracion["ACEPTABLE"]
    pagina.merge_cells('L22:Q22')
    pagina['L22'].value = competencia_obj.escala_valoracion["DESTACADO"]
    pagina.merge_cells('A23:Q23')
    pagina['A23'].value = "MEDICIÓN DEL NIVEL DE DOMINIO"
    pagina.merge_cells('A24:B24')
    pagina['A24'].value = "Rango de nota: "
    pagina.merge_cells('C24:H24')
    pagina['C24'].value = "0 - 10"
    pagina.merge_cells('I24:M24')
    pagina['I24'].value = "11 - 15"
    pagina.merge_cells('N24:Q24')
    pagina['N24'].value = "16 - 20"
    pagina.merge_cells('A25:B25')
    pagina['A25'].value = "Nivel de dominio: "
    pagina.merge_cells('C25:H25')
    pagina['C25'].value = "ACEPTABLE"
    pagina.merge_cells('I25:M25')
    pagina['I25'].value = "DESTACADO"
    pagina.merge_cells('N25:Q25')
    pagina['N25'].value = "EXCELENTE"

    for row in pagina.iter_rows(min_row=2, max_row=25, min_col=1, max_col=17):
        for cell in row:
            cell.border = Borde_Celda
            cell.alignment = Alineacion_Centro_Izquierda

    celdas_a_centrar = [
        'A2', 'A3', 'A9', 'A10','C10','A11','A15','B11','C11','C12','G11','G12','I11','I12','L11','L12','N11','N12','Q11','Q12','A19','A20',
        'C20','L20','A21','C21','L21','A23','A24','C24','I24','N24','A25','C25','I25','N25'
    ]

    # Aplicamos el estilo totalmente centrado a la lista de celdas
    for coord in celdas_a_centrar:
        pagina[coord].alignment = Alineacion_Totalmente_Centrada



    """
    ======================================================================
    APLICACIÓN DE ESTILOS Y COLORES
    ======================================================================
    """
    celdas_color_rojo = ['A2']
    for coord in celdas_color_rojo:
        celda = pagina[coord]
        celda.font = fuente_roja_negrita
    
    celdas_amarillo_claro = ['A10','A11','B11','A13','B13','B14']
    for coord in celdas_amarillo_claro: 
        celda = pagina[coord]
        celda.fill = fondo_amarillo_claro

    celdas_azul_oscuro = ['A3','A9','A19']
    for coord in celdas_azul_oscuro:
        celda = pagina[coord]
        celda.fill = fondo_azul_oscuro
        celda.font = fuente_blanca_negrita
        # Para A3, A9 Y A19 que son títulos principales, aseguramos la negrita.
        if coord in ['A3', 'A9','A19']:
            celda.font = Font(bold=True, color="FFFFFF", size=12)

    celdas_verde_claro = ['A15','A16','C15','I15','N15']
    for coord in celdas_verde_claro:
        celda = pagina[coord]
        celda.fill = fondo_verde_claro

    celdas_beige = ['A17','A18']
    for coord in celdas_beige:
        celda = pagina[coord]
        celda.fill = fondo_beige

    # Esquema 2: Celeste Claro
    celdas_celeste_claro = ['A4', 'A5', 'A6', 'A7', 'A8','C10','C11','C12','I11','I12','N11','N12','C13','I13','N13','C14','I14','N14']
    for coord in celdas_celeste_claro:
        pagina[coord].fill = fondo_celeste_claro

    # Esquema 5: Azul Medio
    celdas_azul_medio = ['A20','A21','C20','C21','L20','L21']
    for coord in celdas_azul_medio:
        celda = pagina[coord]
        celda.fill = fondo_azul_medio
        celda.font = fuente_negra_negrita

    libro_exel.save(nombre_archivo)
    print(f"Excel generado para {codigo_competencia}")

crear_plantilla_excel_por_codigo("reporte_ce1.xlsx", {} ,"C.E.1")
