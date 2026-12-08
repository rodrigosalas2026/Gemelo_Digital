import sqlalchemy as sa
from load_data import df_collares, df_litologia, df_geoquimica, df_geologia

# Conexión a Localhost
SERVER = "QUANTUMPC"
DATABASE = "GemeloDigital_Sondajes"
connection_url = f"mssql+pyodbc://{SERVER}/{DATABASE}?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes"
engine = sa.create_engine(connection_url, fast_executemany=True)

# Inyección directa de datos a SQL Server en orden de llaves foráneas
df_collares.to_sql(
    "Collar",
    con=engine,
    if_exists="append",
    index=False,
    dtype={"Fecha_Inicio": sa.Date(), "Fecha_Termino": sa.Date()}
)

df_litologia.to_sql("Litologia", con=engine, if_exists="append", index=False)
df_geoquimica.to_sql("Geoquimica", con=engine, if_exists="append", index=False)
df_geologia.to_sql("Geologia", con=engine, if_exists="append", index=False)

print("Datos cargados exitosamente")
