"""
Paso 4: dashboard del nido sismico.
Correr con: streamlit run app.py
"""

import pandas as pd
import streamlit as st
from sqlalchemy import create_engine

CONEXION = "sqlite:///nido.db"

st.set_page_config(page_title="Nido sismico de Bucaramanga", layout="wide")


@st.cache_data
def cargar():
    motor = create_engine(CONEXION)
    return pd.read_sql("SELECT * FROM sismos", motor, parse_dates=["fecha_hora"])


df = cargar()

st.title("Nido sismico de Bucaramanga")
st.caption("Mesa de Los Santos, Santander. Fuente: catalogo USGS.")

mag_min = st.slider("Magnitud minima", 0.0, 7.0, 0.0, 0.5)
datos = df[df["magnitud"].fillna(0) >= mag_min]

col1, col2, col3 = st.columns(3)
col1.metric("Eventos", len(datos))
col2.metric("Profundidad mediana", f"{datos['profundidad'].median():.0f} km")
en_franja = datos["profundidad"].between(140, 180).mean() * 100
col3.metric("Entre 140 y 180 km", f"{en_franja:.1f} %")

st.subheader("Distribucion por profundidad")
franjas = (datos["profundidad"] // 20 * 20).value_counts().sort_index()
st.bar_chart(franjas)

st.subheader("Epicentros")
st.map(datos, latitude="latitud", longitude="longitud", size=3)

st.subheader("Eventos por anio")
st.line_chart(datos.groupby(datos["fecha_hora"].dt.year).size())