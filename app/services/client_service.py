from sqlalchemy.orm import Session

from app.repositories.client_repository import create_client
from app.repositories.client_repository import get_client_by_email
from app.schemas.client import ClientCreate
from app.services.pipefy_service import build_create_card_payload


def create_new_client(
    db: Session,
    client_data: ClientCreate,
):
    existing_client = get_client_by_email(
        db,
        client_data.cliente_email,
    )

    if existing_client:
        return None

    client = create_client(db, client_data)
    pipefy_payload = build_create_card_payload(client)

    return {
        "client": client,
        "pipefy_payload": pipefy_payload,
    }