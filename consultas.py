"""
Paso 3: consultas SQL sobre el nido.
"""

import pandas as pd
from sqlalchemy import create_engine

CONEXION = "sqlite:///nido.db"
motor = create_engine(CONEXION)

CONSULTAS = {
    "Eventos por anio": """
        SELECT CAST(strftime('%Y', fecha_hora) AS INTEGER) AS anio,
               COUNT(*) AS eventos,
               ROUND(AVG(profundidad), 1) AS prof_media
        FROM sismos
        GROUP BY anio
        ORDER BY anio
    """,
    "Concentracion en la franja del nido": """
        SELECT
            SUM(CASE WHEN profundidad BETWEEN 140 AND 180 THEN 1 ELSE 0 END) AS en_franja,
            COUNT(*) AS total,
            ROUND(100.0 * SUM(CASE WHEN profundidad BETWEEN 140 AND 180 THEN 1 ELSE 0 END)
                  / COUNT(*), 1) AS porcentaje
        FROM sismos
    """,
    "Distribucion por franja de profundidad": """
        SELECT (CAST(profundidad / 20 AS INTEGER) * 20) AS franja_km,
               COUNT(*) AS eventos
        FROM sismos
        GROUP BY franja_km
        ORDER BY franja_km
    """,
    "Los diez mas fuertes": """
        SELECT date(fecha_hora) AS fecha, magnitud, ROUND(profundidad, 1) AS prof, lugar
        FROM sismos
        WHERE magnitud IS NOT NULL
        ORDER BY magnitud DESC
        LIMIT 10
    """,
}


def main():
    for titulo, sql in CONSULTAS.items():
        print(f"\n=== {titulo} ===")
        print(pd.read_sql(sql, motor).to_string(index=False))


if __name__ == "__main__":
    main()