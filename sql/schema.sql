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
    Fecha_Inicio DATE NULL,
    Fecha_Termino DATE NULL,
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

-- ========================================================================================
-- CREACIÓN DE VISTAS PARA MODELO DE POWER BI
-- ========================================================================================

-- Vista 1: Dimensión Collar con días de perforación y año de campaña calculados
CREATE OR ALTER VIEW vw_Collar_Completo AS
SELECT 
    ID_Sondaje,
    Region,
    Blanco,
    Este_m,
    Norte_m,
    Cota_m,
    Largo_m,
    Tipo_Pozo,
    Dip,
    Azimut,
    Datum,
    Proyeccion,
    Fecha_Inicio,
    Fecha_Termino,
    DATEDIFF(DAY, Fecha_Inicio, Fecha_Termino) + 1 AS Dias_Perforacion,
    YEAR(Fecha_Inicio) AS Anio_Campana,
    Ejecucion
FROM Collar;
GO

-- Vista 2: Hechos Geoquímica con coordenadas 3D precalculadas (Desurvey lineal)
CREATE OR ALTER VIEW vw_Trazas_Geoquimica_3D AS
SELECT 
    Q.ID_Sondaje,
    Q.Num_Muestra,
    Q.Desde_m,
    Q.Hasta_m,
    ROUND(Q.Hasta_m - Q.Desde_m, 2) AS Largo_Tramo_m,
    Q.Cu_pct,
    Q.CuS_pct,
    Q.Fe_pct,
    Q.Au_ppm,
    Q.Ag_ppm,
    Q.As_ppm,
    Q.Mo_ppm,
    Q.Pb_ppm,
    Q.Zn_ppm,
    Q.Tipo_Analisis,
    Q.Laboratorio,
    ROUND(C.Este_m  + Q.Desde_m * COS(RADIANS(ABS(C.Dip))) * SIN(RADIANS(C.Azimut)), 1) AS X1,
    ROUND(C.Norte_m + Q.Desde_m * COS(RADIANS(ABS(C.Dip))) * COS(RADIANS(C.Azimut)), 1) AS Y1,
    ROUND(C.Cota_m  - Q.Desde_m * SIN(RADIANS(ABS(C.Dip))), 1) AS Z1,
    ROUND(C.Este_m  + Q.Hasta_m * COS(RADIANS(ABS(C.Dip))) * SIN(RADIANS(C.Azimut)), 1) AS X2,
    ROUND(C.Norte_m + Q.Hasta_m * COS(RADIANS(ABS(C.Dip))) * COS(RADIANS(C.Azimut)), 1) AS Y2,
    ROUND(C.Cota_m  - Q.Hasta_m * SIN(RADIANS(ABS(C.Dip))), 1) AS Z2
FROM Geoquimica Q
INNER JOIN Collar C 
    ON Q.ID_Sondaje = C.ID_Sondaje;
GO
