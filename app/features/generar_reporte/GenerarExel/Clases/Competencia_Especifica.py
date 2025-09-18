"""
Clase Competencia_Especifica
"""

class Competencia_Especifica:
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
        self.criterios = []  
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



"""
=============================================================
Objeto 1
=============================================================
"""

Competencia_Especifica_1 = Competencia_Especifica(
    asignatura="Auditoria de Tecnologías y Sistemas de Información",
    ciclo="IX",
    codigo_competencia="C.E.1",
    descripcion_competencia="C.E.1 AUDITORÍA: Gestiona las auditorías en entidades públicas y privadas aplicando las Normas Internacionales de Auditoría y Normas Generales de Control Gubernamental, utilizando tecnologías de información, con ética y responsabilidad social.  "
)

criterio_cd1 = Competencia_Especifica_1.agregar_criterio(
    codigo="C.E.1_CD1",
    descripcion="C.E.1_CD1: Planifica, ejecuta, el proceso de auditoría aplicando técnicas, pruebas de determinación de hallazgos, haciendo uso de herramientas tecnológicas, para la  emisión de recomendaciones en la elaboracion del informe y dictamen del auditor en empresas privadas, con sentido crítico, objetivo, ético y responsabilidad social."
)
Competencia_Especifica_1.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "La planificación y ejecución del proceso de auditoría son deficientes, lo que resulta en un alcance limitado o errores significativos. "
        "La aplicación de técnicas y pruebas es inconsistente, llevando a la omisión de hallazgos importantes en el sector privado. "
        "El uso de herramientas tecnológicas es mínimo o incorrecto. Las recomendaciones e informe/dictamen son superficiales, poco fundamentados o carecen de claridad y objetividad. "
        "Demuestra una comprensión limitada del sentido crítico, ético y la responsabilidad social en el rol del auditor."
    )
)
Competencia_Especifica_1.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "La planificación y ejecución del proceso de auditoría son adecuadas, cubriendo los aspectos esenciales y cumpliendo con los objetivos generales. "
        "Aplica técnicas y pruebas de forma efectiva para la determinación de la mayoría de los hallazgos relevantes en el sector privado. "
        "Utiliza herramientas tecnológicas de manera funcional para soportar el proceso. "
        "Las recomendaciones e informe/dictamen son claros, objetivos y basados en los hallazgos, aunque podrían profundizar en ciertos aspectos. "
        "Demuestra un sentido crítico, ético y de responsabilidad social apropiado en el ejercicio de la auditoría."
    )
)
Competencia_Especifica_1.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "La planificación y ejecución del proceso de auditoría son ejemplares, demostrando una visión estratégica, eficiencia y proactividad. "
        "Aplica técnicas y pruebas avanzadas, identificando con precisión todos los hallazgos relevantes y sus implicaciones. "
        "Domina y optimiza el uso de herramientas tecnológicas para mejorar la eficiencia y profundidad del análisis en el sector privado. "
        "Las recomendaciones e informe/dictamen son excepcionalmente claros, objetivos, bien fundamentados y aportan un valor estratégico significativo. "
        "Actúa con un sentido crítico agudo, una ética intachable y una profunda responsabilidad social, anticipando y abordando complejidades."
    )
)

