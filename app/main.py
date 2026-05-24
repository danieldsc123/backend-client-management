from fastapi import FastAPI

from app.api.routes.clients import router as clients_router
from app.api.routes.webhooks import router as webhooks_router
from app.core.database import Base
from app.core.database import engine
from app.models.client import Client
from app.models.webhook_event import WebhookEvent

app = FastAPI(
    title="Client Management API",
    description="Backend challenge for client management and Pipefy integration.",
    version="1.0.0",
)

Base.metadata.create_all(bind=engine)

app.include_router(clients_router)
app.include_router(webhooks_router)


@app.get("/")
def health_check():
    return {"message": "API running"}