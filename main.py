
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