criterio_cd2 = Competencia_Especifica_1.agregar_criterio(
    codigo="C.E.1_CD2",
    descripcion="C.E.1_CD2: Planifica, ejecuta, el proceso de auditoría aplicando técnicas, pruebas de determinación de hallazgos, haciendo uso de herramientas tecnológicas, para la  emisión de recomendaciones en la elaboracion del informe y dictamen del auditor en instituciones públicas, con sentido crítico, objetivo, ético y responsabilidad social."
)
Competencia_Especifica_1.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "La planificación y ejecución del proceso de auditoría son deficientes, lo que resulta en un alcance limitado o errores significativos, sin considerar las particularidades del sector público. "
        "La aplicación de técnicas y pruebas es inconsistente, llevando a la omisión de hallazgos importantes. "
        "El uso de herramientas tecnológicas es mínimo o incorrecto. Las recomendaciones, informe y dictamen son superficiales, poco fundamentados o carecen de claridad y objetividad. "
        "Demuestra una comprensión limitada del sentido crítico, ético y la responsabilidad social inherente al rol del auditor."
    )
)
Competencia_Especifica_1.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "La planificación y ejecución del proceso de auditoría son adecuadas, cubriendo los aspectos esenciales y cumpliendo los objetivos, considerando las normativas del sector público. "
        "Aplica técnicas y pruebas de forma efectiva para la determinación de la mayoría de los hallazgos relevantes. "
        "Utiliza herramientas tecnológicas de manera funcional para soportar el proceso. "
        "Las recomendaciones, informe y dictamen son claros, objetivos y basados en los hallazgos, aunque podrían profundizar en aspectos regulatorios o de gestión pública. "
        "Demuestra un sentido crítico, ético y de responsabilidad social apropiado en el ejercicio de la auditoría pública."
    )
)
Competencia_Especifica_1.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "La planificación y ejecución del proceso de auditoría son ejemplares, demostrando una visión estratégica, eficiencia y proactividad, con un profundo entendimiento de la complejidad y normativa del sector público. "
        "Aplica técnicas y pruebas avanzadas, identificando con precisión todos los hallazgos relevantes y sus implicaciones. "
        "Domina y optimiza el uso de herramientas tecnológicas para mejorar la eficiencia y profundidad del análisis. "
        "Las recomendaciones, informe y dictamen son excepcionalmente claros, objetivos, bien fundamentados y aportan un valor estratégico significativo para la mejora de la gestión pública. "
        "Actúa con un sentido crítico agudo, una ética intachable y una profunda responsabilidad social, anticipando y abordando complejidades propias del sector público."
    )
)

Competencia_Especifica_1.criterios_exclusion = [
    "Participan solo estudiantes de primera matrícula.",
    "Se excluyen traslados internos y externos."
]
Competencia_Especifica_1.comentarios_docente = ""


"""
=============================================================
Objeto 2
=============================================================
"""
Competencia_Especifica_2 = Competencia_Especifica(
    asignatura="Gestión de Proyectos TI",
    ciclo="IX",
    codigo_competencia="C.E.2",
    descripcion_competencia="C.E.2 PROYECTOS: Lidera y gestiona proyectos de tecnologías de información aplicando metodologías ágiles y tradicionales, asegurando la calidad, el cumplimiento de objetivos y la satisfacción del cliente."
)

criterio_cd1 = Competencia_Especifica_2.agregar_criterio(
    codigo="C.E.2_CD1",
    descripcion="C.E.2_CD1: Planifica y lidera proyectos TI utilizando metodologías ágiles, asegurando la colaboración efectiva y la entrega continua de valor."
)
Competencia_Especifica_2.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "La planificación del proyecto es incompleta o poco clara. "
        "La aplicación de metodologías ágiles es superficial, con escasa colaboración en el equipo y entregas poco frecuentes. "
        "No se identifican correctamente los roles ni se promueve la mejora continua."
    )
)
Competencia_Especifica_2.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "La planificación cubre los aspectos esenciales del proyecto. "
        "Se aplican prácticas ágiles con colaboración adecuada y entregas regulares. "
        "Se identifican los roles principales y se fomenta la mejora continua, aunque con oportunidades de optimización."
    )
)
Competencia_Especifica_2.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "La planificación es detallada y estratégica. "
        "Se aplican metodologías ágiles de manera ejemplar, con alta colaboración, entregas continuas y adaptación constante. "
        "Todos los roles están claramente definidos y la mejora continua es parte integral del proceso."
    )
)

criterio_cd2 = Competencia_Especifica_2.agregar_criterio(
    codigo="C.E.2_CD2",
    descripcion="C.E.2_CD2: Gestiona proyectos TI aplicando metodologías tradicionales, asegurando el cumplimiento de plazos, presupuesto y calidad."
)
Competencia_Especifica_2.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "La gestión del proyecto presenta desviaciones significativas en plazos, presupuesto o calidad. "
        "La aplicación de metodologías tradicionales es limitada y no se documentan adecuadamente los avances."
    )
)
Competencia_Especifica_2.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "El proyecto se gestiona cumpliendo los aspectos esenciales de plazos, presupuesto y calidad. "
        "Se aplican metodologías tradicionales con documentación suficiente y control de avances, aunque con áreas de mejora."
    )
)
Competencia_Especifica_2.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "La gestión es sobresaliente, cumpliendo rigurosamente plazos, presupuesto y calidad. "
        "Se aplican metodologías tradicionales de forma óptima, con documentación exhaustiva y control total de avances."
    )
)

Competencia_Especifica_2.criterios_exclusion = [
    "Solo participan estudiantes que hayan aprobado el curso previo de Fundamentos de TI.",
    "Se excluyen quienes no hayan completado el registro de proyecto."
]
Competencia_Especifica_2.comentarios_docente = ""




