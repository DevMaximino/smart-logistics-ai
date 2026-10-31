
import os
from google import genai

# Recupera a chave configurada no terminal
chave_api = os.getenv("GEMINI_API_KEY")

# Verifica se a chave está disponível
if not chave_api:
    raise ValueError("Chave GEMINI_API_KEY não encontrada.")

# Inicializa o cliente Gemini
cliente = genai.Client(api_key=chave_api)

# Envia uma solicitação ao modelo
resposta = cliente.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explique em português, em duas frases, como a IA pode ajudar na análise logística dentro do ecossistema do ifood."
)

# Exibe a resposta
print(resposta.text)
