import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# Carrega variáveis do .env
load_dotenv()

# Cria o cliente Azure OpenAI
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
)

# Lê o código Python a ser testado
with open("functions.py", "r", encoding="utf-8") as f:
    codigo = f.read()

# Monta o prompt para geração dos testes
prompt = f"""
Gere um arquivo de testes unitários usando pytest com base no código abaixo.

Requisitos:
- O nome do arquivo será test_functions.py
- Inicie com `import pytest`
- Teste todas as funções
- Inclua pelo menos um teste que falhe
- Apenas o código, sem explicações

Código:
```python
{codigo}
"""
#Chama o modelo para gerar a resposta
response = client.chat.completions.create(
model= "gpt-35-turbo",
messages=[
{"role": "user", "content": prompt}
],
temperature=0,
)
saida = response.choices[0].message.content

print("Resposta do modelo:\n")
print(saida)

#Salva a saída em arquivo de testes
with open("test_functions.py", "w", encoding="utf-8") as f:
    f.write(saida)
    print("\n 👀Testes gerados com sucesso e salvos em test_functions.py")