"""
=============================================================
Objeto 3
=============================================================
"""


# === NUEVA INFORMACIÓN PARA Competencia_Especifica_3 (manteniendo ciclo) ===
Competencia_Especifica_3 = Competencia_Especifica(
    asignatura="Seguridad Informática",
    ciclo="IX",
    codigo_competencia="C.E.3",
    descripcion_competencia="C.E.3 SEGURIDAD: Implementa y gestiona sistemas de seguridad informática, aplicando normativas y mejores prácticas para proteger la información y los activos tecnológicos de la organización."
)

criterio_cd1 = Competencia_Especifica_3.agregar_criterio(
    codigo="C.E.3_CD1",
    descripcion="C.E.3_CD1: Identifica vulnerabilidades y riesgos en sistemas informáticos, proponiendo soluciones de protección y mitigación."
)
Competencia_Especifica_3.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "La identificación de vulnerabilidades es incompleta o incorrecta. "
        "Las soluciones propuestas son poco efectivas o no se ajustan a las necesidades de protección. "
        "No se documentan los riesgos ni se realiza seguimiento adecuado."
    )
)
Competencia_Especifica_3.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "Se identifican la mayoría de las vulnerabilidades y riesgos relevantes. "
        "Las soluciones propuestas son funcionales y mejoran la protección, aunque pueden optimizarse. "
        "Se documentan los riesgos y se realiza seguimiento básico."
    )
)
Competencia_Especifica_3.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "La identificación de vulnerabilidades y riesgos es exhaustiva y precisa. "
        "Las soluciones propuestas son innovadoras y altamente efectivas. "
        "Se documentan y gestionan los riesgos de manera proactiva y completa."
    )
)

criterio_cd2 = Competencia_Especifica_3.agregar_criterio(
    codigo="C.E.3_CD2",
    descripcion="C.E.3_CD2: Administra sistemas de seguridad informática, asegurando la continuidad operativa y el cumplimiento de normativas."
)
Competencia_Especifica_3.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "La administración de sistemas de seguridad es deficiente, con fallos en la continuidad operativa. "
        "No se cumplen las normativas ni se actualizan los controles de seguridad."
    )
)
Competencia_Especifica_3.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "La administración cubre los aspectos esenciales de seguridad y continuidad operativa. "
        "Se cumplen las normativas básicas y se actualizan los controles de seguridad, aunque con oportunidades de mejora."
    )
)
Competencia_Especifica_3.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "La administración es sobresaliente, asegurando la continuidad operativa y el cumplimiento riguroso de normativas. "
        "Se implementan controles avanzados y se actualizan proactivamente."
    )
)

Competencia_Especifica_3.criterios_exclusion = [
    "Solo participan estudiantes que hayan aprobado el curso previo de Redes de Computadoras.",
    "Se excluyen quienes no hayan completado el registro de auditoría de seguridad."
]
Competencia_Especifica_3.comentarios_docente = ""




"""
=============================================================
Objeto 4
=============================================================
"""


# === NUEVA INFORMACIÓN PARA Competencia_Especifica_4 (manteniendo ciclo) ===
Competencia_Especifica_4 = Competencia_Especifica(
    asignatura="Gestión de Servicios TI",
    ciclo="IX",
    codigo_competencia="C.E.4",
    descripcion_competencia="C.E.4 SERVICIOS: Administra y mejora servicios de tecnologías de información, aplicando marcos de referencia y estándares internacionales para garantizar la calidad y la satisfacción del usuario."
)

criterio_cd1 = Competencia_Especifica_4.agregar_criterio(
    codigo="C.E.4_CD1",
    descripcion="C.E.4_CD1: Implementa procesos de gestión de servicios TI basados en ITIL, asegurando la alineación con los objetivos del negocio."
)
Competencia_Especifica_4.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "La implementación de procesos es incompleta o no sigue las mejores prácticas de ITIL. "
        "No se logra la alineación con los objetivos del negocio ni se mide la satisfacción del usuario."
    )
)
Competencia_Especifica_4.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "Se implementan los procesos esenciales de gestión de servicios TI siguiendo ITIL. "
        "La alineación con los objetivos del negocio es adecuada y se mide la satisfacción del usuario, aunque con oportunidades de mejora."
    )
)
Competencia_Especifica_4.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "La implementación de procesos es ejemplar, siguiendo rigurosamente ITIL y otras mejores prácticas. "
        "Se logra una alineación total con los objetivos del negocio y se optimiza la satisfacción del usuario."
    )
)

