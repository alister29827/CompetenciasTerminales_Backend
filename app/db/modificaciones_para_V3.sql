-- public.alumnos definition

-- Drop table

-- DROP TABLE public.alumnos;

TRUNCATE TABLE
    public.alumnos,
    public.competencias,
    public.cursos,
    public.roles,
    public.usuarios,
    public.clases,
    public.criterios_desempeno,
    public.curso_competencia,
    public.informes_generados,
    public.inscripciones,
    public.rubricas,
    public.sesiones_evaluacion,
    public.usuario_roles,
    public.evaluaciones
RESTART IDENTITY CASCADE;

-- Creación de la tabla de alumnos si no existe
CREATE TABLE IF NOT EXISTS public.alumnos (
	id_alumno serial4 NOT NULL,
	codigo varchar(50) NOT NULL,
	nombres varchar(255) NOT NULL,
	estado varchar(20) DEFAULT 'Activo'::character varying NULL,
	CONSTRAINT alumnos_codigo_key UNIQUE (codigo),
	CONSTRAINT alumnos_pkey PRIMARY KEY (id_alumno)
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

-- Creación de la tabla de cursos si no existe
CREATE TABLE IF NOT EXISTS public.cursos (
	id_curso serial4 NOT NULL,
	nombre varchar(100) NOT NULL,
	sede varchar(50) NULL,
	CONSTRAINT cursos_pkey PRIMARY KEY (id_curso)
);

-- Creación de la tabla de roles si no existe
CREATE TABLE IF NOT EXISTS public.roles (
	id_rol serial4 NOT NULL,
	nombre_rol varchar(50) NOT NULL,
	CONSTRAINT roles_nombre_rol_key UNIQUE (nombre_rol),
	CONSTRAINT roles_pkey PRIMARY KEY (id_rol)
);

-- Creación de la tabla de usuarios si no existe
CREATE TABLE IF NOT EXISTS public.usuarios (
	id_usuario serial4 NOT NULL,
	nombre varchar(100) NOT NULL,
	nombre_usuario varchar(50) NOT NULL,
	contraseña_hash varchar(255) NOT NULL,
	email varchar(100) NOT NULL,
	codigo_docente int4 DEFAULT 0 NOT NULL,
	CONSTRAINT usuarios_email_key UNIQUE (email),
	CONSTRAINT usuarios_nombre_usuario_key UNIQUE (nombre_usuario),
	CONSTRAINT usuarios_pkey PRIMARY KEY (id_usuario)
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

-- Creación de la tabla de criterios_desempeno si no existe
CREATE TABLE IF NOT EXISTS public.criterios_desempeno (
	id_criterio serial4 NOT NULL,
	fk_competencia int4 NOT NULL,
	nombre varchar(255) NOT NULL,
	CONSTRAINT criterios_desempeno_pkey PRIMARY KEY (id_criterio),
	CONSTRAINT criterios_desempeno_fk_competencia_fkey FOREIGN KEY (fk_competencia) REFERENCES public.competencias(id_competencia) ON DELETE CASCADE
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

-- Creación de la tabla de sesiones_evaluacion si no existe
CREATE TABLE IF NOT EXISTS public.sesiones_evaluacion (
	id_sesion serial4 NOT NULL,
	fk_clase int4 NOT NULL,
	fk_docente_evaluador int4 NOT NULL,
	fecha_evaluacion date NOT NULL,
	hora_inicio time NOT NULL,
	hora_fin time NOT NULL,
	CONSTRAINT sesiones_evaluacion_pkey PRIMARY KEY (id_sesion),
	CONSTRAINT sesiones_evaluacion_fk_clase_fkey FOREIGN KEY (fk_clase) REFERENCES public.clases(id_clase) ON DELETE CASCADE,
	CONSTRAINT sesiones_evaluacion_fk_docente_evaluador_fkey FOREIGN KEY (fk_docente_evaluador) REFERENCES public.usuarios(id_usuario) ON DELETE RESTRICT
);

-- Creación de la tabla de usuario_roles si no existe
CREATE TABLE IF NOT EXISTS public.usuario_roles (
	fk_usuario int4 NOT NULL,
	fk_rol int4 NOT NULL,
	CONSTRAINT usuario_roles_pkey PRIMARY KEY (fk_usuario, fk_rol),
	CONSTRAINT usuario_roles_fk_rol_fkey FOREIGN KEY (fk_rol) REFERENCES public.roles(id_rol) ON DELETE CASCADE,
	CONSTRAINT usuario_roles_fk_usuario_fkey FOREIGN KEY (fk_usuario) REFERENCES public.usuarios(id_usuario) ON DELETE CASCADE
);

-- Creación de la tabla de evaluaciones si no existe
CREATE TABLE IF NOT EXISTS public.evaluaciones (
	id_evaluacion serial4 NOT NULL,
	fk_inscripcion int4 NOT NULL,
	fk_sesion int4 NOT NULL,
	fk_rubrica int4 NOT NULL,
	comentario text NULL,
	CONSTRAINT evaluaciones_fk_inscripcion_fk_rubrica_key UNIQUE (fk_inscripcion, fk_rubrica),
	CONSTRAINT evaluaciones_pkey PRIMARY KEY (id_evaluacion),
	CONSTRAINT evaluaciones_fk_inscripcion_fkey FOREIGN KEY (fk_inscripcion) REFERENCES public.inscripciones(id_inscripcion) ON DELETE CASCADE,
	CONSTRAINT evaluaciones_fk_rubrica_fkey FOREIGN KEY (fk_rubrica) REFERENCES public.rubricas(id_rubrica) ON DELETE RESTRICT,
	CONSTRAINT evaluaciones_fk_sesion_fkey FOREIGN KEY (fk_sesion) REFERENCES public.sesiones_evaluacion(id_sesion) ON DELETE CASCADE
);