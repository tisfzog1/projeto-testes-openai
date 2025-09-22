```markdown
# Projeto de Geração Automática de Testes Unitários com Azure OpenAI e LangChain

Este projeto utiliza o Azure OpenAI e a biblioteca LangChain para gerar automaticamente testes unitários em Python (usando pytest) a partir do código fonte fornecido.

---

## Como usar

1. Crie um arquivo `.env` na raiz do projeto com suas credenciais do Azure OpenAI:

```

AZURE\_OPENAI\_KEY=seu\_token\_aqui
AZURE\_OPENAI\_ENDPOINT=[https://seu-endpoint.openai.azure.com/](https://seu-endpoint.openai.azure.com/)
AZURE\_OPENAI\_DEPLOYMENT=nome\_do\_deployment

````

2. Instale as dependências:

```bash
pip install -r requirements.txt
````

3. Coloque o código Python que deseja testar no arquivo `functions.py`.

4. Execute o script principal:

```bash
python agent.py
```

5. O script irá gerar um arquivo `test_functions.py` com os testes unitários baseados no código.

---

## Dependências

* Python 3.8+
* langchain-openai
* dotenv
* pytest

---

## Estrutura do Projeto

```
/agente-testes-ia
  |-- agent.py
  |-- functions.py
  |-- test_functions.py (gerado automaticamente)
  |-- .env
  |-- README.md
```

---

## Contato

Para dúvidas ou sugestões, abra uma issue ou envie um e-mail.

---

🛠️ Projeto criado para facilitar a geração automática de testes unitários com IA.