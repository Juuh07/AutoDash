
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="AutoDash",
    page_icon=":bar_chart:",
    layout="wide"
)

st.title("AutoDash")


@st.cache_data
def carregar(arquivo) -> pd.DataFrame:
    return pd.read_excel(arquivo, engine="openpyxl")

if "arquivo" not in st.session_state:
    st.session_state.arquivo = None

if st.session_state.arquivo is None:
    arquivo = st.file_uploader(arquivo = st.file_uploader("Adicione sua planilha Excel", type=["xlsx"]))
    if arquivo is not None:
        st.session_state.arquivo = arquivo
        st.rerun

def analisar(df: pd.DataFrame) -> dict:
    analise = {
        "numericas": [],
        "datas": [],
        "categoricas": [],
        "textuais": [],
        "identificadores": []
    }

    for coluna in df.columns:
        nome = str(coluna).lower()
        dados = df[coluna]

        if ("id" in nome or nome.endswith("codigo") or nome.endswith("codigo")):
            analise["identificadores"].append(coluna)
            continue

        elif pd.api.types.is_numeric_dtype(dados):
            analise["numericas"].append(coluna)

        elif pd.api.types.is_datetime64_any_dtype(dados):
            analise ["datas"].append(coluna)

        else:
            quantidade_unicos = dados.nunique()

            if "data" in nome or "date" in nome:
                analise["datas"].append(coluna)
            
            elif quantidade_unicos <= 20:
                analise["categoricas"].append(coluna)

            else:
                analise["textuais"].append(coluna)

    return analise

if st.session_state.arquivo is not None:
    df = carregar(st.session_state.arquivo)
    resultado = analisar(df)
    st.write(resultado)

    coluna_categoria = resultado["categoricas"][0]
    coluna_valor = resultado["numericas"][0]

    dados_grafico = (df.groupby(coluna_categoria)[coluna_valor].sum().reset_index())

    fig = px.line(dados_grafico, x = coluna_categoria, y = coluna_valor, title = "Resumo por categoria")
    st.plotly_chart(fig, use_container_width = True)

    fig = px.bar(dados_grafico, x = coluna_categoria, y = coluna_valor, title = "Resumo por categoria")
    st.potly_chart(fig, use_container_width = True)
        