
# === Nueva clase Competencia_Generica con estructura similar a Competencia_Especifica ===
class Competencia_Generica:
    def __init__(self, asignatura, ciclo, codigo_competencia, descripcion_competencia):
        self.programa_estudio = ""
        self.nombre_estudiante = ""
        self.asignatura = asignatura
        self.ciclo = ciclo
        self.nombre_docente = ""
        self.criterios_exclusion = []
        self.comentarios_docente = ""
        self.codigo_competencia = codigo_competencia
        self.descripcion_competencia = descripcion_competencia
        self.criterios = []  # Lista de criterios
        self.escala_valoracion = {
            "ELEMENTAL": "Alcanzan a demostrar algunos aspectos básicos requeridos en el desempeño el estudiante.",
            "ACEPTABLE": "Se observa la mayoría de los aspectos requeridos en el desempeño del estudiante, pero necesita asistencia del docente",
            "DESTACADO": "Se observan todas aspectos requeridos en el desempeño del estudiante con plena autonomía y conocimiento."
        }
        self.medicion_dominio = {
            "ELEMENTAL": "0 - 10",
            "ACEPTABLE": "11 - 15",
            "DESTACADO": "16 - 20"
        }

    def agregar_criterio(self, codigo, descripcion):
        criterio = {
            'codigo': codigo,
            'descripcion': descripcion,
            'niveles': {}
        }
        self.criterios.append(criterio)
        return criterio

    def agregar_nivel_a_criterio(self, criterio, nombre, rango, descripcion):
        criterio['niveles'][nombre] = {
            'rango': rango,
            'descripcion': descripcion
        }

    def mostrar_resumen(self):
        print("--- Resumen de Rúbrica de Competencia Genérica ---")
        print(f"Asignatura: {self.asignatura}")
        print(f"Competencia: {self.descripcion_competencia.splitlines()[0]}")
        print("-" * 50)


"""
=============================================================
Objeto 1
=============================================================
"""

Competencia_Generica_1 = Competencia_Generica(
    asignatura="AUDITORIA DE TECNOLOGIAS Y SISTEMAS DE INFORMACION",
    ciclo="IX",
    codigo_competencia="C.G.1",
    descripcion_competencia="C.G.1 IDENTIDAD Y CIUDADANÍA\nActúa con compromiso ético, ciudadano, responsabilidad social y respeto a la diversidad cultural en su territorio y medio ambiente, fortaleciendo su identidad y contribuyendo a la transformación y desarrollo sostenible y global"
)

# Ejemplo de criterios agregados
criterio_cd1 = Competencia_Generica_1.agregar_criterio(
    codigo="C.G.1_CD1",
    descripcion="Explica las características de la sociedad peruana en los aspectos económico-productivos, sociales, políticos y culturales y defiende una posición crítica sobre sus posibilidades de desarrollo, reconociéndose como actor clave para estos fines."
)
Competencia_Generica_1.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion="Muestra un compromiso ético y ciudadano limitado, a menudo priorizando intereses personales sobre el bien común. Sus acciones evidencian poca responsabilidad social o ambiental, y un escaso respeto por la diversidad cultural en su entorno local. Su contribución a la transformación y desarrollo sostenible es mínima o ausente, y su identidad no se relaciona con estos valores."
)
Competencia_Generica_1.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion="Demuestra un compromiso ético y ciudadano general, respetando las normas básicas y participando de forma reactiva. Sus acciones reflejan responsabilidad social y ambiental en situaciones directas y un respeto por la diversidad cultural, aunque puede faltarle proactividad. Contribuye al desarrollo sostenible de manera básica, y su identidad comienza a reflejar estos principios."
)
Competencia_Generica_1.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion="Actúa con un compromiso ético y ciudadano profundo e inquebrantable, siendo un referente en la defensa de valores y derechos. Asume una responsabilidad social y ambiental activa y consciente, buscando soluciones innovadoras y sostenibles. Demuestra un respeto genuino y una valoración profunda de la diversidad cultural en su territorio, promoviéndola activamente. Fortalece su identidad a través de estas acciones, contribuyendo de manera significativa y transformadora al desarrollo sostenible tanto local como global."
)

# Puedes agregar más criterios y niveles siguiendo el mismo patrón
Competencia_Generica_1.criterios_exclusion = [
    "Participan solo estudiantes de primera matrícula."
]
Competencia_Generica_1.comentarios_docente = ""


"""
=============================================================
Objeto 2
=============================================================
"""

Competencia_Generica_2 = Competencia_Generica(
    asignatura="AUDITORIA DE TECNOLOGIAS Y SISTEMAS DE INFORMACION",
    ciclo="IX",
    codigo_competencia="C.G.2",
    descripcion_competencia="C.G.2 IDENTIDAD Y CIUDADANÍA\nActúa con compromiso ético, ciudadano, responsabilidad social y respeto a la diversidad cultural en su territorio y medio ambiente, fortaleciendo su identidad y contribuyendo a la transformación y desarrollo sostenible y global"
)

