from datetime import UTC
from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import String

from app.core.database import Base


def utc_now():
    return datetime.now(UTC)


class WebhookEvent(Base):
    __tablename__ = "webhook_events"

    id = Column(Integer, primary_key=True)

    event_id = Column(
        String,
        unique=True,
        nullable=False,
    )

    processed_at = Column(
        DateTime,
        default=utc_now,
    )