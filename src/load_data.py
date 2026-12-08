import pandas as pd
import numpy as np

# ====================== LECTURA Y CARGA ======================

# Ruta del archivo
archivo = "data/raw/PED_S_2016.xlsx"

print("Iniciando carga del archivo...")

# Carga de los DataSets
collares = pd.read_excel(archivo, sheet_name="Collar")
geologia = pd.read_excel(archivo, sheet_name="Mapeo Geologico de Sondajes")
litologia = pd.read_excel(archivo, sheet_name="Abreviaciones", header=1)
geoquimica = pd.read_excel(archivo, sheet_name="Geoquimica de Sondajes")

print("Datos cargados correctamente.")

# ====================== TABLA COLLARES ======================

# Selección de columnas del dataset original
columnas_collares = [
    "Región", "Blanco", "Sondaje_ID", "Este_m", "Norte_m", "Cota_m", "Largo_m",
    "Tipo pozo", "Dip", "Azimut", "Datum", "Proyección", "Fecha_inicio", "Fecha_termino", "Ejecución"
]

# Copia de las columnas del dataset original
df_collares = collares[columnas_collares].copy()
print(df_collares)

# Renombrar columnas en el DataFrame copiado
nom_col_collar = {
    "Región": "Region",
    "Blanco": "Blanco",
    "Sondaje_ID": "ID_Sondaje",
    "Este_m": "Este_m",
    "Norte_m": "Norte_m",
    "Cota_m": "Cota_m",
    "Largo_m": "Largo_m",
    "Tipo pozo": "Tipo_Pozo",
    "Dip": "Dip",
    "Azimut": "Azimut",
    "Datum": "Datum",
    "Proyección": "Proyeccion",
    "Fecha_inicio": "Fecha_Inicio",
    "Fecha_termino": "Fecha_Termino",
    "Ejecución": "Ejecucion"
}

df_collares = df_collares.rename(columns=nom_col_collar)

# Eliminar datos duplicados del DataFrame
df_collares = df_collares.drop_duplicates(subset=["ID_Sondaje"])
# print(df_collares)

# Convertir fechas a formato Date
df_collares["Fecha_Inicio"] = pd.to_datetime(df_collares["Fecha_Inicio"], dayfirst=True).dt.date
df_collares["Fecha_Termino"] = pd.to_datetime(df_collares["Fecha_Termino"], dayfirst=True).dt.date


# ====================== TABLA LITOLOGÍA ======================

# El DataSet abreviaciones presenta nombres únicos y variaciones del mismo tipo de roca. A su vez, la tabla Mapeo "Geológico dse Sondajes" presenta dos columnas con problemas de estandarización,
# La columna lito viene con varias versiones de la misma roca, mezclando caracteres en mayúsculas, minúsculas y símbolos sin formato definido como guiones y espacios, ademas de problemas de tipeo.
# Para poder clasificar correctamente las rocas en el modelo, se reelaboró por completo el DataSet de abreviaciones, eliminado duplicados y estandarizando carácteres además de reconstruir las abreviaciones de rocas (como Monzonita Diorítica y Monzodiorita por ej. )

# DataFrame Final de Litologías (Registros únicos)
lista_abrv = {
    "Litologia": [
        "Aluv", "And", "BxH(?)", "BxI(?)", "Dac", "Dio", "DioQzMznDio", "DioQz", "DS", "Grv",
        "L_Rio", "MDio", "MnzDio", "P_QzMnzDio", "P_Cr", "P_Crw", "P_Dac", "P_Dio", "P_GdtF",
        "P_Grdt", "P_GrdtF", "P_Mnz", "P_QzMnz", "P_QzDio", "QzMnzDio", "Rio", "TbAnd",
        "TbLit", "TbDac", "TbDac(?)", "TbRio", "Ton", "RxF", "S/R"
    ],

    "Descripcion": [
        "Aluvio", "Andesita", "Brecha Hidrotermal(?)", "Brecha Ignea(?)", "Dacita", "Diorita",
        "Diorita Cuarzomonzodiorita", "Diorita - Cuarzo", "Detritos Salinos", "Gravas",
        "Lava Riolitica", "Microdiorita", "Monzodiorita", "Pórfido Cuarzo Monzodioritico",
        "Pórfido Crowded", "Pórfido Granodioritico Crowded", "Pórfido Dacitico", "Porfido Dioritico",
        "Porfido Granodioritico Fino", "Porfido Granodioritico Grueso", "Porfido Granodioritico Medio",
        "Porfido Monzonitico", "Pórfido Cuarzo Monzonítico", "Pórfido Cuarzo Diorítico",
        "Cuarzo Monzodioritico Diorita", "Riolita", "Toba Andesítica", "Toba Lítica",
        "Toba Dacítica", "Toba Dacítica(?)", "Toba Riolítica", "Tonalita", "Roca de Falla", "Sin Retorno"
    ]
}