# Ejemplo de criterios agregados
criterio_cd1 = Competencia_Generica_2.agregar_criterio(
    codigo="C.G.2_CD1",
    descripcion="Explica las características de la sociedad peruana en los aspectos económico-productivos, sociales, políticos y culturales y defiende una posición crítica sobre sus posibilidades de desarrollo, reconociéndose como actor clave para estos fines."
)
Competencia_Generica_2.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion="Muestra un compromiso ético y ciudadano limitado, a menudo priorizando intereses personales sobre el bien común. Sus acciones evidencian poca responsabilidad social o ambiental, y un escaso respeto por la diversidad cultural en su entorno local. Su contribución a la transformación y desarrollo sostenible es mínima o ausente, y su identidad no se relaciona con estos valores."
)
Competencia_Generica_2.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion="Demuestra un compromiso ético y ciudadano general, respetando las normas básicas y participando de forma reactiva. Sus acciones reflejan responsabilidad social y ambiental en situaciones directas y un respeto por la diversidad cultural, aunque puede faltarle proactividad. Contribuye al desarrollo sostenible de manera básica, y su identidad comienza a reflejar estos principios."
)
Competencia_Generica_2.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion="Actúa con un compromiso ético y ciudadano profundo e inquebrantable, siendo un referente en la defensa de valores y derechos. Asume una responsabilidad social y ambiental activa y consciente, buscando soluciones innovadoras y sostenibles. Demuestra un respeto genuino y una valoración profunda de la diversidad cultural en su territorio, promoviéndola activamente. Fortalece su identidad a través de estas acciones, contribuyendo de manera significativa y transformadora al desarrollo sostenible tanto local como global."
)

# Puedes agregar más criterios y niveles siguiendo el mismo patrón
Competencia_Generica_2.criterios_exclusion = [
    "Participan solo estudiantes de primera matrícula."
]
Competencia_Generica_2.comentarios_docente = ""


"""
=============================================================
Objeto 3
=============================================================
"""

Competencia_Generica_3 = Competencia_Generica(
    asignatura="AUDITORIA DE TECNOLOGIAS Y SISTEMAS DE INFORMACION",
    ciclo="IX",
    codigo_competencia="C.G.3",
    descripcion_competencia="C.G.3 IDENTIDAD Y CIUDADANÍA\nActúa con compromiso ético, ciudadano, responsabilidad social y respeto a la diversidad cultural en su territorio y medio ambiente, fortaleciendo su identidad y contribuyendo a la transformación y desarrollo sostenible y global"
)

# Ejemplo de criterios agregados
criterio_cd1 = Competencia_Generica_3.agregar_criterio(
    codigo="C.G.3_CD1",
    descripcion="Explica las características de la sociedad peruana en los aspectos económico-productivos, sociales, políticos y culturales y defiende una posición crítica sobre sus posibilidades de desarrollo, reconociéndose como actor clave para estos fines."
)
Competencia_Generica_3.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion="Muestra un compromiso ético y ciudadano limitado, a menudo priorizando intereses personales sobre el bien común. Sus acciones evidencian poca responsabilidad social o ambiental, y un escaso respeto por la diversidad cultural en su entorno local. Su contribución a la transformación y desarrollo sostenible es mínima o ausente, y su identidad no se relaciona con estos valores."
)
Competencia_Generica_3.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion="Demuestra un compromiso ético y ciudadano general, respetando las normas básicas y participando de forma reactiva. Sus acciones reflejan responsabilidad social y ambiental en situaciones directas y un respeto por la diversidad cultural, aunque puede faltarle proactividad. Contribuye al desarrollo sostenible de manera básica, y su identidad comienza a reflejar estos principios."
)
Competencia_Generica_3.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion="Actúa con un compromiso ético y ciudadano profundo e inquebrantable, siendo un referente en la defensa de valores y derechos. Asume una responsabilidad social y ambiental activa y consciente, buscando soluciones innovadoras y sostenibles. Demuestra un respeto genuino y una valoración profunda de la diversidad cultural en su territorio, promoviéndola activamente. Fortalece su identidad a través de estas acciones, contribuyendo de manera significativa y transformadora al desarrollo sostenible tanto local como global."
)

# Puedes agregar más criterios y niveles siguiendo el mismo patrón
Competencia_Generica_3.criterios_exclusion = [
    "Participan solo estudiantes de primera matrícula."
]
Competencia_Generica_3.comentarios_docente = ""



"""
=============================================================
Objeto 4
=============================================================
"""

