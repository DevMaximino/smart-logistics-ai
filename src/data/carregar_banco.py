
# Importa Pandas para ler o CSV
import pandas as pd

# Importa SQLite para criar o banco de dados
import sqlite3

# Importa Path para localizar os arquivos
from pathlib import Path

# Identifica a raiz do projeto
pasta_projeto = Path(__file__).resolve().parents[2]

# Define os caminhos dos arquivos
arquivo_csv = pasta_projeto / "data" / "raw" / "pedidos.csv"
arquivo_banco = pasta_projeto / "database" / "smart_logistics.db"

# Lê os pedidos do CSV
dados = pd.read_csv(arquivo_csv)

# Cria uma conexão com o banco SQLite
conexao = sqlite3.connect(arquivo_banco)

# Grava os pedidos em uma tabela chamada pedidos
dados.to_sql(
    "pedidos",
    conexao,
    if_exists="replace",
    index=False
)

# Consulta a quantidade de registros armazenados
resultado = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM pedidos",
    conexao
)

# Apresenta o resultado
print("Banco de dados criado com sucesso!")
print(resultado)

# Encerra a conexão
conexao.close()
