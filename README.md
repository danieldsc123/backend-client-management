# Client Management API

API backend desenvolvida para o desafio técnico de Desenvolvedor Backend, com foco em gerenciamento de clientes, processamento de webhooks e simulação de integração com Pipefy via GraphQL.

---

# Tecnologias Utilizadas

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Docker
- Pytest
- Pydantic

---

# Arquitetura do Projeto

```bash
backend-client-management/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── clients.py
│   │       └── webhooks.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── client.py
│   │   └── webhook_event.py
│   │
│   ├── schemas/
│   │   ├── client.py
│   │   └── webhook.py
│   │
│   ├── repositories/
│   │   ├── client_repository.py
│   │   └── webhook_repository.py
│   │
│   ├── services/
│   │   ├── client_service.py
│   │   ├── webhook_service.py
│   │   └── pipefy_service.py
│   │
│   ├── graphql/
│   │   └── mutations.py
│   │
│   └── main.py
│
├── tests/
│   ├── conftest.py
│   ├── test_clients.py
│   └── test_webhooks.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# Funcionalidades

## Criação de Cliente

Endpoint:

```http
POST /clientes/
```

Fluxo:
- validação de dados
- persistência no banco local
- simulação de mutation GraphQL `createCard`
- status inicial `Aguardando Análise`

---

## Processamento de Webhook

Endpoint:

```http
POST /webhooks/pipefy/card-updated
```

Fluxo:
- validação de idempotência
- busca de cliente por e-mail
- cálculo de prioridade
- atualização de status
- simulação de mutation GraphQL `updateCardField`

---

# Regras de Negócio

## Prioridade

- `valor_patrimonio >= 200000`
→ `prioridade_alta`

- `valor_patrimonio < 200000`
→ `prioridade_normal`

---

# Idempotência

Eventos de webhook são controlados através do `event_id`, impedindo reprocessamento de eventos duplicados.

---

# Como Rodar Localmente

## 1. Clonar repositório

```bash
git clone <repo_url>
```

---

## 2. Criar ambiente virtual

```bash
python -m venv venv
```

---

## 3. Ativar ambiente virtual

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

---

## 4. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 5. Executar aplicação

```bash
uvicorn app.main:app --reload
```

---

# Executando com Docker

## Build e execução

```bash
docker compose up -d --build
```

---

## API disponível em

```text
http://localhost:8000
```

---

## Documentação Swagger

```text
http://localhost:8000/docs
```

---

# Executando os Testes

## Localmente

```bash
pytest
```

---

## Dentro do Docker

```bash
docker compose exec api pytest
```

---

# Resultado dos Testes

```bash
4 passed
```

---

# Exemplos de Requisição

## Criar Cliente

```bash
curl -X POST "http://127.0.0.1:8000/clientes/" \
-H "Content-Type: application/json" \
-d '{
  "cliente_nome": "João Silva",
  "cliente_email": "joao.silva@example.com",
  "tipo_solicitacao": "Atualização cadastral",
  "valor_patrimonio": 250000
}'
```

---

## Webhook Pipefy

```bash
curl -X POST "http://127.0.0.1:8000/webhooks/pipefy/card-updated" \
-H "Content-Type: application/json" \
-d '{
  "event_id": "evt_124",
  "card_id": "card_456",
  "cliente_email": "joao.silva@example.com",
  "timestamp": "2026-05-18T12:00:00Z"
}'
```

---

# Integração GraphQL Pipefy

As mutations GraphQL foram estruturadas seguindo a sintaxe oficial da documentação pública do Pipefy.

A aplicação simula:
- criação de cards utilizando `createCard`
- atualização de campos utilizando `updateCardField`

As mutations e payloads foram desacoplados da regra de negócio e centralizados em:

```text
app/graphql/mutations.py
app/services/pipefy_service.py
```

---

# Testes Implementados

- criação de cliente
- processamento de webhook
- regra de prioridade alta
- regra de prioridade normal
- bloqueio de evento duplicado
- validação de idempotência

---

# Visão de Produção AWS

Em um ambiente de produção, essa arquitetura poderia escalar utilizando:

- API Gateway para gerenciamento das requisições HTTP
- AWS Lambda para processamento serverless
- Amazon RDS para persistência relacional
- Amazon DynamoDB para controle rápido de eventos idempotentes
- Amazon SQS para filas de webhook
- CloudWatch para logs e observabilidade

---

# Melhorias Futuras

- autenticação JWT
- integração real com API do Pipefy
- PostgreSQL em produção
- CI/CD com GitHub Actions
- observabilidade e métricas
- retry automático para webhooks

---

# Autor

Daniel Carvalho

- LinkedIn: https://www.linkedin.com/in/daniel-dscarvalho/
- GitHub: https://github.com/danieldsc123