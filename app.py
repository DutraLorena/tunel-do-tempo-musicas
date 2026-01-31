import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(
    page_title="Túnel do Tempo",
    layout="centered"
)

# Estilo escuro
st.markdown("""
    <style>
        body {
            background-color: #0e1117;
            color: white;
        }
        .stApp {
            background-color: #0e1117;
        }
        h1, h2, h3, h4, h5, h6, p, label {
            color: white !important;
        }
    </style>
""", unsafe_allow_html=True)

# Título
st.title("Túnel do Tempo")
st.subheader("Explore as músicas mais populares por ano!")

# Carregar dados
df = pd.read_csv("data/top_songs.csv")

# Garantir nomes corretos das colunas
df.columns = df.columns.str.lower()

# Filtro por ano
anos = sorted(df["year"].unique())
ano_escolhido = st.selectbox("Escolha o ano:", anos, index=anos.index(1996) if 1996 in anos else 0)

df_filtrado = df[df["year"] == ano_escolhido].head(10)

# Exibir músicas
st.header(f"Músicas de {ano_escolhido}")
st.dataframe(df_filtrado[["rank", "song", "artist"]], use_container_width=True)

# Estatísticas
st.header("Estatísticas")

col1, col2, col3 = st.columns(3)
col1.metric("Total de músicas", len(df_filtrado))
col2.metric("Artistas únicos", df_filtrado["artist"].nunique_
