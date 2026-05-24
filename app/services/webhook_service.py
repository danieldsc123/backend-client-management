from sqlalchemy.orm import Session

from app.repositories.client_repository import get_client_by_email
from app.repositories.client_repository import update_client_status
from app.repositories.webhook_repository import create_processed_event
from app.repositories.webhook_repository import get_event_by_event_id
from app.schemas.webhook import PipefyWebhook
from app.services.pipefy_service import build_update_card_payload


def calculate_priority(valor_patrimonio: float) -> str:
    if valor_patrimonio >= 200000:
        return "prioridade_alta"

    return "prioridade_normal"


def process_pipefy_webhook(
    db: Session,
    webhook_data: PipefyWebhook,
):
    existing_event = get_event_by_event_id(
        db,
        webhook_data.event_id,
    )

    if existing_event:
        return None

    client = get_client_by_email(
        db,
        webhook_data.cliente_email,
    )

    if not client:
        return "client_not_found"

    prioridade = calculate_priority(client.valor_patrimonio)

    updated_client = update_client_status(
        db,
        client,
        "Processado",
        prioridade,
    )

    create_processed_event(db, webhook_data.event_id)

    status_payload = build_update_card_payload(
        webhook_data.card_id,
        "status",
        "Processado",
    )

    priority_payload = build_update_card_payload(
        webhook_data.card_id,
        "prioridade",
        prioridade,
    )

    return {
        "client": updated_client,
        "status_payload": status_payload,
        "priority_payload": priority_payload,
    }