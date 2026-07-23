"""
Dashboard del nido sismico - version presentable.
Correr con: streamlit run app.py
Requiere: pip install plotly
"""
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine

CONEXION = "sqlite:///nido.db"

st.set_page_config(
    page_title="Nido sísmico de Bucaramanga",
    layout="wide",
)


@st.cache_data
def cargar():
    motor = create_engine(CONEXION)
    return pd.read_sql("SELECT * FROM sismos", motor, parse_dates=["fecha_hora"])


df = cargar()

st.title("Nido sísmico de Bucaramanga")
st.caption(
    "Mesa de Los Santos, Santander · "
    f"{len(df)} eventos entre {df['fecha_hora'].dt.year.min()} y "
    f"{df['fecha_hora'].dt.year.max()} · fuente: catálogo USGS"
)

mag_min = st.slider("Magnitud mínima", 0.0, 7.0, 0.0, 0.5)
datos = df[df["magnitud"].fillna(0) >= mag_min]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Eventos", len(datos))
c2.metric("Profundidad mediana", f"{datos['profundidad'].median():.0f} km")
franja = datos["profundidad"].between(140, 180).mean() * 100
c3.metric("Entre 140 y 180 km", f"{franja:.1f} %")
c4.metric("Magnitud máxima", f"{datos['magnitud'].max():.1f}")

st.divider()

izq, der = st.columns([3, 2])

with izq:
    st.subheader("Perfil de profundidad")
    st.caption("Corte vertical del terreno. Cada punto es un sismo.")
    perfil = px.scatter(
        datos,
        x="longitud",
        y="profundidad",
        color="magnitud",
        color_continuous_scale="Inferno",
        hover_data=["fecha_hora", "magnitud", "profundidad"],
        labels={
            "longitud": "Longitud",
            "profundidad": "Profundidad (km)",
            "magnitud": "Magnitud",
        },
        height=440,
    )
    perfil.update_yaxes(autorange="reversed")
    perfil.update_traces(marker={"size": 5, "opacity": 0.55})
    perfil.add_hrect(y0=140, y1=180, fillcolor="#e24b4a", opacity=0.08, line_width=0)
    perfil.update_layout(margin={"l": 0, "r": 0, "t": 10, "b": 0})
    st.plotly_chart(perfil, use_container_width=True)

with der:
    st.subheader("Epicentros")
    st.caption("Vista en superficie. Color = magnitud.")
    mapa = px.scatter_map(
        datos,
        lat="latitud",
        lon="longitud",
        color="magnitud",
        color_continuous_scale="Inferno",
        hover_data={
            "latitud": False,
            "longitud": False,
            "magnitud": ":.1f",
            "profundidad": ":.0f",
        },
        zoom=8,
        height=440,
        map_style="carto-darkmatter",
        labels={"profundidad": "Profundidad (km)"},
    )
    mapa.update_traces(marker={"size": 6, "opacity": 0.7})
    mapa.update_layout(margin={"l": 0, "r": 0, "t": 0, "b": 0})
    st.plotly_chart(mapa, use_container_width=True)

st.divider()

st.subheader("Vista 3D del nido")
st.caption("Arrastra para rotar · rueda del mouse para acercar · doble clic para reiniciar la vista.")
vol = px.scatter_3d(
    datos,
    x="longitud",
    y="latitud",
    z="profundidad",
    color="magnitud",
    color_continuous_scale="Inferno",
    hover_data=["fecha_hora", "magnitud", "profundidad"],
    labels={
        "longitud": "Longitud",
        "latitud": "Latitud",
        "profundidad": "Profundidad (km)",
        "magnitud": "Magnitud",
    },
    height=650,
)
vol.update_traces(marker={"size": 2, "opacity": 0.6})
# Profundidad hacia abajo (eje z invertido)
vol.update_scenes(zaxis_autorange="reversed")
vol.update_layout(margin={"l": 0, "r": 0, "t": 0, "b": 0})
st.plotly_chart(vol, use_container_width=True)

st.divider()

st.subheader("Distribución por profundidad")
franjas = (datos["profundidad"] // 20 * 20).value_counts().sort_index()
tabla = pd.DataFrame({"franja": franjas.index, "eventos": franjas.values})
tabla["resalte"] = tabla["franja"].between(140, 179)
barras = px.bar(
    tabla,
    x="franja",
    y="eventos",
    color="resalte",
    color_discrete_map={True: "#e24b4a", False: "#5f5e5a"},
    labels={"franja": "Profundidad (km)", "eventos": "Eventos"},
    height=320,
)
barras.update_layout(
    showlegend=False,
    margin={"l": 0, "r": 0, "t": 10, "b": 0},
    bargap=0.15,
)
st.plotly_chart(barras, use_container_width=True)