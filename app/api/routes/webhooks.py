from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.webhook import PipefyWebhook
from app.services.webhook_service import process_pipefy_webhook

router = APIRouter(
    prefix="/webhooks",
    tags=["Webhooks"],
)


@router.post("/pipefy/card-updated")
def process_pipefy_card_updated_route(
    webhook_data: PipefyWebhook,
    db: Session = Depends(get_db),
):
    result = process_pipefy_webhook(db, webhook_data)

    if result is None:
        raise HTTPException(
            status_code=409,
            detail="Evento já processado.",
        )

    if result == "client_not_found":
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado.",
        )

    return {
        "message": "Webhook processado com sucesso.",
        "cliente": result["client"].cliente_email,
        "status": result["client"].status,
        "prioridade": result["client"].prioridade,
    }