df_litologia = pd.DataFrame(lista_abrv)
print(df_litologia)

# ====================== TABLA GEOQUÍMICA ======================

# Selección de columnas del DataSet original
columnas_geoquimica = [
    "Sondaje_ID", "N° Muestra", "Desde_m", "Hasta_m",
    "Ag ppm_AA", "As ppm_AA", "Au ppm_AA", "Cu pct_AA", "CuS pct_AA", "Mo ppm_AA", "Pb ppm_AA",
    "Ag ppm_FRX", "As ppm_FRX", "Cu ppm_FRX", "Fe pct_FRX", "Mo ppm_FRX", "Pb ppm_FRX", "Zn ppm_FRX",
    "Tipo de AAnálisis ", "Laboratorio"
]

# Copia de las columnas del dataset original
df_geoquimica = geoquimica[columnas_geoquimica].copy()

# Renombrar columnas en el DataFrame copiado
nom_col_geoquimica = {
    "Sondaje_ID": "ID_Sondaje",
    "N° Muestra": "Num_Muestra",
    "Desde_m": "Desde_m",
    "Hasta_m": "Hasta_m",

    "Ag ppm_AA": "Ag_ppm(AA)", 
    "As ppm_AA": "As_ppm(AA)", 
    "Au ppm_AA": "Au_ppm(AA)", 
    "Cu pct_AA": "Cu_pct(AA)", 
    "CuS pct_AA": "CuS_pct(AA)", 
    "Mo ppm_AA": "Mo_ppm(AA)", 
    "Pb ppm_AA": "Pb_ppm(AA)",

    "Ag ppm_FRX": "Ag_ppm(FRX)", 
    "As ppm_FRX": "As_ppm(FRX)", 
    "Cu ppm_FRX": "Cu_ppm(FRX)", 
    "Fe pct_FRX": "Fe_pct(FRX)", 
    "Mo ppm_FRX": "Mo_ppm(FRX)", 
    "Pb ppm_FRX": "Pb_ppm(FRX)", 
    "Zn ppm_FRX": "Zn_ppm(FRX)",

    "Tipo de AAnálisis ": "Tipo_Analisis", 
    "Laboratorio": "Laboratorio"
}

df_geoquimica = df_geoquimica.rename(columns=nom_col_geoquimica)
print(df_geoquimica.head())

# Eliminación de espacios en blanco y transformación de valores (S/A)
columnas_leyes = [
    "Ag_ppm(AA)", "As_ppm(AA)", "Au_ppm(AA)", "Cu_pct(AA)", "CuS_pct(AA)", "Mo_ppm(AA)", "Pb_ppm(AA)",
    "Ag_ppm(FRX)", "As_ppm(FRX)", "Cu_ppm(FRX)", "Fe_pct(FRX)", "Mo_ppm(FRX)", "Pb_ppm(FRX)", "Zn_ppm(FRX)"
]

for col in columnas_leyes:

    df_geoquimica[col] = df_geoquimica[col].astype(str).str.strip()
    df_geoquimica[col] = df_geoquimica[col].replace(["S/A", "nan"], np.nan)

    print(df_geoquimica)

