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
│   ├── test_clients.py
│   └── test_webhooks.py
│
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
POST /clientes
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

## 2. Criar ambiente virtual

```bash
python -m venv venv
```

## 3. Ativar ambiente virtual

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

## 4. Instalar dependências

```bash
pip install -r requirements.txt
```

## 5. Executar aplicação

```bash
uvicorn app.main:app --reload
```

---

# Executando com Docker

## Build e execução

```bash
docker compose up --build
```

API disponível em:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

---

# Executando os Testes

## Localmente

```bash
pytest
```

## Dentro do Docker

```bash
docker compose exec api pytest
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

As mutations GraphQL foram estruturadas com base na documentação oficial do Pipefy, simulando:
- criação de cards (`createCard`)
- atualização de campos (`updateCardField`)

As mutations estão centralizadas em:

```text
app/graphql/mutations.py
```

---

# Testes Implementados

- criação de cliente
- prioridade alta
- prioridade normal
- bloqueio de evento duplicado

---

# Visão de Produção AWS

Em um ambiente de produção, a aplicação poderia escalar utilizando:

- API Gateway
- AWS Lambda
- Amazon RDS
- Amazon DynamoDB
- SQS para filas de webhook
- CloudWatch para observabilidade

---

# Autor

Daniel Carvalho

- LinkedIn:
- GitHub: