-- =======================================================================
-- SCRIPT COMPLETO Y CORREGIDO PARA CREAR E INSERTAR DATOS
-- =======================================================================

-- ========= PASO 1: BORRADO SEGURO DE LA ESTRUCTURA ANTERIOR =========
DROP TABLE IF EXISTS public.evaluaciones CASCADE;
DROP TABLE IF EXISTS public.sesiones_evaluacion CASCADE;
DROP TABLE IF EXISTS public.resultados_evaluacion CASCADE;
DROP TABLE IF EXISTS public.rubricas CASCADE;
DROP TABLE IF EXISTS public.criterios_desempeno CASCADE;
DROP TABLE IF EXISTS public.curso_competencia CASCADE;
DROP TABLE IF EXISTS public.inscripciones CASCADE;
DROP TABLE IF EXISTS public.clases CASCADE;
DROP TABLE IF EXISTS public.usuario_roles CASCADE;
DROP TABLE IF EXISTS public.alumnos CASCADE;
DROP TABLE IF EXISTS public.competencias CASCADE;
DROP TABLE IF EXISTS public.cursos CASCADE;
DROP TABLE IF EXISTS public.roles CASCADE;
DROP TABLE IF EXISTS public.usuarios CASCADE;
DROP TABLE IF EXISTS public.informes_generados CASCADE;

-- ========= PASO 2: CREACIÓN DE LA ESTRUCTURA DE TABLAS =========

-- Creación de la tabla de usuarios si no existe
CREATE TABLE IF NOT EXISTS public.usuarios (
	id_usuario serial4 NOT NULL,
	nombre varchar(100) NOT NULL,
	nombre_usuario varchar(50) NOT NULL,
	contraseña_hash varchar(255) NOT NULL,
	email varchar(100) NOT NULL,
	codigo_docente varchar(20) NOT NULL,
	CONSTRAINT usuarios_email_key UNIQUE (email),
	CONSTRAINT usuarios_nombre_usuario_key UNIQUE (nombre_usuario),
	CONSTRAINT usuarios_pkey PRIMARY KEY (id_usuario)
);

-- Creación de la tabla de roles si no existe
CREATE TABLE IF NOT EXISTS public.roles (
	id_rol serial4 NOT NULL,
	nombre_rol varchar(50) NOT NULL,
	CONSTRAINT roles_nombre_rol_key UNIQUE (nombre_rol),
	CONSTRAINT roles_pkey PRIMARY KEY (id_rol)
);

-- Creación de la tabla de alumnos si no existe
CREATE TABLE IF NOT EXISTS public.alumnos (
	id_alumno serial4 NOT NULL,
	codigo varchar(50) NOT NULL,
	nombres varchar(255) NOT NULL,
	estado varchar(20) DEFAULT 'Activo'::character varying NULL,
	CONSTRAINT alumnos_codigo_key UNIQUE (codigo),
	CONSTRAINT alumnos_pkey PRIMARY KEY (id_alumno)
);

-- Creación de la tabla de cursos si no existe
CREATE TABLE IF NOT EXISTS public.cursos (
	id_curso serial4 NOT NULL,
	nombre varchar(100) NOT NULL,
	sede varchar(50) NULL,
	CONSTRAINT cursos_pkey PRIMARY KEY (id_curso)
);

-- Creación de la tabla de competencias si no existe
CREATE TABLE IF NOT EXISTS public.competencias (
	id_competencia serial4 NOT NULL,
	codigo varchar(50) NULL,
	nombre varchar(100) NOT NULL,
	tipo varchar(25) NOT NULL,
	descripcion text NULL,
	documento_pdf varchar(255) NULL,
	nota numeric NULL,
	CONSTRAINT competencias_codigo_key UNIQUE (codigo),
	CONSTRAINT competencias_pkey PRIMARY KEY (id_competencia),
	CONSTRAINT competencias_tipo_check CHECK (((tipo)::text = ANY ((ARRAY['Competencia Especifica'::character varying, 'Competencia Generica'::character varying])::text[])))
);

