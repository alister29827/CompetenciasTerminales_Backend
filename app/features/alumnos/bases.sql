ALTER TABLE public.resultados_evaluacion ADD id_resultado serial4 NOT NULL;

-- Drop table

-- DROP TABLE public.usuarios;

CREATE TABLE public.usuarios ( id_usuario serial4 NOT NULL, nombre varchar(255) NOT NULL, nombre_usuario varchar(100) NOT NULL, contraseña_hash varchar(255) NOT NULL, email varchar(255) NOT NULL, CONSTRAINT usuarios_email_key UNIQUE (email), CONSTRAINT usuarios_nombre_usuario_key UNIQUE (nombre_usuario), CONSTRAINT usuarios_pkey PRIMARY KEY (id_usuario));

-- Permissions

ALTER TABLE public.usuarios OWNER TO competencias_user;
GRANT ALL ON TABLE public.usuarios TO competencias_user;

ALTER TABLE public.alumnos ADD id_alumno serial4 NOT NULL;

ALTER TABLE public.evaluaciones ADD fk_competencia int4 NOT NULL;

ALTER TABLE public.cursos ADD sede varchar(100) NULL;

ALTER TABLE public.usuarios ADD id_usuario serial4 NOT NULL;

ALTER TABLE public.evaluaciones ADD comentario text NULL;

ALTER TABLE public.inscripciones ADD id_inscripcion serial4 NOT NULL;

-- Drop table

-- DROP TABLE public.evaluaciones;

CREATE TABLE public.evaluaciones ( id_evaluacion serial4 NOT NULL, fk_sesion int4 NOT NULL, fk_inscripcion int4 NOT NULL, fk_competencia int4 NOT NULL, fk_alumno int4 NOT NULL, fk_docente_evaluador int4 NULL, fecha_evaluacion date DEFAULT CURRENT_DATE NOT NULL, nota_final_competencia numeric(5, 2) NULL, nivel_logro text NULL, comentario text NULL, CONSTRAINT evaluaciones_pkey PRIMARY KEY (id_evaluacion), CONSTRAINT evaluaciones_fk_alumno_fkey FOREIGN KEY (fk_alumno) REFERENCES public.alumnos(id_alumno) ON DELETE CASCADE, CONSTRAINT evaluaciones_fk_competencia_fkey FOREIGN KEY (fk_competencia) REFERENCES public.competencias(id_competencia) ON DELETE RESTRICT, CONSTRAINT evaluaciones_fk_docente_evaluador_fkey FOREIGN KEY (fk_docente_evaluador) REFERENCES public.usuarios(id_usuario) ON DELETE SET NULL, CONSTRAINT evaluaciones_fk_inscripcion_fkey FOREIGN KEY (fk_inscripcion) REFERENCES public.inscripciones(id_inscripcion) ON DELETE CASCADE, CONSTRAINT evaluaciones_fk_sesion_fkey FOREIGN KEY (fk_sesion) REFERENCES public.sesiones_evaluacion(id_sesion) ON DELETE CASCADE);

-- Permissions

ALTER TABLE public.evaluaciones OWNER TO competencias_user;
GRANT ALL ON TABLE public.evaluaciones TO competencias_user;

ALTER TABLE public.inscripciones ADD fk_alumno int4 NOT NULL;

ALTER TABLE public.roles ADD id_rol serial4 NOT NULL;

ALTER TABLE public.resultados_evaluacion ADD fk_criterio int4 NOT NULL;

ALTER TABLE public.competencias ADD descripcion text NULL;

-- Drop table

-- DROP TABLE public.inscripciones;

CREATE TABLE public.inscripciones ( id_inscripcion serial4 NOT NULL, fk_alumno int4 NOT NULL, fk_clase int4 NOT NULL, CONSTRAINT inscripciones_fk_alumno_fk_clase_key UNIQUE (fk_alumno, fk_clase), CONSTRAINT inscripciones_pkey PRIMARY KEY (id_inscripcion), CONSTRAINT inscripciones_fk_alumno_fkey FOREIGN KEY (fk_alumno) REFERENCES public.alumnos(id_alumno) ON DELETE CASCADE, CONSTRAINT inscripciones_fk_clase_fkey FOREIGN KEY (fk_clase) REFERENCES public.clases(id_clase) ON DELETE CASCADE);

-- Permissions

ALTER TABLE public.inscripciones OWNER TO competencias_user;
GRANT ALL ON TABLE public.inscripciones TO competencias_user;

ALTER TABLE public.usuarios ADD contraseña_hash varchar(255) NOT NULL;

ALTER TABLE public.evaluaciones ADD fk_alumno int4 NOT NULL;

ALTER TABLE public.alumnos ADD codigo varchar(50) NOT NULL;

-- Drop table

-- DROP TABLE public.roles;

CREATE TABLE public.roles ( id_rol serial4 NOT NULL, nombre_rol varchar(100) NOT NULL, CONSTRAINT roles_nombre_rol_key UNIQUE (nombre_rol), CONSTRAINT roles_pkey PRIMARY KEY (id_rol));

