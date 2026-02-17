import pandas as pd
import streamlit as st
import locale

st.set_page_config(layout="wide")
st.markdown("""
    <style>
        .block-container {
            padding-top: 1rem;
            padding-left: 2rem;
            padding-right: 2rem;
        }
    </style>
""", unsafe_allow_html=True)

locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

caminho_dados = "dados"

df_filmes = pd.read_csv(
    f"{caminho_dados}/filmes.csv",
    sep=",",
    decimal=".",
    index_col=0
)
#st.dataframe(df_filmes, hide_index=True)
#Utilizado para esconder o indice

df_filmes["Renda (R$) no ano de exibição"] = (df_filmes["Renda (R$) no ano de exibição"]).astype("int64")

df_filmes_formatado = df_filmes.style.format({
    "Público no ano de exibição": lambda x: locale.format_string("%d", x, grouping=True),
    "Renda (R$) no ano de exibição": lambda x: "R$ " + locale.format_string("%d", x, grouping=True)
})

st.sidebar.header("Filtros")
anos = sorted(df_filmes["Ano de exibição"].unique())
ano_selecionado = st.sidebar.selectbox(
    "Selecione o ano",
    anos
)
generos = df_filmes["Gênero"].unique()
generos_selecionado = st.sidebar.multiselect("Gênero", generos, default=generos)


df_filtrado = df_filmes[
    (df_filmes["Ano de exibição"] == ano_selecionado) &
    (df_filmes["Gênero"].isin(generos_selecionado))]

st.title("Análise de filmes")
col1, col2, col3 = st.columns(3)

col1.metric(
    "Quantidade de filmes", len(df_filtrado)
)
col2.metric(
    "Total de público",
    f"{df_filtrado['Público no ano de exibição'].sum():,}".replace(",", ".")
)
col3.metric(
    "Total de renda",
    "R$ " + f"{df_filtrado['Renda (R$) no ano de exibição'].sum():,}".replace(",", ".")
)

st.divider()

st.subheader("Renda por gênero")
renda_genero = (
    df_filtrado.groupby("Gênero")["Renda (R$) no ano de exibição"]
    .sum()
    .sort_values(ascending = False)
    )
st.bar_chart(renda_genero)

st.divider()

paises = df_filmes["País(es) produtor(es) da obra"].unique()
pais_selecionado = st.sidebar.multiselect("País", paises, default=paises)

df_filtrado = df_filtrado[
    df_filtrado["País(es) produtor(es) da obra"].isin(pais_selecionado)
]


st.dataframe(df_filtrado, hide_index=True)