-- Creación de la tabla de usuario_roles si no existe
CREATE TABLE IF NOT EXISTS public.usuario_roles (
	fk_usuario int4 NOT NULL,
	fk_rol int4 NOT NULL,
	CONSTRAINT usuario_roles_pkey PRIMARY KEY (fk_usuario, fk_rol),
	CONSTRAINT usuario_roles_fk_rol_fkey FOREIGN KEY (fk_rol) REFERENCES public.roles(id_rol) ON DELETE CASCADE,
	CONSTRAINT usuario_roles_fk_usuario_fkey FOREIGN KEY (fk_usuario) REFERENCES public.usuarios(id_usuario) ON DELETE CASCADE
);

-- Creación de la tabla de clases si no existe
CREATE TABLE IF NOT EXISTS public.clases (
	id_clase serial4 NOT NULL,
	nrc varchar(50) NOT NULL,
	fk_curso int4 NOT NULL,
	fk_docente int4 NOT NULL,
	CONSTRAINT clases_nrc_key UNIQUE (nrc),
	CONSTRAINT clases_pkey PRIMARY KEY (id_clase),
	CONSTRAINT clases_fk_curso_fkey FOREIGN KEY (fk_curso) REFERENCES public.cursos(id_curso) ON DELETE RESTRICT,
	CONSTRAINT clases_fk_docente_fkey FOREIGN KEY (fk_docente) REFERENCES public.usuarios(id_usuario) ON DELETE RESTRICT
);

-- Creación de la tabla de inscripciones si no existe
CREATE TABLE IF NOT EXISTS public.inscripciones (
	id_inscripcion serial4 NOT NULL,
	fk_alumno int4 NOT NULL,
	fk_clase int4 NOT NULL,
	CONSTRAINT inscripciones_fk_alumno_fk_clase_key UNIQUE (fk_alumno, fk_clase),
	CONSTRAINT inscripciones_pkey PRIMARY KEY (id_inscripcion),
	CONSTRAINT inscripciones_fk_alumno_fkey FOREIGN KEY (fk_alumno) REFERENCES public.alumnos(id_alumno) ON DELETE CASCADE,
	CONSTRAINT inscripciones_fk_clase_fkey FOREIGN KEY (fk_clase) REFERENCES public.clases(id_clase) ON DELETE CASCADE
);

-- Creación de la tabla de curso_competencia si no existe
CREATE TABLE IF NOT EXISTS public.curso_competencia (
	id serial4 NOT NULL,
	fk_curso int4 NOT NULL,
	fk_competencia int4 NOT NULL,
	CONSTRAINT curso_competencia_fk_curso_fk_competencia_key UNIQUE (fk_curso, fk_competencia),
	CONSTRAINT curso_competencia_pkey PRIMARY KEY (id),
	CONSTRAINT curso_competencia_fk_competencia_fkey FOREIGN KEY (fk_competencia) REFERENCES public.competencias(id_competencia) ON DELETE CASCADE,
	CONSTRAINT curso_competencia_fk_curso_fkey FOREIGN KEY (fk_curso) REFERENCES public.cursos(id_curso) ON DELETE CASCADE
);

-- Creación de la tabla de criterios_desempeno si no existe
CREATE TABLE IF NOT EXISTS public.criterios_desempeno (
	id_criterio serial4 NOT NULL,
	fk_competencia int4 NOT NULL,
	nombre varchar(255) NOT NULL,
	CONSTRAINT criterios_desempeno_pkey PRIMARY KEY (id_criterio),
	CONSTRAINT criterios_desempeno_fk_competencia_fkey FOREIGN KEY (fk_competencia) REFERENCES public.competencias(id_competencia) ON DELETE CASCADE
);

-- Creación de la tabla de sesiones_evaluacion si no existe
CREATE TABLE IF NOT EXISTS public.sesiones_evaluacion (
	id_sesion serial4 NOT NULL,
	fk_clase int4 NOT NULL,
	fk_docente_evaluador int4 NOT NULL,
	fk_evaluacion int4 NOT NULL,
	fecha_evaluacion date NOT NULL,
	hora_inicio time NOT NULL,
	hora_fin time NOT NULL,
	CONSTRAINT sesiones_evaluacion_pkey PRIMARY KEY (id_sesion),
	CONSTRAINT sesiones_evaluacion_fk_clase_fkey FOREIGN KEY (fk_clase) REFERENCES public.clases(id_clase) ON DELETE CASCADE,
	CONSTRAINT sesiones_evaluacion_fk_docente_evaluador_fkey FOREIGN KEY (fk_docente_evaluador) REFERENCES public.usuarios(id_usuario) ON DELETE RESTRICT
);

