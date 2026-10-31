
import sqlite3
from pathlib import Path

# Localiza a raiz do projeto
raiz_projeto = Path(__file__).resolve().parents[2]

# Localiza o banco de dados
caminho_banco = raiz_projeto / "database" / "smart_logistics.db"

# Abre a conexão com o banco
conexao = sqlite3.connect(caminho_banco)

# Cria um cursor para executar comandos SQL
cursor = conexao.cursor()

# Consulta: quantidade de pedidos por status
consulta = """
SELECT
    regiao,
    COUNT(*) AS total_entregues,
    SUM(
        CASE
            WHEN tempo_real_entrega_min > tempo_estimado_entrega_min
            THEN 1
            ELSE 0
        END
    ) AS total_atrasados
FROM pedidos
WHERE status = 'Entregue'
GROUP BY regiao
ORDER BY total_atrasados DESC;
"""

# Executa a consulta
cursor.execute(consulta)

# Recupera os resultados
resultados = cursor.fetchall()

# Exibe os resultados
print("--- PEDIDOS POR STATUS ---")

for linha in resultados:
    print(f"Status: {linha[0]} | Total: {linha[1]}")

# Encerra a conexão
conexao.close()
