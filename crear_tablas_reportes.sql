-- Crear tabla para reportes generados
CREATE TABLE IF NOT EXISTS reportes_generados (
    id_reporte SERIAL PRIMARY KEY,
    fk_clase INTEGER NOT NULL REFERENCES clases(id_clase),
    fecha_reporte DATE NOT NULL,
    hora_inicio TIME,
    hora_fin TIME,
    total_evaluaciones INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Crear tabla para detalles de reportes de evaluaciones
CREATE TABLE IF NOT EXISTS detalle_reporte_evaluaciones (
    id_detalle SERIAL PRIMARY KEY,
    fk_reporte INTEGER NOT NULL REFERENCES reportes_generados(id_reporte) ON DELETE CASCADE,
    fk_evaluacion INTEGER NOT NULL REFERENCES evaluaciones(id_evaluacion),
    nombre_estudiante VARCHAR(200) NOT NULL,
    codigo_estudiante VARCHAR(50) NOT NULL,
    puntuacion VARCHAR(10) NOT NULL,
    comentario TEXT,
    nombre_competencia VARCHAR(200) NOT NULL
);

-- Crear índices para mejorar el rendimiento
CREATE INDEX IF NOT EXISTS idx_reportes_generados_fk_clase ON reportes_generados(fk_clase);
CREATE INDEX IF NOT EXISTS idx_reportes_generados_fecha ON reportes_generados(fecha_reporte);
CREATE INDEX IF NOT EXISTS idx_detalle_reporte_fk_reporte ON detalle_reporte_evaluaciones(fk_reporte);
CREATE INDEX IF NOT EXISTS idx_detalle_reporte_fk_evaluacion ON detalle_reporte_evaluaciones(fk_evaluacion);

-- Comentarios para documentar las tablas
COMMENT ON TABLE reportes_generados IS 'Tabla que almacena los reportes generados de evaluaciones por clase';
COMMENT ON TABLE detalle_reporte_evaluaciones IS 'Tabla que almacena el detalle de cada evaluación incluida en un reporte';

COMMENT ON COLUMN reportes_generados.id_reporte IS 'Identificador único del reporte';
COMMENT ON COLUMN reportes_generados.fk_clase IS 'Referencia a la clase para la cual se generó el reporte';
COMMENT ON COLUMN reportes_generados.fecha_reporte IS 'Fecha en la que se generó el reporte';
COMMENT ON COLUMN reportes_generados.hora_inicio IS 'Hora de inicio de la sesión de evaluación';
COMMENT ON COLUMN reportes_generados.hora_fin IS 'Hora de fin de la sesión de evaluación';
COMMENT ON COLUMN reportes_generados.total_evaluaciones IS 'Número total de evaluaciones incluidas en el reporte';
COMMENT ON COLUMN reportes_generados.created_at IS 'Timestamp de creación del reporte';

COMMENT ON COLUMN detalle_reporte_evaluaciones.id_detalle IS 'Identificador único del detalle';
COMMENT ON COLUMN detalle_reporte_evaluaciones.fk_reporte IS 'Referencia al reporte al que pertenece este detalle';
COMMENT ON COLUMN detalle_reporte_evaluaciones.fk_evaluacion IS 'Referencia a la evaluación original';
COMMENT ON COLUMN detalle_reporte_evaluaciones.nombre_estudiante IS 'Nombre del estudiante (desnormalizado)';
COMMENT ON COLUMN detalle_reporte_evaluaciones.codigo_estudiante IS 'Código del estudiante (desnormalizado)';
COMMENT ON COLUMN detalle_reporte_evaluaciones.puntuacion IS 'Puntuación de la evaluación (como texto para preservar formato)';
COMMENT ON COLUMN detalle_reporte_evaluaciones.comentario IS 'Comentario de la evaluación';
COMMENT ON COLUMN detalle_reporte_evaluaciones.nombre_competencia IS 'Nombre de la competencia evaluada (desnormalizado)';
