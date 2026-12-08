-- ========================================================================================
-- CREACIÓN DE LA BASE DE DATOS
-- ========================================================================================

CREATE DATABASE GemeloDigital_Sondajes;
GO

USE GemeloDigital_Sondajes;
GO

-- ========================================================================================
-- CREACIÓN DE LAS TABLAS DIMENSIÓN
-- ========================================================================================

-- Tabla Collar (Llave primaria: ID_Sondaje)
CREATE TABLE Collar (
    ID_Sondaje VARCHAR(30) NOT NULL,
    Region VARCHAR(50) NULL,
    Blanco VARCHAR(50) NULL,
    Este_m FLOAT NOT NULL,
    Norte_m FLOAT NOT NULL,
    Cota_m FLOAT NOT NULL,
    Largo_m FLOAT NOT NULL,
    Tipo_Pozo VARCHAR(30) NULL,
    Dip FLOAT NULL,
    Azimut FLOAT NULL,
    Datum VARCHAR(30) NULL,
    Proyeccion VARCHAR(30) NULL,
    Fecha_Inicio VARCHAR(30) NULL,
    Fecha_Termino VARCHAR(30) NULL,
    Ejecucion VARCHAR(50) NULL,
    CONSTRAINT PK_Collar PRIMARY KEY (ID_Sondaje)
);
GO

-- Tabla Litología (Llave Primaria: Litologia)
CREATE TABLE Litologia (
    Litologia VARCHAR(20) NOT NULL,
    Descripcion VARCHAR(100) NOT NULL,
    CONSTRAINT PK_Litologia PRIMARY KEY (Litologia)
);
GO

-- ========================================================================================
-- CREACIÓN DE LAS TABLAS DE HECHOS
-- ========================================================================================

-- Tabla Geoquímica (Llave Foránea conectada a Collar)
CREATE TABLE Geoquimica (
    ID_Sondaje VARCHAR(30) NOT NULL,
    Num_Muestra VARCHAR(50) NULL,
    Desde_m FLOAT NOT NULL,
    Hasta_m FLOAT NOT NULL,
    Cu_pct FLOAT NULL,
    CuS_pct FLOAT NULL,
    Fe_pct FLOAT NULL,
    Au_ppm FLOAT NULL,
    Ag_ppm FLOAT NULL,
    As_ppm FLOAT NULL,
    Mo_ppm FLOAT NULL,
    Pb_ppm FLOAT NULL,
    Zn_ppm FLOAT NULL,
    Tipo_Analisis VARCHAR(50) NULL,
    Laboratorio VARCHAR(50) NULL,
    CONSTRAINT FK_Geoquimica_collar FOREIGN KEY (ID_Sondaje) REFERENCES Collar (ID_Sondaje)
);
GO

-- Tabla Geología (Llave Foránea conectada a Collar y Litologia)
CREATE TABLE Geologia (
    ID_Sondaje VARCHAR(30) NOT NULL,
    Num_Muestra VARCHAR(50) NULL,
    Desde_m FLOAT NOT NULL,
    Hasta_m FLOAT NOT NULL,
    Litologia VARCHAR(20) NULL,
    Estructura_Tipo VARCHAR(30) NULL,
    Min_Tipo VARCHAR(30) NULL,
    Alteracion_Tipo VARCHAR(30) NULL,
    Estructura VARCHAR(500) NULL,
    Zona_Min VARCHAR(500) NULL,
    Alteracion VARCHAR(500) NULL,
    Mineralizacion VARCHAR(500) NULL,
    Vetillas VARCHAR(500) NULL,
    CONSTRAINT FK_Geologia_Collar FOREIGN KEY (ID_Sondaje) REFERENCES Collar (ID_Sondaje),
    CONSTRAINT FK_Geologia_Litologia FOREIGN KEY (Litologia) REFERENCES Litologia (Litologia)
);
GO