-- Permissions

ALTER TABLE public.roles OWNER TO competencias_user;
GRANT ALL ON TABLE public.roles TO competencias_user;

ALTER TABLE public.sesiones_evaluacion ADD hora_fin time NOT NULL;

ALTER TABLE public.evaluaciones ADD nivel_logro text NULL;

ALTER TABLE public.usuarios ADD email varchar(255) NOT NULL;

ALTER TABLE public.clases ADD nrc varchar(50) NOT NULL;

ALTER TABLE public.cursos ADD id_curso serial4 NOT NULL;

-- Drop table

-- DROP TABLE public.cursos;

CREATE TABLE public.cursos ( id_curso serial4 NOT NULL, nombre varchar(255) NOT NULL, sede varchar(100) NULL, CONSTRAINT cursos_pkey PRIMARY KEY (id_curso));

-- Permissions

ALTER TABLE public.cursos OWNER TO competencias_user;
GRANT ALL ON TABLE public.cursos TO competencias_user;

ALTER TABLE public.alumnos ADD estado varchar(50) DEFAULT 'Activo'::character varying NULL;

ALTER TABLE public.curso_competencia ADD fk_curso int4 NOT NULL;

ALTER TABLE public.evaluaciones ADD fk_sesion int4 NOT NULL;

ALTER TABLE public.usuario_roles ADD fk_rol int4 NOT NULL;

-- Drop table

-- DROP TABLE public.criterios_desempeno;

CREATE TABLE public.criterios_desempeno ( id_criterio serial4 NOT NULL, nombre varchar(255) NOT NULL, fk_competencia int4 NOT NULL, CONSTRAINT criterios_desempeno_pkey PRIMARY KEY (id_criterio), CONSTRAINT criterios_desempeno_fk_competencia_fkey FOREIGN KEY (fk_competencia) REFERENCES public.competencias(id_competencia) ON DELETE CASCADE);

-- Permissions

ALTER TABLE public.criterios_desempeno OWNER TO competencias_user;
GRANT ALL ON TABLE public.criterios_desempeno TO competencias_user;

ALTER TABLE public.evaluaciones ADD fk_docente_evaluador int4 NULL;

ALTER TABLE public.sesiones_evaluacion ADD id_sesion serial4 NOT NULL;

ALTER TABLE public.criterios_desempeno ADD fk_competencia int4 NOT NULL;

ALTER TABLE public.sesiones_evaluacion ADD fecha_evaluacion date NOT NULL;

-- Drop table

-- DROP TABLE public.clases;

CREATE TABLE public.clases ( id_clase serial4 NOT NULL, nrc varchar(50) NOT NULL, fk_curso int4 NOT NULL, fk_docente int4 NULL, CONSTRAINT clases_nrc_key UNIQUE (nrc), CONSTRAINT clases_pkey PRIMARY KEY (id_clase), CONSTRAINT clases_fk_curso_fkey FOREIGN KEY (fk_curso) REFERENCES public.cursos(id_curso) ON DELETE CASCADE, CONSTRAINT clases_fk_docente_fkey FOREIGN KEY (fk_docente) REFERENCES public.usuarios(id_usuario) ON DELETE SET NULL);

-- Permissions

ALTER TABLE public.clases OWNER TO competencias_user;
GRANT ALL ON TABLE public.clases TO competencias_user;

ALTER TABLE public.sesiones_evaluacion ADD fk_clase int4 NOT NULL;

ALTER TABLE public.competencias ADD codigo varchar(50) NULL;

ALTER TABLE public.resultados_evaluacion ADD puntuacion int4 NOT NULL;

ALTER TABLE public.clases ADD fk_curso int4 NOT NULL;

ALTER TABLE public.evaluaciones ADD fk_inscripcion int4 NOT NULL;

ALTER TABLE public.usuarios ADD nombre_usuario varchar(100) NOT NULL;

-- Drop table

-- DROP TABLE public.usuario_roles;

CREATE TABLE public.usuario_roles ( fk_usuario int4 NOT NULL, fk_rol int4 NOT NULL, CONSTRAINT usuario_roles_pkey PRIMARY KEY (fk_usuario, fk_rol), CONSTRAINT usuario_roles_fk_rol_fkey FOREIGN KEY (fk_rol) REFERENCES public.roles(id_rol) ON DELETE CASCADE, CONSTRAINT usuario_roles_fk_usuario_fkey FOREIGN KEY (fk_usuario) REFERENCES public.usuarios(id_usuario) ON DELETE CASCADE);

-- Permissions

ALTER TABLE public.usuario_roles OWNER TO competencias_user;
GRANT ALL ON TABLE public.usuario_roles TO competencias_user;

ALTER TABLE public.evaluaciones ADD id_evaluacion serial4 NOT NULL;

