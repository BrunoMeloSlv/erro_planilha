import streamlit as st
import pandas as pd
import numpy as np


st.title("🔎 Detector de Erros em Planilhas")

uploaded_file = st.file_uploader(
    "Faça upload da planilha", type=["xlsx", "csv"]
)

if uploaded_file:

    # leitura do arquivo
    if uploaded_file.name.endswith("xlsx"):
        df = pd.read_excel(uploaded_file)
    else:
        df = pd.read_csv(uploaded_file)

    st.subheader("Visualização dos dados")
    st.dataframe(df)

    duplicados = df[df.duplicated()]

    st.subheader("Valores duplicados")
    st.write("Linhas com valores duplicados:", duplicados.shape[0])
    st.dataframe(duplicados)

    st.download_button(
        "Baixar duplicados",
        duplicados.to_csv(index=False),
        "duplicados.csv",
        "text/csv"
    )

    st.subheader("Valores nulos")

    nulls = df[df.isnull().any(axis=1)]

    st.write("Linhas com valores nulos:", nulls.shape[0])
    st.dataframe(nulls)

    st.download_button(
        "Baixar valores nulos",
        duplicados.to_csv(index=False),
        "valores_nulos.csv",
        "text/csv"
    )

    st.subheader("Outiliers")

    colunas_numericas = df.select_dtypes(include=np.number).columns

    coluna = st.selectbox(
        "Escolha a coluna para detectar outliers",
        colunas_numericas
    )

    Q1 = df[coluna].quantile(0.25)
    Q3 = df[coluna].quantile(0.75)

    IQR = Q3 - Q1

    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR

    outliers = df[
        (df[coluna] < limite_inferior) |
        (df[coluna] > limite_superior) 
    ]

    st.write("Outliers encontrados:", outliers.shape[0])
    st.dataframe(outliers)

    st.download_button(
        "Baixar Outliers",
        duplicados.to_csv(index=False),
        "outliers.csv",
        "text/csv"
    )