# Conversión de valores con signo menor que (<)
    menor_que = df_geoquimica[col].str.contains("<", na=False)

    df_geoquimica[col] = df_geoquimica[col].str.replace("<", "", regex=False)
    df_geoquimica[col] = pd.to_numeric(df_geoquimica[col], errors='coerce')
    df_geoquimica.loc[menor_que, col] = df_geoquimica.loc[menor_que, col] / 2

# Estadística descriptiva de las leyes

print(df_geoquimica[columnas_leyes].describe())

# Nota del AED: Al ver las estadísticas descriptivas de las columnas Cu_pct(AA) se observó un valor máximo anómalo (403.0) ya que al ser en porcentaje, el mayor valor
# que podría alcanzar sería de 79.8% (calcocita), mientras que la columna de datos adyacente (CuS_pct(AA)), presenta los mismos valores divididos por 10.000. Además
# al analizar con mayor detalle la columna, fueron varios los datos que superaron el 100%. Por lo tanto, la columna Cu_pct(AA) se encuentra mal estiquetada desde el origen, 
# ya que los valores que contiene representan esa cantidad en partes por millón (ppm) y no en porcentaje (pct) como indica el DataSet original.

# Renombramiento de la columna Cu_pct(AA) a Cu_ppm(AA)
df_geoquimica = df_geoquimica.rename(columns={"Cu_pct(AA)": "Cu_ppm(AA)"})
print(df_geoquimica.columns)

# Normalización de leyes y etiquetas de leyes

# Para dejar el DataSet en un formato acorde, los elementos principales como Cu, CuS y Fe se dejaron en pct mientras que, el resto de elementos se dejó en ppm (elementos traza).
# Además se fusionaron columnas de los distintos análisis pero con igual unidades.
df_geoquimica["Ag_ppm"] = df_geoquimica["Ag_ppm(AA)"].fillna(df_geoquimica["Ag_ppm(FRX)"])
df_geoquimica["As_ppm"] = df_geoquimica["As_ppm(AA)"].fillna(df_geoquimica["As_ppm(FRX)"]) 
df_geoquimica["Mo_ppm"] = df_geoquimica["Mo_ppm(AA)"].fillna(df_geoquimica["Mo_ppm(FRX)"])
df_geoquimica["Pb_ppm"] = df_geoquimica["Pb_ppm(AA)"].fillna(df_geoquimica["Pb_ppm(FRX)"])

# Normalización del Cu_ppm(AA) con Cu_ppm(FRX) y conversión a pct
df_geoquimica["Cu_pct"] = df_geoquimica["Cu_ppm(AA)"].fillna(df_geoquimica["Cu_ppm(FRX)"]) / 10000

# Estandarización de nombres de columnas que no tienen par
df_geoquimica["Au_ppm"] = df_geoquimica["Au_ppm(AA)"]
df_geoquimica["CuS_pct"] = df_geoquimica["CuS_pct(AA)"]
df_geoquimica["Fe_pct"] = df_geoquimica["Fe_pct(FRX)"]
df_geoquimica["Zn_ppm"] = df_geoquimica["Zn_ppm(FRX)"]

df_geoquimica = df_geoquimica[
    ["ID_Sondaje", "Num_Muestra", "Desde_m", "Hasta_m",
    "Cu_pct", "CuS_pct", "Fe_pct",
    "Au_ppm", "Ag_ppm", "As_ppm", "Mo_ppm", "Pb_ppm", "Zn_ppm",
    "Tipo_Analisis", "Laboratorio"]
]

print(df_geoquimica)
print(df_geoquimica.describe().round(2))

# ====================== TABLA GEOLOGÍA ======================

# Verificación del tipo de datos, valores no nulos y tamaño del DataSet "Mapeo Geológico de Sondajes"
print(geologia)
print(geologia.info())
print(geologia.shape)

# Selección de columnas
# Se elimnó del DataFrame final las columnas Tipo de Pozo y Blanco por ser redundates en la tabla de Geoquímica.
# Se eliminó la columna Litología por ser redundante con la columna Lito que será la llave foránea con el DataFrame de Litología.
# Se eliminó la columna observaciones por presentan 34 datos de 4602.
columnas_geologia = [
    "Sondaje_ID", "N° Muestra", "Desde_m", "Hasta_m",
    "Lito", "Estructura", "Zona Mineralizada", "Alteración",
    "Mineralización", "Vetillas"
]

