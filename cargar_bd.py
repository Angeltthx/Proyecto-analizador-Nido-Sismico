"""
Paso 2: carga del CSV a base de datos.
Requisitos: pip install sqlalchemy pandas
"""

import pandas as pd
from sqlalchemy import create_engine, text

# Una sola linea decide el motor. Para migrar a PostgreSQL, se cambia esta.
CONEXION = "sqlite:///nido.db"
# CONEXION = "postgresql+psycopg://usuario:clave@localhost:5432/nido"

TABLA = "sismos"

DDL = """
CREATE TABLE IF NOT EXISTS sismos (
    id_evento     TEXT PRIMARY KEY,
    fecha_hora    TIMESTAMP,
    latitud       DOUBLE PRECISION,
    longitud      DOUBLE PRECISION,
    profundidad   DOUBLE PRECISION,
    magnitud      DOUBLE PRECISION,
    tipo_magnitud TEXT,
    lugar         TEXT
)
"""


def main():
    df = pd.read_csv("sismos_nido.csv", parse_dates=["fecha_hora"])
    motor = create_engine(CONEXION)

    with motor.begin() as conexion:
        conexion.execute(text(DDL))

    # Carga incremental: solo se insertan los que no estan.
    existentes = pd.read_sql(f"SELECT id_evento FROM {TABLA}", motor)["id_evento"]
    nuevos = df[~df["id_evento"].isin(existentes)]

    if nuevos.empty:
        print("Sin novedades: la base ya esta al dia.")
    else:
        nuevos.to_sql(TABLA, motor, if_exists="append", index=False)
        print(f"Insertados {len(nuevos)} eventos nuevos.")

    total = pd.read_sql(f"SELECT COUNT(*) AS n FROM {TABLA}", motor)["n"][0]
    print(f"Total en base: {total}")


if __name__ == "__main__":
    main()