-- Creación de la tabla de evaluaciones si no existe
CREATE TABLE IF NOT EXISTS public.evaluaciones (
	id_evaluacion serial4 NOT NULL,
	fk_clase int4 NOT NULL,
	fk_alumno int4 NOT NULL,
	fk_docente_evaluador int4 NULL,
	fk_competencia int4 NOT NULL,
	fecha_evaluacion date NOT NULL DEFAULT CURRENT_DATE,
	nota numeric(5,2) NULL CHECK (nota >= 0 AND nota <= 20),
	nivel_logro varchar(50) NULL,
	comentario text NULL,
	CONSTRAINT evaluaciones_pkey PRIMARY KEY (id_evaluacion),
	CONSTRAINT evaluaciones_fk_clase_fkey FOREIGN KEY (fk_clase) REFERENCES public.clases(id_clase) ON DELETE CASCADE,
	CONSTRAINT evaluaciones_fk_alumno_fkey FOREIGN KEY (fk_alumno) REFERENCES public.alumnos(id_alumno) ON DELETE CASCADE,
	CONSTRAINT evaluaciones_fk_docente_evaluador_fkey FOREIGN KEY (fk_docente_evaluador) REFERENCES public.usuarios(id_usuario) ON DELETE SET NULL,
	CONSTRAINT evaluaciones_fk_competencia_fkey FOREIGN KEY (fk_competencia) REFERENCES public.competencias(id_competencia) ON DELETE RESTRICT
);

-- Agregar la foreign key a sesiones_evaluacion después de crear evaluaciones
ALTER TABLE public.sesiones_evaluacion 
ADD CONSTRAINT sesiones_evaluacion_fk_evaluacion_fkey 
FOREIGN KEY (fk_evaluacion) REFERENCES public.evaluaciones(id_evaluacion) ON DELETE CASCADE;

-- Creación de la tabla de rubricas si no existe
CREATE TABLE IF NOT EXISTS public.rubricas (
	id_rubrica serial4 NOT NULL,
	fk_criterio int4 NOT NULL,
	nivel_logro varchar(50) NOT NULL,
	descripcion text NULL,
	puntuacion numeric(5, 2) NULL,
	CONSTRAINT rubricas_pkey PRIMARY KEY (id_rubrica),
	CONSTRAINT rubricas_fk_criterio_fkey FOREIGN KEY (fk_criterio) REFERENCES public.criterios_desempeno(id_criterio) ON DELETE CASCADE
);

-- Creación de la tabla de resultados_evaluacion si no existe
CREATE TABLE IF NOT EXISTS public.resultados_evaluacion (
	id_resultado serial4 NOT NULL,
	fk_evaluacion int4 NOT NULL,
	fk_criterio int4 NOT NULL,
	puntuacion int4 NOT NULL,
	CONSTRAINT resultados_evaluacion_fk_evaluacion_fk_criterio_key UNIQUE (fk_evaluacion, fk_criterio),
	CONSTRAINT resultados_evaluacion_pkey PRIMARY KEY (id_resultado),
	CONSTRAINT resultados_evaluacion_fk_evaluacion_fkey FOREIGN KEY (fk_evaluacion) REFERENCES public.evaluaciones(id_evaluacion) ON DELETE CASCADE,
	CONSTRAINT resultados_evaluacion_fk_criterio_fkey FOREIGN KEY (fk_criterio) REFERENCES public.criterios_desempeno(id_criterio) ON DELETE RESTRICT
);

