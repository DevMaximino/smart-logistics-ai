
import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px


# 1. Configuração da página
st.set_page_config(
    page_title="Smart Logistics AI",
    page_icon="🚚",
    layout="wide"
)

# 2. Localização do banco de dados
raiz_projeto = Path(__file__).resolve().parents[2]

caminho_banco = (
    raiz_projeto / "database" / "smart_logistics.db"
)

# 3. Conexão com o SQLite
conexao = sqlite3.connect(caminho_banco)

dados = pd.read_sql_query(
    "SELECT * FROM pedidos",
    conexao
)

conexao.close()

# 4. Preparação dos dados
dados_entregues = dados[
    dados["status"] == "Entregue"
].copy()

dados_entregues["atrasado"] = (
    dados_entregues["tempo_real_entrega_min"]
    > dados_entregues["tempo_estimado_entrega_min"]
)

# 5. Título
st.title("🚚 Smart Logistics AI")
st.caption("Painel de acompanhamento de desempenho logístico")

# 6. Filtros
regioes = ["Todas"] + sorted(dados["regiao"].unique().tolist())

regiao_selecionada = st.selectbox(
    "Selecione uma região",
    regioes
)

if regiao_selecionada != "Todas":
    dados = dados[dados["regiao"] == regiao_selecionada]

    dados_entregues = dados_entregues[
        dados_entregues["regiao"] == regiao_selecionada
    ]

# 7. Indicadores principais
total_pedidos = len(dados)

total_entregues = (dados["status"] == "Entregue").sum()

total_cancelados = (dados["status"] == "Cancelado").sum()

total_atrasados = dados_entregues["atrasado"].sum()

percentual_atraso = (
    total_atrasados / total_entregues * 100
    if total_entregues > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total de pedidos", total_pedidos)
col2.metric("Entregues", total_entregues)
col3.metric("Cancelados", total_cancelados)
col4.metric("Atrasos", f"{percentual_atraso:.1f}%")

st.divider()

# 8. Gráfico de pedidos por região
st.subheader("Pedidos por região")

pedidos_regiao = (
    dados.groupby("regiao")
    .size()
    .reset_index(name="total_pedidos")
)

grafico_regiao = px.bar(
    pedidos_regiao,
    x="regiao",
    y="total_pedidos",
    title="Quantidade de pedidos por região",
    text="total_pedidos"
)

st.plotly_chart(grafico_regiao, use_container_width=True)

# 9. Gráfico de atrasos por região
st.subheader("Desempenho das entregas")

atrasos_regiao = (
    dados_entregues.groupby("regiao")
    .agg(
        total_entregues=("atrasado", "count"),
        total_atrasados=("atrasado", "sum")
    )
    .reset_index()
)

atrasos_regiao["percentual_atraso"] = (
    atrasos_regiao["total_atrasados"]
    / atrasos_regiao["total_entregues"] * 100
)

grafico_atrasos = px.bar(
    atrasos_regiao,
    x="regiao",
    y="percentual_atraso",
    title="Percentual de entregas atrasadas por região",
    text="percentual_atraso"
)

grafico_atrasos.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

st.plotly_chart(grafico_atrasos, use_container_width=True)

# 10. Tabela de indicadores regionais
st.subheader("Resumo por região")

st.dataframe(
    atrasos_regiao,
    use_container_width=True,
    hide_index=True
)

# 11. Rodapé
st.divider()
st.caption("Smart Logistics AI | Projeto de análise de dados e operações")
