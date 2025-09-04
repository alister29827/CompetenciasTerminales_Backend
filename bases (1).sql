-- =======================================================================
-- SCRIPT COMPLETO Y CORREGIDO PARA CREAR E INSERTAR DATOS
-- =======================================================================

-- ========= PASO 1: BORRADO SEGURO DE LA ESTRUCTURA ANTERIOR =========
DROP TABLE IF EXISTS Resultados_Evaluacion CASCADE;
DROP TABLE IF EXISTS Evaluaciones CASCADE;
DROP TABLE IF EXISTS Rubricas CASCADE;
DROP TABLE IF EXISTS Criterios_Desempeno CASCADE;
DROP TABLE IF EXISTS Curso_Competencia CASCADE;
DROP TABLE IF EXISTS Inscripciones CASCADE;
DROP TABLE IF EXISTS Clases CASCADE;
DROP TABLE IF EXISTS Usuario_Roles CASCADE;
DROP TABLE IF EXISTS Alumnos CASCADE;
DROP TABLE IF EXISTS Competencias CASCADE;
DROP TABLE IF EXISTS Cursos CASCADE;
DROP TABLE IF EXISTS Roles CASCADE;
DROP TABLE IF EXISTS Usuarios CASCADE;
DROP TABLE IF EXISTS sesiones_evaluacion;

-- ========= PASO 2: CREACIÓN DE LA ESTRUCTURA DE TABLAS =========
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