# Copia y creación del DataFrame Geología
df_geologia = geologia[columnas_geologia].copy()

# Renombrado y estandarización de columnas
nom_col_geologia = {
    "Sondaje_ID": "ID_Sondaje", 
    "N° Muestra": "Num_Muestra", 
    "Desde_m": "Desde_m", 
    "Hasta_m": "Hasta_m",
    "Lito": "Litologia",
    "Estructura": "Estructura",
    "Zona Mineralizada": "Zona_Min", 
    "Alteración": "Alteracion",
    "Mineralización": "Mineralizacion",
    "Vetillas": "Vetillas"

}

df_geologia =df_geologia.rename(columns=nom_col_geologia)

# Eliminación de espacios en el DF
col_clean = [
    "ID_Sondaje", "Litologia", "Estructura",
    "Zona_Min", "Alteracion", "Mineralizacion", "Vetillas"
]

for col in col_clean:
    df_geologia[col] = df_geologia[col].str.strip()

print(df_geologia.head(5))

# Verificación de valores únicos
print(df_geologia["Litologia"].unique())

# Corrección y estandarización de la columna Litología con el DataFrame Litología
lito_corregido = {
    # Brechas
    "BxH?": "BxH(?)",
    "BxI?": "BxI(?)",
    
    # Dioritas y Detritos
    "Dio- Qz Mzn": "DioQzMznDio",
    "Dio-qz": "DioQz",
    "Ds": "DS",
    
    # Lavas y Microdioritas
    "Lava riolítica": "L_Rio",
    "LRio": "L_Rio",
    "Mdio": "MDio",
    "MicrD": "MDio",
    "MicroD": "MDio",
    "Microdiorita": "MDio",
    
    # Monzodioritas
    "Mnz": "MnzDio",
    
    # Pórfidos Cuarzo Monzodioríticos (Agrupados según tu imagen)
    "P.QzMnz": "P_QzMnzDio",
    "QzMnz": "P_QzMnzDio",
    "Qz Mnzd": "P_QzMnzDio",
    "Qz-Mnzd": "P_QzMnzDio",
    "Qz Mnzd- Dio": "P_QzMnzDio",
    "Qz monzodiorita": "P_QzMnzDio",
    "Qz Mzd": "P_QzMnzDio",
    
    # Pórfidos Cuarzo Monzoníticos
    "Qz Mnz": "P_QzMnz",
    "Qz-Mnz": "P_QzMnz",
    
    # Otros Pórfidos
    "PCr": "P_Cr",
    "PCrw": "P_Crw",
    "Pdac": "P_Dac",
    "PDac": "P_Dac",
    "PDio": "P_Dio",
    "PGdtF": "P_GdtF",
    "PGrdt": "P_Grdt",
    "PGrdtF": "P_GrdtF",
    "PgrdtF": "P_GrdtF",
    "Pgrdtf": "P_GrdtF",
    "Pmonz": "P_Mnz",
    "Qz-Dio": "P_QzDio",
    
    # Cuarzo Monzodiorita Diorita
    "QzMnz/Dio": "QzMnzDio",
    "Qzmon": "QzMnzDio",
    
    # Tobas y Roca de Falla
    "TAnd": "TbAnd",
    "TbA": "TbAnd",
    "TbL": "TbLit",
    "Tdac": "TbDac",
    "Toba dacítica": "TbDac",
    "Tbdac?": "TbDac(?)",
    "TbDac?": "TbDac(?)",
    "Tbr": "TbRio",
    "Toba Riolítica": "TbRio",
    "Toba Riolitica": "TbRio",
    "Toba riolítica": "TbRio",
    "Rx. Falla": "RxF"
}

df_geologia["Litologia"] = df_geologia["Litologia"].replace(lito_corregido)
print(df_geologia["Litologia"].unique())

# Auditoría de columnas restantes
col_auditoria = ["ID_Sondaje", "Estructura", "Zona_Min", "Alteracion", "Mineralizacion", "Vetillas"]

