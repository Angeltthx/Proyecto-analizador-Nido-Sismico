"""
Extraccion del catalogo sismico del Nido de Bucaramanga (Mesa de Los Santos).
Fuente: USGS FDSN Event Web Service
Requisitos: pip install requests pandas
"""

import time
import requests
import pandas as pd

API = "https://earthquake.usgs.gov/fdsnws/event/1/query"

# Caja APROXIMADA sobre el nido. Ajustar segun los primeros resultados.
CAJA = {
    "minlatitude": 6.2,
    "maxlatitude": 7.4,
    "minlongitude": -73.7,
    "maxlongitude": -72.5,
}

ANIO_INICIO = 2000
ANIO_FIN = 2025


def traer_anio(anio):
    """Trae un anio de eventos. Se pagina por anio para no topar el limite
    de resultados por consulta que impone la API."""
    params = {
        "format": "geojson",
        "starttime": f"{anio}-01-01",
        "endtime": f"{anio + 1}-01-01",
        "orderby": "time-asc",
        **CAJA,
    }
    respuesta = requests.get(API, params=params, timeout=60)
    respuesta.raise_for_status()
    return respuesta.json().get("features", [])


def aplanar(feature):
    """GeoJSON viene anidado. Ojo: coordinates es [lon, lat, profundidad]."""
    props = feature["properties"]
    lon, lat, profundidad = feature["geometry"]["coordinates"]
    return {
        "id_evento": feature["id"],
        "fecha_hora": pd.to_datetime(props["time"], unit="ms", utc=True),
        "latitud": lat,
        "longitud": lon,
        "profundidad": profundidad,
        "magnitud": props.get("mag"),
        "tipo_magnitud": props.get("magType"),
        "lugar": props.get("place"),
    }


def main():
    filas = []

    for anio in range(ANIO_INICIO, ANIO_FIN + 1):
        try:
            eventos = traer_anio(anio)
        except requests.RequestException as error:
            print(f"{anio}: fallo -> {error}")
            continue

        print(f"{anio}: {len(eventos)} eventos")
        filas.extend(aplanar(evento) for evento in eventos)
        time.sleep(1)

    if not filas:
        print("No se obtuvo ningun evento. Revisa la caja de coordenadas.")
        return

    df = pd.DataFrame(filas).drop_duplicates(subset="id_evento")
    df.to_csv("sismos_nido.csv", index=False)

    print(f"\nGuardados {len(df)} eventos en sismos_nido.csv")
    print("\nDistribucion de profundidad (km):")
    print(df["profundidad"].describe())


if __name__ == "__main__":
    main()