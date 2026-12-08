# Proyecto Paradero del Desierto (PDD) - Gemelo Digital Campaña de Sondajes

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![SQL Server](https://img.shields.io/badge/SQL_Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-0078D4?style=for-the-badge)

Prototipo de **Gemelo Digital (*Digital Twin*)** para la evaluación integral de campañas de exploración minera en el prospecto de pórfido cuprífero **Paradero del Desierto** (Región de Antofagasta, Chile). 

Integra DataSets de sondajes (`Collar`, `Survey`, `Lithology`, `Alteration` y `Assay`) en un flujo automatizado con **Python** y **SQL Server**, reconstruyendo trayectorias 3D (*desurveying*) y desplegando un tablero ejecutivo en **Power BI** con visualización tridimensional y evaluación dinámica por ley de corte (*cut-off grade*).

---

## Vistas del Tablero

### 1. Resumen de Campaña y Desempeño Operativo
![Resumen de Campaña](assets/1.Resumen_pdd.png)
* **Alcance:** `25` sondajes ejecutados (`24` de Aire Reverso en 2017 y `1` de Diamantina en 2019), `4.635,55 m` perforados, `101` días de campaña y `4.383` muestras analizadas.
* **Control operativo:** Rendimiento medio de `45,90 m/día`, distribución espacial de collares y perfil comparativo de profundidad (destacando `DDHPDD-01` con `506 m`).

### 2. Caracterización Geológica y Geometalúrgica
![Caracterización Geológica](assets/2.Caracterización_pdd.png)
* **Controles geológicos:** Relación entre metros mapeados y ley media (`1,298 % Cu`) por **Zona Mineral** y **Alteración Hidrotermal**.
* **Indicador metalúrgico:** **Solubilidad de Cobre (`35,65 %`)** (`CuS = 0,48 %`) para discriminar zonas lixiviables frente a sulfuros primarios.
* **Detalle geoquímico:** Perfil en profundidad y ranking dinámico de interceptos de alta ley (`PEDAR-07` con `41,44 % Cu`).

### 3. Gemelo Digital 3D y Evaluación por Ley de Corte
![Gemelo Digital 3D](assets/3.Gemelo_pdd.png)
* **Análisis por ley de corte (`0,50 % Cu`):** Recálculo dinámico de metros sobre corte (`2.090 m`), ley media sobre corte (`2,06 % Cu`), cota techo (`1.054 m s.n.m.`) y cota piso (`438,00 m s.n.m.`).
* **Visualización 3D:** Modelo espacial de sondajes renderizado con **Python (`Matplotlib 3D`)** sincronizado con la distribución vertical por elevación.

---

## Arquitectura del Flujo

1. **Ingesta ETL (`src/`):** Limpieza y carga automatizada desde Excel hacia SQL Server por medio de Script en Python (`load_data.py`, `db_pipeline.py`).
2. **Modelamiento SQL (`sql/`):** Esquema relacional (`schema.sql`) y cálculo trigonométrico de coordenadas 3D (`queries.sql`).
3. **Visualización (`powerbi/`):** Dashboard de 3 páginas en Power BI Desktop con medidas DAX y script gráfico en Python.

---

## Estructura del Proyecto

## Estructura del Proyecto

```text
Gem_ParDesert/
|-- assets/          # Capturas PNG del tablero
|-- data/raw/        # Bases de datos crudas (Litos.xlsx, PED_S_2016.xlsx)
|-- powerbi/         # Archivo .pbix, recursos SVG y exportación en PDF
|-- sql/             # Scripts DDL y vistas analíticas 3D
|-- src/             # Scripts de carga y pipeline en Python
|-- requirements.txt
|-- README.md
```

---

## Fuente de Datos y Nota Legal

* **Fuente:** Elaboración propia a partir de datos públicos extraídos de **SIGEX - Sernageomin (Chile)**.
* **Aviso:** La identidad corporativa (*PDD*) fue creada exclusivamente con fines de portafolio técnico.
