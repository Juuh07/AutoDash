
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

arquivo = st.file_uploader("Adicione sua planilha Excel", type=["xlsx"])

if arquivo is not None:
    df = carregar(arquivo)
    resultado = analisar(df)
    st.write(resultado)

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
        dados= df[coluna]

        if ("id" in nome or nome.endswith("codigo") or nome.endswith("codigo")):
            analise["identificadores"].append(coluna)
            continue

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

        