ALTER TABLE public.sesiones_evaluacion ADD fk_docente_evaluador int4 NOT NULL;

ALTER TABLE public.criterios_desempeno ADD nombre varchar(255) NOT NULL;

ALTER TABLE public.usuarios ADD nombre varchar(255) NOT NULL;

ALTER TABLE public.cursos ADD nombre varchar(255) NOT NULL;

ALTER TABLE public.resultados_evaluacion ADD fk_evaluacion int4 NOT NULL;

ALTER TABLE public.competencias ADD nombre varchar(255) NOT NULL;

-- Drop table

-- DROP TABLE public.competencias;

CREATE TABLE public.competencias ( id_competencia serial4 NOT NULL, codigo varchar(50) NULL, nombre varchar(255) NOT NULL, descripcion text NULL, CONSTRAINT competencias_codigo_key UNIQUE (codigo), CONSTRAINT competencias_pkey PRIMARY KEY (id_competencia));

-- Permissions

ALTER TABLE public.competencias OWNER TO competencias_user;
GRANT ALL ON TABLE public.competencias TO competencias_user;

ALTER TABLE public.alumnos ADD nombres varchar(255) NOT NULL;

ALTER TABLE public.competencias ADD id_competencia serial4 NOT NULL;

ALTER TABLE public.curso_competencia ADD fk_competencia int4 NOT NULL;

ALTER TABLE public.inscripciones ADD fk_clase int4 NOT NULL;

ALTER TABLE public.criterios_desempeno ADD id_criterio serial4 NOT NULL;

ALTER TABLE public.sesiones_evaluacion ADD hora_inicio time NOT NULL;

-- Drop table

-- DROP TABLE public.resultados_evaluacion;

CREATE TABLE public.resultados_evaluacion ( id_resultado serial4 NOT NULL, fk_evaluacion int4 NOT NULL, fk_criterio int4 NOT NULL, puntuacion int4 NOT NULL, CONSTRAINT resultados_evaluacion_fk_evaluacion_fk_criterio_key UNIQUE (fk_evaluacion, fk_criterio), CONSTRAINT resultados_evaluacion_pkey PRIMARY KEY (id_resultado), CONSTRAINT resultados_evaluacion_fk_criterio_fkey FOREIGN KEY (fk_criterio) REFERENCES public.criterios_desempeno(id_criterio) ON DELETE RESTRICT, CONSTRAINT resultados_evaluacion_fk_evaluacion_fkey FOREIGN KEY (fk_evaluacion) REFERENCES public.evaluaciones(id_evaluacion) ON DELETE CASCADE);

-- Permissions

ALTER TABLE public.resultados_evaluacion OWNER TO competencias_user;
GRANT ALL ON TABLE public.resultados_evaluacion TO competencias_user;

ALTER TABLE public.evaluaciones ADD nota_final_competencia numeric(5, 2) NULL;

-- Drop table

-- DROP TABLE public.alumnos;

CREATE TABLE public.alumnos ( id_alumno serial4 NOT NULL, codigo varchar(50) NOT NULL, nombres varchar(255) NOT NULL, estado varchar(50) DEFAULT 'Activo'::character varying NULL, CONSTRAINT alumnos_codigo_key UNIQUE (codigo), CONSTRAINT alumnos_pkey PRIMARY KEY (id_alumno));

-- Permissions

ALTER TABLE public.alumnos OWNER TO competencias_user;
GRANT ALL ON TABLE public.alumnos TO competencias_user;

ALTER TABLE public.clases ADD id_clase serial4 NOT NULL;

ALTER TABLE public.clases ADD fk_docente int4 NULL;

ALTER TABLE public.evaluaciones ADD fecha_evaluacion date DEFAULT CURRENT_DATE NOT NULL;

-- Drop table

-- DROP TABLE public.sesiones_evaluacion;

CREATE TABLE public.sesiones_evaluacion ( id_sesion serial4 NOT NULL, fk_clase int4 NOT NULL, fk_docente_evaluador int4 NOT NULL, fecha_evaluacion date NOT NULL, hora_inicio time NOT NULL, hora_fin time NOT NULL, CONSTRAINT sesiones_evaluacion_pkey PRIMARY KEY (id_sesion), CONSTRAINT sesiones_evaluacion_fk_clase_fkey FOREIGN KEY (fk_clase) REFERENCES public.clases(id_clase) ON DELETE CASCADE, CONSTRAINT sesiones_evaluacion_fk_docente_evaluador_fkey FOREIGN KEY (fk_docente_evaluador) REFERENCES public.usuarios(id_usuario) ON DELETE CASCADE);

-- Permissions

ALTER TABLE public.sesiones_evaluacion OWNER TO competencias_user;
GRANT ALL ON TABLE public.sesiones_evaluacion TO competencias_user;

ALTER TABLE public.roles ADD nombre_rol varchar(100) NOT NULL;

ALTER TABLE public.usuario_roles ADD fk_usuario int4 NOT NULL;