for col in col_auditoria:
    print(df_geologia[col].unique())

# La auditoría mostró que las columnas analizadas presentan textos largos difíciles de clasificar,
# ya que presentan cientos de variantes. Por lo que la estrategia de clasificación se basó en extraer
# la categoría dominante. Por ej., para la columna Estrcutura, si sus elementos dice "falla", "fx", "falkla"
# o "fracturas", la fila se clasificará como Falla.

# Categorización columna Estructura
df_geologia["Estructura_Tipo"] = pd.Series(dtype=str)
df_geologia.loc[df_geologia["Estructura"].str.contains("frac|frx|frat", case=False, na=False), "Estructura_Tipo"] = "Fractura"
df_geologia.loc[df_geologia["Estructura"].str.contains("veta|vetilleo", case=False, na=False), "Estructura_Tipo"] = "Veta"
df_geologia.loc[df_geologia["Estructura"] == "S/R", "Estructura_Tipo"] = "Sin Retorno"
df_geologia.loc[df_geologia["Estructura"].str.contains("falla|fx|falkla|zf", case=False, na=False), "Estructura_Tipo"] = "Falla"

print(df_geologia["Estructura_Tipo"].unique())

# Categorización columna Zona_Min
df_geologia["Min_Tipo"] = pd.Series(dtype=str)
df_geologia.loc[df_geologia["Zona_Min"].str.contains("estér|ester", case=False, na=False), "Min_Tipo"] = "Estéril"
df_geologia.loc[df_geologia["Zona_Min"].str.contains("no obs", case=False, na=False), "Min_Tipo"] = "No Observado"
df_geologia.loc[df_geologia["Zona_Min"] == "S/R", "Min_Tipo"] = "Sin Retorno"
df_geologia.loc[df_geologia["Zona_Min"].str.contains("lix", case=False, na=False), "Min_Tipo"] = "Lixiviado"
df_geologia.loc[df_geologia["Zona_Min"].str.contains("mix", case=False, na=False), "Min_Tipo"] = "Mixto"
df_geologia.loc[df_geologia["Zona_Min"].str.contains("prim|presencia de py|presencia relativa de py", case=False, na=False), "Min_Tipo"] = "Sulfuros Primarios"

print(df_geologia["Min_Tipo"].unique())

# Categorización columna Alteracion
df_geologia["Alteracion_Tipo"] = pd.Series(dtype=str)
df_geologia.loc[df_geologia["Alteracion"].str.contains("no obs", case=False, na=False), "Alteracion_Tipo"] = "No Observado"
df_geologia.loc[df_geologia["Alteracion"] == "S/R", "Alteracion_Tipo"] = "Sin Retorno"
df_geologia.loc[df_geologia["Alteracion"].str.contains("sup", case=False, na=False), "Alteracion_Tipo"] = "Supérgena"
df_geologia.loc[df_geologia["Alteracion"].str.contains("arc|arg", case=False, na=False), "Alteracion_Tipo"] = "Argílica"
df_geologia.loc[df_geologia["Alteracion"].str.contains("bio|bt|pot|kfeld|feld", case=False, na=False), "Alteracion_Tipo"] = "Potásica"
df_geologia.loc[df_geologia["Alteracion"].str.contains("clo|epi|prop|calc", case=False, na=False), "Alteracion_Tipo"] = "Propilítica"
df_geologia.loc[df_geologia["Alteracion"].str.contains("ser|fíl|fil|qs|síl|sil", case=False, na=False), "Alteracion_Tipo"] = "Fílica"

print(df_geologia["Alteracion_Tipo"].unique())

# DataFrame final
df_geologia = df_geologia[
    ["ID_Sondaje", "Num_Muestra", "Desde_m", "Hasta_m", 
    "Litologia", "Estructura_Tipo", "Min_Tipo", "Alteracion_Tipo",
    "Estructura", "Zona_Min", "Alteracion", "Mineralizacion", "Vetillas"]
]

print(df_geologia.head(5))
print(df_geologia.info())