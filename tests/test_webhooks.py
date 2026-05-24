def create_test_client(client, email, valor_patrimonio):
    payload = {
        "cliente_nome": "Cliente Teste",
        "cliente_email": email,
        "tipo_solicitacao": "Atualização cadastral",
        "valor_patrimonio": valor_patrimonio,
    }

    return client.post("/clientes/", json=payload)


def test_webhook_priority_high(client):
    create_test_client(
        client,
        "alta@example.com",
        250000,
    )

    payload = {
        "event_id": "evt_high",
        "card_id": "card_123",
        "cliente_email": "alta@example.com",
        "timestamp": "2026-05-18T12:00:00Z",
    }

    response = client.post(
        "/webhooks/pipefy/card-updated",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "Processado"
    assert data["prioridade"] == "prioridade_alta"


def test_webhook_priority_normal(client):
    create_test_client(
        client,
        "normal@example.com",
        150000,
    )

    payload = {
        "event_id": "evt_normal",
        "card_id": "card_456",
        "cliente_email": "normal@example.com",
        "timestamp": "2026-05-18T12:00:00Z",
    }

    response = client.post(
        "/webhooks/pipefy/card-updated",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "Processado"
    assert data["prioridade"] == "prioridade_normal"


def test_duplicate_event_id(client):
    create_test_client(
        client,
        "duplicate@example.com",
        250000,
    )

    payload = {
        "event_id": "evt_duplicate",
        "card_id": "card_789",
        "cliente_email": "duplicate@example.com",
        "timestamp": "2026-05-18T12:00:00Z",
    }

    first_response = client.post(
        "/webhooks/pipefy/card-updated",
        json=payload,
    )

    second_response = client.post(
        "/webhooks/pipefy/card-updated",
        json=payload,
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Evento já processado."