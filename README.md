# Ingestão e Busca Semântica com LangChain e PostgreSQL

## Pré-requisitos

- Python 3.10+
- Docker e Docker Compose
- API Key da OpenAI **ou** API Key do Google (Gemini)

## Configuração

### 1. Ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

### 2. Variáveis de ambiente

Copie `.env.example` para `.env` e preencha:

```bash
cp .env.example .env
```

Defina `PROVIDER=openai` ou `PROVIDER=gemini` e a respectiva API key.

### 3. PDF

Coloque o arquivo PDF na raiz do projeto com o nome `document.pdf` (ou ajuste `PDF_PATH` no `.env`).

## Execução

### 1. Subir o banco de dados

```bash
docker compose up -d
```

### 2. Ingestão do PDF

```bash
python src/ingest.py
```

### 3. Chat

```bash
python src/chat.py
```

## Exemplo de uso

```
PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
RESPOSTA: O faturamento foi de 10 milhões de reais.

PERGUNTA: Quantos clientes temos em 2024?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.
```

## Estrutura

```
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── src/
│   ├── ingest.py   # Lê PDF, divide em chunks, salva embeddings no pgVector
│   ├── search.py   # Busca semântica no banco (pode ser executado standalone)
│   └── chat.py     # CLI de chat com o usuário
├── document.pdf
└── README.md
```
