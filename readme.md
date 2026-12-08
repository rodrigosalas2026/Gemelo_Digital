# Proyecto Paradero del Desierto (PDD) - Gemelo Digital CampaÃ±a de Sondajes

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![SQL Server](https://img.shields.io/badge/SQL_Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-0078D4?style=for-the-badge)

Prototipo de **Gemelo Digital (*Digital Twin*)** para la evaluaciÃ³n integral de campaÃ±as de exploraciÃ³n minera en el prospecto de pÃ³rfido cuprÃ­fero **Paradero del Desierto** (RegiÃ³n de Antofagasta, Chile). 

Integra DataSets de sondajes (`Collar`, `Survey`, `Lithology`, `Alteration` y `Assay`) en un flujo automatizado con **Python** y **SQL Server**, reconstruyendo trayectorias 3D (*desurveying*) y desplegando un tablero ejecutivo en **Power BI** con visualizaciÃ³n tridimensional y evaluaciÃ³n dinÃ¡mica por ley de corte (*cut-off grade*).

---

## Vistas del Tablero

### 1. Resumen de CampaÃ±a y DesempeÃ±o Operativo
![Resumen de CampaÃ±a](assets/1.Resumen_pdd.png)
* **Alcance:** `25` sondajes ejecutados (`24` de Aire Reverso en 2017 y `1` de Diamantina en 2019), `4.635,55 m` perforados, `101` dÃ­as de campaÃ±a y `4.383` muestras analizadas.
* **Control operativo:** Rendimiento medio de `45,90 m/dÃ­a`, distribuciÃ³n espacial de collares y perfil comparativo de profundidad (destacando `DDHPDD-01` con `506 m`).

### 2. CaracterizaciÃ³n GeolÃ³gica y GeometalÃºrgica
![CaracterizaciÃ³n GeolÃ³gica](assets/2.CaracterizaciÃ³n_pdd.png)
* **Controles geolÃ³gicos:** RelaciÃ³n entre metros mapeados y ley media (`1,298 % Cu`) por **Zona Mineral** y **AlteraciÃ³n Hidrotermal**.
* **Indicador metalÃºrgico:** **Solubilidad de Cobre (`35,65 %`)** (`CuS = 0,48 %`) para discriminar zonas lixiviables frente a sulfuros primarios.
* **Detalle geoquÃ­mico:** Perfil en profundidad y ranking dinÃ¡mico de interceptos de alta ley (`PEDAR-07` con `41,44 % Cu`).

### 3. Gemelo Digital 3D y EvaluaciÃ³n por Ley de Corte
![Gemelo Digital 3D](assets/3.Gemelo_pdd.png)
* **AnÃ¡lisis por ley de corte (`0,50 % Cu`):** RecÃ¡lculo dinÃ¡mico de metros sobre corte (`2.090 m`), ley media sobre corte (`2,06 % Cu`), cota techo (`1.054 m s.n.m.`) y cota piso (`438,00 m s.n.m.`).
* **VisualizaciÃ³n 3D:** Modelo espacial de sondajes renderizado con **Python (`Matplotlib 3D`)** sincronizado con la distribuciÃ³n vertical por elevaciÃ³n.

---

## Arquitectura del Flujo

1. **Ingesta ETL (`src/`):** Limpieza y carga automatizada desde Excel hacia SQL Server por medio de Script en Python (`load_data.py`, `db_pipeline.py`).
2. **Modelamiento SQL (`sql/`):** Esquema relacional (`schema.sql`) y cÃ¡lculo trigonomÃ©trico de coordenadas 3D (`queries.sql`).
3. **VisualizaciÃ³n (`powerbi/`):** Dashboard de 3 pÃ¡ginas en Power BI Desktop con medidas DAX y script grÃ¡fico en Python.

---

## Estructura del Proyecto

```text
Gem_ParDesert/
â”œâ”€â”€ assets/          # Capturas PNG del tablero
â”œâ”€â”€ data/raw/        # Bases de datos crudas (Litos.xlsx, PED_S_2016.xlsx)
â”œâ”€â”€ powerbi/         # Archivo .pbix, recursos SVG y exportaciÃ³n en PDF
â”œâ”€â”€ sql/             # Scripts DDL y vistas analÃ­ticas 3D
â”œâ”€â”€ src/             # Scripts de carga y pipeline en Python
â”œâ”€â”€ requirements.txt
â””â”€â”€ README.md
```

---

## Fuente de Datos y Nota Legal

* **Fuente:** ElaboraciÃ³n propia a partir de datos pÃºblicos extraÃ­dos de **SIGEX â€” Sernageomin (Chile)**.
* **Aviso:** La identidad corporativa (*PDD*) fue creada exclusivamente con fines de portafolio tÃ©cnico.