-- Creación de la tabla de informes_generados si no existe
CREATE TABLE IF NOT EXISTS public.informes_generados (
	id_informe serial4 NOT NULL,
	fk_usuario_genera int4 NOT NULL,
	tipo_informe varchar(20) NOT NULL,
	fecha_generacion timestamptz DEFAULT CURRENT_TIMESTAMP NULL,
	datos_informe jsonb NULL,
	CONSTRAINT informes_generados_pkey PRIMARY KEY (id_informe),
	CONSTRAINT informes_generados_tipo_informe_check CHECK (((tipo_informe)::text = ANY ((ARRAY['Alumno'::character varying, 'Docente'::character varying, 'Supervisor'::character varying])::text[]))),
	CONSTRAINT informes_generados_fk_usuario_genera_fkey FOREIGN KEY (fk_usuario_genera) REFERENCES public.usuarios(id_usuario) ON DELETE RESTRICT
);

-- ========= PASO 3: INSERCIÓN DE DATOS DE FORMA SEGURA E INTELIGENTE =========

-- Roles
INSERT INTO public.roles (nombre_rol) VALUES ('Supervisor'), ('Profesor') 
ON CONFLICT (nombre_rol) DO NOTHING;

-- Usuarios (2 docentes + admin) - Usando bcrypt hash para contraseña '123456'
INSERT INTO public.usuarios (nombre, nombre_usuario, contraseña_hash, email, codigo_docente) VALUES
('Alister Moreno', 'amoreno', '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'amoreno@trujillo.edu.pe', '1'),
('Beatriz Rojas', 'brojas', '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'brojas@piura.edu.pe', '2'),
('Admin General', 'admin', '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'admin@sistem.com', '99')
ON CONFLICT (nombre_usuario) DO NOTHING;

-- Asignar roles
INSERT INTO public.usuario_roles (fk_usuario, fk_rol)
SELECT u.id_usuario, r.id_rol 
FROM public.usuarios u, public.roles r 
WHERE u.nombre_usuario = 'amoreno' AND r.nombre_rol = 'Profesor'
ON CONFLICT DO NOTHING;

INSERT INTO public.usuario_roles (fk_usuario, fk_rol)
SELECT u.id_usuario, r.id_rol 
FROM public.usuarios u, public.roles r 
WHERE u.nombre_usuario = 'brojas' AND r.nombre_rol = 'Profesor'
ON CONFLICT DO NOTHING;

INSERT INTO public.usuario_roles (fk_usuario, fk_rol)
SELECT u.id_usuario, r.id_rol 
FROM public.usuarios u, public.roles r 
WHERE u.nombre_usuario = 'admin' AND r.nombre_rol = 'Supervisor'
ON CONFLICT DO NOTHING;

-- Cursos
INSERT INTO public.cursos (nombre, sede) VALUES
('Cálculo I', 'Campus Piura'),
('Programación Orientada a Objetos', 'Campus Piura'),
('Cálculo II', 'Campus Trujillo'),
('Programación Web', 'Campus Trujillo')
ON CONFLICT DO NOTHING;

-- Competencias
INSERT INTO public.competencias (codigo, nombre, descripcion, tipo) VALUES
('GEN001', 'Competencia Genérica', 'Competencia genérica para análisis', 'Competencia Generica'),
('ESP001', 'Competencia Específica', 'Competencia específica del área', 'Competencia Especifica')
ON CONFLICT (codigo) DO NOTHING;

-- Curso_Competencia (asociar cada curso con ambas competencias)
INSERT INTO public.curso_competencia (fk_curso, fk_competencia)
SELECT c.id_curso, comp.id_competencia 
FROM public.cursos c, public.competencias comp
ON CONFLICT (fk_curso, fk_competencia) DO NOTHING;

-- Criterios de desempeño
INSERT INTO public.criterios_desempeno (nombre, fk_competencia)
SELECT 'Análisis descriptivo', id_competencia FROM public.competencias;

INSERT INTO public.criterios_desempeno (nombre, fk_competencia)
SELECT 'Aplicación práctica', id_competencia FROM public.competencias;

-- Clases
-- Trujillo (docente Alister Moreno)
INSERT INTO public.clases (nrc, fk_curso, fk_docente)
VALUES 
('TR101', (SELECT id_curso FROM public.cursos WHERE nombre='Cálculo II'), (SELECT id_usuario FROM public.usuarios WHERE nombre_usuario='amoreno')),
('TR102', (SELECT id_curso FROM public.cursos WHERE nombre='Programación Web'), (SELECT id_usuario FROM public.usuarios WHERE nombre_usuario='amoreno'))
ON CONFLICT (nrc) DO NOTHING;

-- Piura (docente Beatriz Rojas)
INSERT INTO public.clases (nrc, fk_curso, fk_docente)
VALUES 
('PI101', (SELECT id_curso FROM public.cursos WHERE nombre='Cálculo I'), (SELECT id_usuario FROM public.usuarios WHERE nombre_usuario='brojas')),
('PI102', (SELECT id_curso FROM public.cursos WHERE nombre='Programación Orientada a Objetos'), (SELECT id_usuario FROM public.usuarios WHERE nombre_usuario='brojas'))
ON CONFLICT (nrc) DO NOTHING;

-- Alumnos
-- 10 alumnos Trujillo
INSERT INTO public.alumnos (codigo, nombres) VALUES
('20250011','Alister Vega'),('20250012','Bruno Torres'),('20250013','Camila Rojas'),
('20250014','David Flores'),('20250015','Elena Moreno'),('20250016','Fabio Gutierrez'),
('20250017','Gabriela Diaz'),('20250018','Hector Salazar'),('20250019','Isabel Luna'),('20250020','Jorge Paredes')
ON CONFLICT (codigo) DO NOTHING;

-- 10 alumnos Piura
INSERT INTO public.alumnos (codigo, nombres) VALUES
('20250021','Karen Medina'),('20250022','Luis Ramirez'),('20250023','Mariana Ortiz'),
('20250024','Nelson Castro'),('20250025','Olga Rivas'),('20250026','Paulo Sanchez'),
('20250027','Quintin Herrera'),('20250028','Rosa Chavez'),('20250029','Sergio Valdez'),('20250030','Tatiana Silva')
ON CONFLICT (codigo) DO NOTHING;

-- Inscripciones
-- Trujillo
INSERT INTO public.inscripciones (fk_alumno, fk_clase)
SELECT a.id_alumno, c.id_clase 
FROM public.alumnos a, public.clases c 
WHERE a.codigo BETWEEN '20250011' AND '20250015' AND c.nrc = 'TR101'
ON CONFLICT (fk_alumno, fk_clase) DO NOTHING;

INSERT INTO public.inscripciones (fk_alumno, fk_clase)
SELECT a.id_alumno, c.id_clase 
FROM public.alumnos a, public.clases c 
WHERE a.codigo BETWEEN '20250016' AND '20250020' AND c.nrc = 'TR102'
ON CONFLICT (fk_alumno, fk_clase) DO NOTHING;

-- Piura
INSERT INTO public.inscripciones (fk_alumno, fk_clase)
SELECT a.id_alumno, c.id_clase 
FROM public.alumnos a, public.clases c 
WHERE a.codigo BETWEEN '20250021' AND '20250025' AND c.nrc = 'PI101'
ON CONFLICT (fk_alumno, fk_clase) DO NOTHING;

INSERT INTO public.inscripciones (fk_alumno, fk_clase)
SELECT a.id_alumno, c.id_clase 
FROM public.alumnos a, public.clases c 
WHERE a.codigo BETWEEN '20250026' AND '20250030' AND c.nrc = 'PI102'
ON CONFLICT (fk_alumno, fk_clase) DO NOTHING;

-- Evaluaciones de ejemplo
INSERT INTO public.evaluaciones (fk_clase, fk_alumno, fk_docente_evaluador, fk_competencia, fecha_evaluacion, nota, nivel_logro, comentario)
SELECT 
    c.id_clase,
    a.id_alumno,
    c.fk_docente,
    comp.id_competencia,
    CURRENT_DATE,
    15.5,
    'En Proceso',
    'Evaluación inicial de competencias'
FROM public.clases c
JOIN public.inscripciones i ON c.id_clase = i.fk_clase
JOIN public.alumnos a ON i.fk_alumno = a.id_alumno
JOIN public.competencias comp ON comp.codigo = 'GEN001'
WHERE c.nrc IN ('TR101', 'PI101')
LIMIT 5;

-- NOTA: Las tablas sesiones_evaluacion y resultados_evaluacion quedan disponibles para usar con el sistema de reportes