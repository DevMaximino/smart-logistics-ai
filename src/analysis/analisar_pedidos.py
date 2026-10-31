
# Importa a biblioteca Pandas
import pandas as pd

# Importa ferramentas para localizar arquivos e pastas
from pathlib import Path

# Identifica a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parents[2]

# Define o caminho do arquivo CSV
caminho_arquivo = pasta_projeto / "data" / "raw" / "pedidos.csv"

# Lê os dados do arquivo CSV
dados = pd.read_csv(caminho_arquivo)

# Exibe as primeiras cinco linhas
print("\n--- PRIMEIROS PEDIDOS ---")
print(dados.head())

# Exibe a quantidade total de registros
print("\n--- TOTAL DE PEDIDOS ---")
print(f"Total: {len(dados)}")

# Separa somente os pedidos entregues
entregues = dados[dados["status"] == "Entregue"]

# Separa somente os pedidos cancelados
cancelados = dados[dados["status"] == "Cancelado"]

# Identifica os pedidos atrasados
atrasados = entregues[
    entregues["tempo_real_entrega_min"]
    > entregues["tempo_estimado_entrega_min"]
]

# Calcula o percentual de atrasos
if len(entregues) > 0:
    percentual_atrasos = (
        len(atrasados) / len(entregues)
    ) * 100
else:
    percentual_atrasos = 0

# Apresenta os indicadores gerais
print("\n--- INDICADORES OPERACIONAIS ---")
print(f"Pedidos entregues: {len(entregues)}")
print(f"Pedidos cancelados: {len(cancelados)}")
print(f"Pedidos atrasados: {len(atrasados)}")
print(f"Taxa de atraso: {percentual_atrasos:.2f}%")

# Agrupa os pedidos entregues por região
analise_regional = entregues.groupby("regiao").agg(
    total_pedidos=("id_pedido", "count"),
    total_atrasados=(
        "tempo_real_entrega_min",
        lambda valores: (
            valores
            > entregues.loc[
                valores.index,
                "tempo_estimado_entrega_min"
            ]
        ).sum()
    )
)

# Calcula o percentual de atraso de cada região
analise_regional["percentual_atraso"] = (
    analise_regional["total_atrasados"]
    / analise_regional["total_pedidos"]
) * 100

# Ordena as regiões da maior para a menor taxa de atraso
analise_regional = analise_regional.sort_values(
    by="percentual_atraso",
    ascending=False
)

# Apresenta o resultado regional
print("\n--- ANÁLISE POR REGIÃO ---")
print(analise_regional.round(2))

# Identifica a região com maior percentual de atrasos
if not analise_regional.empty:
    regiao_critica = analise_regional.index[0]

    print("\n--- REGIÃO COM MAIOR TAXA DE ATRASO ---")
    print(f"Região: {regiao_critica}")
    print(
        "Percentual: "
        f"{analise_regional.iloc[0]['percentual_atraso']:.2f}%"
    )
