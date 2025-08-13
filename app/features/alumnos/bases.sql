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

-- ========= PASO 2: CREACIÓN DE LA ESTRUCTURA DE TABLAS =========
CREATE TABLE Usuarios (
    id_usuario SERIAL PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    nombre_usuario VARCHAR(100) UNIQUE NOT NULL,
    contraseña_hash VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL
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
    descripcion TEXT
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
    fk_curso INT NOT NULL REFERENCES Cursos(id_curso) ON DELETE CASCADE,
    fk_competencia INT NOT NULL REFERENCES Competencias(id_competencia) ON DELETE CASCADE,
    PRIMARY KEY (fk_curso, fk_competencia)
);

CREATE TABLE Criterios_Desempeno (
    id_criterio SERIAL PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    fk_competencia INT NOT NULL REFERENCES Competencias(id_competencia) ON DELETE CASCADE
);

CREATE TABLE Rubricas (
    id_rubrica SERIAL PRIMARY KEY,
    fk_criterio INT NOT NULL REFERENCES Criterios_Desempeno(id_criterio) ON DELETE CASCADE,
    nivel_logro VARCHAR(100) NOT NULL,
    puntuacion NUMERIC(5, 2) NOT NULL CHECK (puntuacion >= 0),
    UNIQUE (fk_criterio, nivel_logro)
);

CREATE TABLE Evaluaciones (
    id_evaluacion SERIAL PRIMARY KEY,
    fk_inscripcion INT NOT NULL REFERENCES Inscripciones(id_inscripcion) ON DELETE CASCADE,
    fk_competencia INT NOT NULL REFERENCES Competencias(id_competencia) ON DELETE RESTRICT,
    fk_docente_evaluador INT REFERENCES Usuarios(id_usuario) ON DELETE SET NULL,
    fecha_evaluacion DATE NOT NULL DEFAULT CURRENT_DATE,
    nota_final_competencia NUMERIC(5, 2),
    comentario TEXT
);

CREATE TABLE Resultados_Evaluacion (
    id_resultado SERIAL PRIMARY KEY,
    fk_evaluacion INT NOT NULL REFERENCES Evaluaciones(id_evaluacion) ON DELETE CASCADE,
    fk_criterio INT NOT NULL REFERENCES Criterios_Desempeno(id_criterio) ON DELETE RESTRICT,
    fk_rubrica INT NOT NULL REFERENCES Rubricas(id_rubrica) ON DELETE RESTRICT,
    UNIQUE (fk_evaluacion, fk_criterio)
);


-- ========= PASO 3: INSERCIÓN DE DATOS DE FORMA SEGURA E INTELIGENTE =========

-- Insertar roles (solo Administrador y Docente, como pediste)
INSERT INTO Roles (nombre_rol) VALUES
('Administrador'),
('Docente');

-- Insertar usuarios
INSERT INTO Usuarios (nombre, nombre_usuario, contraseña_hash, email) VALUES
('Dr. Alan Turing', 'aturing', 'hash_ejemplo_1', 'alan.turing@example.com'),
('Ada Lovelace', 'alovelace', 'hash_ejemplo_2', 'ada.lovelace@example.com'),
('Admin General', 'admin', 'hash_ejemplo_3', 'admin@sistem.com');

-- Asignar roles a los usuarios (FORMA MEJORADA Y SEGURA)
-- Aquí buscamos los IDs dinámicamente en lugar de adivinarlos.
INSERT INTO Usuario_Roles (fk_usuario, fk_rol)
SELECT 
    (SELECT id_usuario FROM Usuarios WHERE nombre_usuario = 'aturing'),
    (SELECT id_rol FROM Roles WHERE nombre_rol = 'Docente');

INSERT INTO Usuario_Roles (fk_usuario, fk_rol)
SELECT 
    (SELECT id_usuario FROM Usuarios WHERE nombre_usuario = 'alovelace'),
    (SELECT id_rol FROM Roles WHERE nombre_rol = 'Docente');

INSERT INTO Usuario_Roles (fk_usuario, fk_rol)
SELECT 
    (SELECT id_usuario FROM Usuarios WHERE nombre_usuario = 'admin'),
    (SELECT id_rol FROM Roles WHERE nombre_rol = 'Administrador');

-- Insertar el resto de los datos de ejemplo...
INSERT INTO Alumnos (codigo, nombres, estado) VALUES
('20250001', 'Juan Pérez', 'Activo');

INSERT INTO Cursos (nombre, sede) VALUES
('Cálculo I', 'Campus Central'),
('Programación Orientada a Objetos', 'Campus Central');

INSERT INTO Competencias (codigo, nombre, descripcion) VALUES
('C1', 'Resolución de Problemas', 'Capacidad para identificar, analizar y solucionar problemas complejos.');

INSERT INTO Clases (nrc, fk_curso, fk_docente) VALUES
('10111', 
    (SELECT id_curso FROM Cursos WHERE nombre = 'Cálculo I'), 
    (SELECT id_usuario FROM Usuarios WHERE nombre_usuario = 'aturing')
);

INSERT INTO Inscripciones (fk_alumno, fk_clase) VALUES
((SELECT id_alumno FROM Alumnos WHERE codigo = '20250001'), (SELECT id_clase FROM Clases WHERE nrc = '10111'));

-- =======================================================================
-- FIN DEL SCRIPT
-- =======================================================================