Competencia_Generica_4 = Competencia_Generica(
    asignatura="AUDITORIA DE TECNOLOGIAS Y SISTEMAS DE INFORMACION",
    ciclo="IX",
    codigo_competencia="C.G.4",
    descripcion_competencia="C.G.4 IDENTIDAD Y CIUDADANÍA\nActúa con compromiso ético, ciudadano, responsabilidad social y respeto a la diversidad cultural en su territorio y medio ambiente, fortaleciendo su identidad y contribuyendo a la transformación y desarrollo sostenible y global"
)

# Ejemplo de criterios agregados
criterio_cd1 = Competencia_Generica_4.agregar_criterio(
    codigo="C.G.4_CD1",
    descripcion="Explica las características de la sociedad peruana en los aspectos económico-productivos, sociales, políticos y culturales y defiende una posición crítica sobre sus posibilidades de desarrollo, reconociéndose como actor clave para estos fines."
)
Competencia_Generica_4.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion="Muestra un compromiso ético y ciudadano limitado, a menudo priorizando intereses personales sobre el bien común. Sus acciones evidencian poca responsabilidad social o ambiental, y un escaso respeto por la diversidad cultural en su entorno local. Su contribución a la transformación y desarrollo sostenible es mínima o ausente, y su identidad no se relaciona con estos valores."
)
Competencia_Generica_4.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion="Demuestra un compromiso ético y ciudadano general, respetando las normas básicas y participando de forma reactiva. Sus acciones reflejan responsabilidad social y ambiental en situaciones directas y un respeto por la diversidad cultural, aunque puede faltarle proactividad. Contribuye al desarrollo sostenible de manera básica, y su identidad comienza a reflejar estos principios."
)
Competencia_Generica_4.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion="Actúa con un compromiso ético y ciudadano profundo e inquebrantable, siendo un referente en la defensa de valores y derechos. Asume una responsabilidad social y ambiental activa y consciente, buscando soluciones innovadoras y sostenibles. Demuestra un respeto genuino y una valoración profunda de la diversidad cultural en su territorio, promoviéndola activamente. Fortalece su identidad a través de estas acciones, contribuyendo de manera significativa y transformadora al desarrollo sostenible tanto local como global."
)

# Puedes agregar más criterios y niveles siguiendo el mismo patrón
Competencia_Generica_4.criterios_exclusion = [
    "Participan solo estudiantes de primera matrícula."
]
Competencia_Generica_4.comentarios_docente = ""


"""
=============================================================
Objeto 5
=============================================================
"""

Competencia_Generica_5 = Competencia_Generica(
    asignatura="AUDITORIA DE TECNOLOGIAS Y SISTEMAS DE INFORMACION",
    ciclo="IX",
    codigo_competencia="C.G.5",
    descripcion_competencia="C.G.5 IDENTIDAD Y CIUDADANÍA\nActúa con compromiso ético, ciudadano, responsabilidad social y respeto a la diversidad cultural en su territorio y medio ambiente, fortaleciendo su identidad y contribuyendo a la transformación y desarrollo sostenible y global"
)

# Ejemplo de criterios agregados
criterio_cd1 = Competencia_Generica_5.agregar_criterio(
    codigo="C.G.5_CD1",
    descripcion="Explica las características de la sociedad peruana en los aspectos económico-productivos, sociales, políticos y culturales y defiende una posición crítica sobre sus posibilidades de desarrollo, reconociéndose como actor clave para estos fines."
)
Competencia_Generica_5.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion="Muestra un compromiso ético y ciudadano limitado, a menudo priorizando intereses personales sobre el bien común. Sus acciones evidencian poca responsabilidad social o ambiental, y un escaso respeto por la diversidad cultural en su entorno local. Su contribución a la transformación y desarrollo sostenible es mínima o ausente, y su identidad no se relaciona con estos valores."
)
Competencia_Generica_5.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion="Demuestra un compromiso ético y ciudadano general, respetando las normas básicas y participando de forma reactiva. Sus acciones reflejan responsabilidad social y ambiental en situaciones directas y un respeto por la diversidad cultural, aunque puede faltarle proactividad. Contribuye al desarrollo sostenible de manera básica, y su identidad comienza a reflejar estos principios."
)
Competencia_Generica_5.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion="Actúa con un compromiso ético y ciudadano profundo e inquebrantable, siendo un referente en la defensa de valores y derechos. Asume una responsabilidad social y ambiental activa y consciente, buscando soluciones innovadoras y sostenibles. Demuestra un respeto genuino y una valoración profunda de la diversidad cultural en su territorio, promoviéndola activamente. Fortalece su identidad a través de estas acciones, contribuyendo de manera significativa y transformadora al desarrollo sostenible tanto local como global."
)

# Puedes agregar más criterios y niveles siguiendo el mismo patrón
Competencia_Generica_5.criterios_exclusion = [
    "Participan solo estudiantes de primera matrícula."
]
Competencia_Generica_5.comentarios_docente = ""
