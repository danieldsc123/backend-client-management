from sqlalchemy.orm import Session

from app.models.webhook_event import WebhookEvent


def get_event_by_event_id(
    db: Session,
    event_id: str,
) -> WebhookEvent | None:
    return (
        db.query(WebhookEvent)
        .filter(WebhookEvent.event_id == event_id)
        .first()
    )


def create_processed_event(
    db: Session,
    event_id: str,
) -> WebhookEvent:
    event = WebhookEvent(event_id=event_id)

    db.add(event)
    db.commit()
    db.refresh(event)

    return event