criterio_cd2 = Competencia_Especifica_4.agregar_criterio(
    codigo="C.E.4_CD2",
    descripcion="C.E.4_CD2: Evalúa y mejora continuamente la calidad de los servicios TI, aplicando métricas y análisis de desempeño."
)
Competencia_Especifica_4.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "La evaluación de la calidad es superficial y no se aplican métricas relevantes. "
        "No se identifican oportunidades de mejora ni se realiza seguimiento de desempeño."
    )
)
Competencia_Especifica_4.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "Se aplican métricas básicas para evaluar la calidad y el desempeño de los servicios TI. "
        "Se identifican oportunidades de mejora y se realiza seguimiento, aunque con áreas de optimización."
    )
)
Competencia_Especifica_4.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "La evaluación es exhaustiva, aplicando métricas avanzadas y análisis detallados. "
        "Se implementan mejoras continuas y se optimiza el desempeño de los servicios TI."
    )
)

Competencia_Especifica_4.criterios_exclusion = [
    "Solo participan estudiantes que hayan aprobado el curso previo de Gestión de Proyectos TI.",
    "Se excluyen quienes no hayan completado el registro de servicios." 
]
Competencia_Especifica_4.comentarios_docente = ""





"""
=============================================================
Objeto 5
=============================================================
"""


# === NUEVA INFORMACIÓN PARA Competencia_Especifica_5 (manteniendo ciclo) ===
Competencia_Especifica_5 = Competencia_Especifica(
    asignatura="Arquitectura Empresarial TI",
    ciclo="IX",
    codigo_competencia="C.E.5",
    descripcion_competencia="C.E.5 ARQUITECTURA: Diseña y gestiona arquitecturas empresariales de TI alineadas con la estrategia organizacional, utilizando marcos de referencia y herramientas especializadas."
)

criterio_cd1 = Competencia_Especifica_5.agregar_criterio(
    codigo="C.E.5_CD1",
    descripcion="C.E.5_CD1: Elabora modelos de arquitectura empresarial TI, identificando componentes clave y su alineación con la estrategia."
)
Competencia_Especifica_5.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "El modelo de arquitectura es incompleto o no refleja la estrategia organizacional. "
        "Se identifican pocos componentes clave y no se documenta la alineación."
    )
)
Competencia_Especifica_5.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "El modelo cubre los componentes esenciales y muestra una alineación básica con la estrategia. "
        "Se documentan los principales elementos y su relación con los objetivos organizacionales."
    )
)
Competencia_Especifica_5.agregar_nivel_a_criterio(
    criterio_cd1,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "El modelo es detallado, innovador y refleja perfectamente la estrategia organizacional. "
        "Se identifican y documentan todos los componentes clave y su alineación estratégica."
    )
)

criterio_cd2 = Competencia_Especifica_5.agregar_criterio(
    codigo="C.E.5_CD2",
    descripcion="C.E.5_CD2: Gestiona la implementación y evolución de la arquitectura empresarial TI, asegurando la integración y el cumplimiento de estándares."
)
Competencia_Especifica_5.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ELEMENTAL",
    rango="0-10",
    descripcion=(
        "La gestión de la arquitectura presenta deficiencias en integración y cumplimiento de estándares. "
        "No se documentan los cambios ni se asegura la evolución adecuada."
    )
)
Competencia_Especifica_5.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="ACEPTABLE",
    rango="11-15",
    descripcion=(
        "La gestión cubre los aspectos esenciales de integración y cumplimiento de estándares. "
        "Se documentan los cambios y se asegura una evolución básica de la arquitectura."
    )
)
Competencia_Especifica_5.agregar_nivel_a_criterio(
    criterio_cd2,
    nombre="DESTACADO",
    rango="16-20",
    descripcion=(
        "La gestión es sobresaliente, asegurando integración total, cumplimiento riguroso de estándares y evolución continua. "
        "Se documentan exhaustivamente los cambios y se optimiza la arquitectura empresarial TI."
    )
)

Competencia_Especifica_5.criterios_exclusion = [
    "Solo participan estudiantes que hayan aprobado el curso previo de Seguridad Informática.",
    "Se excluyen quienes no hayan completado el registro de arquitectura."
]
Competencia_Especifica_5.comentarios_docente = ""


