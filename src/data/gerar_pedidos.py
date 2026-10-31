
# Importa as ferramentas que vamos utilizar
import csv
import random
from datetime import date, timedelta

# Define uma semente para gerar dados reproduzíveis
random.seed(42)

# Define as regiões atendidas pela operação
regioes = ["Centro", "Norte", "Sul", "Leste", "Oeste"]

# Define os possíveis motivos de ocorrência
ocorrencias = [
    "Alta demanda",
    "Chuva",
    "Distancia",
    "Problema operacional"
]

# Define onde o arquivo CSV será armazenado
from pathlib import Path

pasta_projeto = Path(__file__).resolve().parents[2]
caminho_arquivo = pasta_projeto / "data" / "raw" / "pedidos.csv"

# Cria uma lista para armazenar os pedidos
pedidos = []

# Gera 50 pedidos fictícios
for numero in range(1, 51):

    # Define a data do pedido
    data_pedido = date(2026, 10, 1) + timedelta(
        days=random.randint(0, 29)
    )

    # Sorteia uma região
    regiao = random.choice(regioes)

    # Gera o tempo de preparação
    tempo_preparacao = random.randint(5, 30)

    # Define o tempo estimado de entrega
    tempo_estimado = random.randint(20, 45)

    # Simula o tempo real de entrega
    tempo_real = random.randint(15, 65)

    # Define o status do pedido
    status = random.choices(
        ["Entregue", "Cancelado"],
        weights=[90, 10]
    )[0]

    # Define se houve ocorrência
    if status == "Cancelado":
        ocorrencia = random.choice(ocorrencias)
        tempo_real = ""
    elif tempo_real > tempo_estimado:
        ocorrencia = random.choice(ocorrencias)
    else:
        ocorrencia = "Sem ocorrência"

    # Organiza as informações do pedido
    pedido = {
        "id_pedido": 1000 + numero,
        "data_pedido": data_pedido,
        "regiao": regiao,
        "tempo_preparacao_min": tempo_preparacao,
        "tempo_estimado_entrega_min": tempo_estimado,
        "tempo_real_entrega_min": tempo_real,
        "status": status,
        "ocorrencia": ocorrencia
    }

    # Adiciona o pedido à lista
    pedidos.append(pedido)

# Cria o arquivo CSV e grava os pedidos
with open(caminho_arquivo, "w", newline="", encoding="utf-8") as arquivo:

    colunas = pedidos[0].keys()

    escritor = csv.DictWriter(
        arquivo,
        fieldnames=colunas
    )

    escritor.writeheader()
    escritor.writerows(pedidos)

# Exibe uma confirmação no terminal
print("Base de pedidos criada com sucesso!")
print(f"Total de registros: {len(pedidos)}")
print(f"Arquivo salvo em: {caminho_arquivo}")