CREATE TABLE Roles (
    id_rol SERIAL PRIMARY KEY,
    nombre_rol VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE Alumnos (
    id_alumno SERIAL PRIMARY KEY,
    codigo VARCHAR(50) UNIQUE NOT NULL,
    nombres VARCHAR(255) NOT NULL,
    estado VARCHAR(50) DEFAULT 'Activo'
);

CREATE TABLE Cursos (
    id_curso SERIAL PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    sede VARCHAR(100)
);

CREATE TABLE Competencias (
    id_competencia SERIAL PRIMARY KEY,
    codigo VARCHAR(50) UNIQUE,
    nombre VARCHAR(255) NOT NULL,
    descripcion TEXT,
    tipo VARCHAR(25),
    documento_pdf VARCHAR(255)
);
CREATE TABLE Usuario_Roles (
    fk_usuario INT NOT NULL REFERENCES Usuarios(id_usuario) ON DELETE CASCADE,
    fk_rol INT NOT NULL REFERENCES Roles(id_rol) ON DELETE CASCADE,
    PRIMARY KEY (fk_usuario, fk_rol)
);

CREATE TABLE Clases (
    id_clase SERIAL PRIMARY KEY,
    nrc VARCHAR(50) UNIQUE NOT NULL,
    fk_curso INT NOT NULL REFERENCES Cursos(id_curso) ON DELETE CASCADE,
    fk_docente INT REFERENCES Usuarios(id_usuario) ON DELETE SET NULL
);

CREATE TABLE Inscripciones (
    id_inscripcion SERIAL PRIMARY KEY,
    fk_alumno INT NOT NULL REFERENCES Alumnos(id_alumno) ON DELETE CASCADE,
    fk_clase INT NOT NULL REFERENCES Clases(id_clase) ON DELETE CASCADE,
    UNIQUE (fk_alumno, fk_clase)
);

CREATE TABLE Curso_Competencia (
    id SERIAL primary key,
    fk_curso INT NOT NULL REFERENCES Cursos(id_curso) ON DELETE CASCADE,
    fk_competencia INT NOT NULL REFERENCES Competencias(id_competencia) ON DELETE CASCADE
    
);

CREATE TABLE Criterios_Desempeno (
    id_criterio SERIAL PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    fk_competencia INT NOT NULL REFERENCES Competencias(id_competencia) ON DELETE CASCADE
);

CREATE TABLE Evaluaciones (
    id_evaluacion SERIAL PRIMARY KEY,
    fk_clase INT NOT NULL REFERENCES Clases(id_clase) ON DELETE CASCADE,
    fk_alumno INT NOT NULL REFERENCES Alumnos(id_alumno) ON DELETE CASCADE,
    fk_docente_evaluador INT REFERENCES Usuarios(id_usuario) ON DELETE SET NULL,
    fk_competencia INT NOT NULL REFERENCES Competencias(id_competencia) ON DELETE RESTRICT,
    fecha_evaluacion DATE NOT NULL DEFAULT CURRENT_DATE,
    nota_final_competencia NUMERIC(5,2) CHECK (nota_final_competencia >= 0 AND nota_final_competencia <= 20),
    nivel_logro VARCHAR(50),
    comentario TEXT
);


CREATE TABLE sesiones_evaluacion (
    id_sesion SERIAL PRIMARY KEY,
    fk_clase INT NOT NULL REFERENCES Clases(id_clase) ON DELETE CASCADE,
    fk_docente_evaluador INT NOT NULL REFERENCES Usuarios(id_usuario) ON DELETE CASCADE,
    fk_evaluacion INT NOT NULL REFERENCES Evaluaciones(id_evaluacion) ON DELETE CASCADE,
    fecha_evaluacion DATE NOT NULL,
    hora_inicio TIME NOT NULL,
    hora_fin TIME NOT NULL
);

CREATE TABLE Resultados_Evaluacion (
    id_resultado SERIAL PRIMARY KEY,
    fk_evaluacion INT NOT NULL REFERENCES Evaluaciones(id_evaluacion) ON DELETE CASCADE,
    fk_criterio INT NOT NULL REFERENCES Criterios_Desempeno(id_criterio) ON DELETE RESTRICT,
    puntuacion INT NOT NULL,
    UNIQUE (fk_evaluacion, fk_criterio)
);

-- ========= PASO 3: INSERCIÓN DE DATOS DE FORMA SEGURA E INTELIGENTE =========

-- Roles
INSERT INTO Roles (nombre_rol) VALUES ('Administrador'), ('Docente');

-- Usuarios (2 docentes + admin)
INSERT INTO public.usuarios (nombre, nombre_usuario, contraseña_hash, email, codigo_docente) VALUES
('Admin General', 'admin', '$2b$12$2E5lj3GTrrQ0Vg686x9ExuYuitbG9bTnpnF6riPJAS.OWYfLxcBKa', 'admin@sistem.com', '1')
ON CONFLICT (nombre_usuario) DO NOTHING;

-- Asignar roles
INSERT INTO Usuario_Roles (fk_usuario, fk_rol)
SELECT id_usuario, (SELECT id_rol FROM Roles WHERE nombre_rol='Docente') FROM Usuarios WHERE nombre_usuario='amoreno';

INSERT INTO Usuario_Roles (fk_usuario, fk_rol)
SELECT id_usuario, (SELECT id_rol FROM Roles WHERE nombre_rol='Docente') FROM Usuarios WHERE nombre_usuario='brojas';

INSERT INTO Usuario_Roles (fk_usuario, fk_rol)
SELECT id_usuario, (SELECT id_rol FROM Roles WHERE nombre_rol='Administrador') FROM Usuarios WHERE nombre_usuario='admin';

-- Cursos
INSERT INTO Cursos (nombre, sede) VALUES
('Cálculo I', 'Campus Piura'),
('Programación Orientada a Objetos', 'Campus Piura'),
('Cálculo II', 'Campus Trujillo'),
('Programación Web', 'Campus Trujillo');

-- Competencias
INSERT INTO Competencias (codigo, nombre, descripcion, tipo) VALUES
('GEN', 'Genérica', 'Competencia genérica', 'genérica'),
('ESP', 'Específica', 'Competencia específica', 'específica');
-- Curso_Competencia (asociar cada curso con ambas competencias)
INSERT INTO Curso_Competencia (fk_curso, fk_competencia)
SELECT id_curso, id_competencia FROM Cursos, Competencias;

-- Criterios de desempeño
INSERT INTO Criterios_Desempeno (nombre, fk_competencia)
SELECT 'Análisis descriptivo', id_competencia FROM Competencias;

-- Clases
-- Trujillo (docente Alister Moreno)
INSERT INTO Clases (nrc, fk_curso, fk_docente)
VALUES 
('TR101', (SELECT id_curso FROM Cursos WHERE nombre='Cálculo II'), (SELECT id_usuario FROM Usuarios WHERE nombre_usuario='amoreno')),
('TR102', (SELECT id_curso FROM Cursos WHERE nombre='Programación Web'), (SELECT id_usuario FROM Usuarios WHERE nombre_usuario='amoreno'));

-- Piura (docente Beatriz Rojas)
INSERT INTO Clases (nrc, fk_curso, fk_docente)
VALUES 
('PI101', (SELECT id_curso FROM Cursos WHERE nombre='Cálculo I'), (SELECT id_usuario FROM Usuarios WHERE nombre_usuario='brojas')),
('PI102', (SELECT id_curso FROM Cursos WHERE nombre='Programación Orientada a Objetos'), (SELECT id_usuario FROM Usuarios WHERE nombre_usuario='brojas'));

-- Alumnos
-- 10 alumnos Trujillo
INSERT INTO Alumnos (codigo, nombres) VALUES
('20250011','Alister Vega'),('20250012','Bruno Torres'),('20250013','Camila Rojas'),
('20250014','David Flores'),('20250015','Elena Moreno'),('20250016','Fabio Gutierrez'),
('20250017','Gabriela Diaz'),('20250018','Hector Salazar'),('20250019','Isabel Luna'),('20250020','Jorge Paredes');

-- 10 alumnos Piura
INSERT INTO Alumnos (codigo, nombres) VALUES
('20250021','Karen Medina'),('20250022','Luis Ramirez'),('20250023','Mariana Ortiz'),
('20250024','Nelson Castro'),('20250025','Olga Rivas'),('20250026','Paulo Sanchez'),
('20250027','Quintin Herrera'),('20250028','Rosa Chavez'),('20250029','Sergio Valdez'),('20250030','Tatiana Silva');

-- Inscripciones
-- Trujillo
INSERT INTO Inscripciones (fk_alumno, fk_clase)
SELECT id_alumno, (SELECT id_clase FROM Clases WHERE nrc='TR101') FROM Alumnos WHERE codigo BETWEEN '20250011' AND '20250015';

INSERT INTO Inscripciones (fk_alumno, fk_clase)
SELECT id_alumno, (SELECT id_clase FROM Clases WHERE nrc='TR102') FROM Alumnos WHERE codigo BETWEEN '20250016' AND '20250020';

-- Piura
INSERT INTO Inscripciones (fk_alumno, fk_clase)
SELECT id_alumno, (SELECT id_clase FROM Clases WHERE nrc='PI101') FROM Alumnos WHERE codigo BETWEEN '20250021' AND '20250025';

INSERT INTO Inscripciones (fk_alumno, fk_clase)
SELECT id_alumno, (SELECT id_clase FROM Clases WHERE nrc='PI102') FROM Alumnos WHERE codigo BETWEEN '20250026' AND '20250030';

-- NOTA: Las tablas de evaluación quedan vacías: sesiones_evaluacion, Evaluaciones, Resultados_Evaluacion
