-- ========================================================================================
-- CONSULTAS A BASE DE DATOS GEMELO DIGITAL PARADERO DEL DESIERTO
-- ========================================================================================

USE GemeloDigital_Sondajes;
GO

-- ========================================================================================
-- VALIDACIÓN DE CARGA GENERAL (CONTEO DE FILAS)
-- ========================================================================================

SELECT 'Collar' AS Tabla, COUNT(*) AS Total_Registros FROM Collar
UNION ALL
SELECT 'Litologia', COUNT(*) FROM Litologia
UNION ALL
SELECT 'Geoquimica', COUNT(*) FROM Geoquimica
UNION ALL
SELECT 'Geologia', COUNT(*) FROM Geologia;
GO

-- ========================================================================================
-- AUDITORÍA DE TEXTOS Y CATEGORÍAS DE TABLA GEOLOGÍA
-- ========================================================================================

SELECT
    Alteracion_Tipo,
    COUNT(*) AS Cantidad,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Geologia), 2) AS Porcentaje
FROM Geologia
GROUP BY Alteracion_Tipo
ORDER BY Cantidad DESC;
GO

-- ========================================================================================
-- CONTROL DE LEYES MÁXIMAS Y MÍNIMAS DE TABLA GEOQUÍMICA
-- ========================================================================================

SELECT
    COUNT(*) AS Total_Muestras,
    ROUND(MIN(Cu_pct), 4) AS Min_Cu,
    ROUND(MAX(Cu_pct), 4) AS Max_Cu,
    ROUND(AVG(Cu_pct), 4) AS Promedio_Cu,
    ROUND(MAX(CuS_pct), 4) AS Max_Cu_Soluble
FROM Geoquimica;
GO

-- ========================================================================================
-- VALIDACIÓN GEOMÉTRICA CRUCE TABLA COLLAR - GEOLOGÍA
-- ========================================================================================

SELECT TOP 500
    G.ID_Sondaje,
    C.Este_m,
    C.Norte_m,
    G.Desde_m,
    G.Hasta_m,
    G.Litologia,
    G.Alteracion_Tipo
FROM Geologia G
INNER JOIN Collar C 
    ON G.ID_Sondaje = C.ID_Sondaje
INNER JOIN Litologia L
    ON G.Litologia = L.Litologia
ORDER BY G.ID_Sondaje, G.Desde_m;
GO



