import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")
st.title("📊 Mapa de Prospectos TOC en EE.UU.")

@st.cache_data
def load_data():
    return pd.read_csv("prospectos_TOC_filtrados.csv")

df = load_data()

# Filtros
estado = st.sidebar.selectbox("Filtrar por Estado", ["Todos"] + sorted(df['Estado'].dropna().unique()))
if estado != "Todos":
    df = df[df["Estado"] == estado]

score = st.sidebar.slider("Score mínimo TOC", 0, 10, 5)
df = df[df["Score_TOC"] >= score]

st.markdown(f"### Empresas mostradas: {len(df)}")

# Mapa
fig = px.scatter_mapbox(
    df,
    lat="Lat", lon="Lon",
    hover_name="Empresa",
    hover_data=["Ciudad", "Estado", "Actividad", "Score_TOC"],
    color="Score_TOC",
    size_max=15,
    zoom=3,
    mapbox_style="open-street-map"
)
st.plotly_chart(fig, use_container_width=True)

# Tabla
st.dataframe(df)

# Descarga
st.download_button("📥 Descargar CSV", df.to_csv(index=False), file_name="prospectos_TOC.csv")
