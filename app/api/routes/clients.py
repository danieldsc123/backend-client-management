from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.client import ClientCreate
from app.schemas.client import ClientResponse
from app.services.client_service import create_new_client

router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"],
)


@router.post("/", response_model=ClientResponse, status_code=201)
def create_client_route(
    client_data: ClientCreate,
    db: Session = Depends(get_db),
):
    result = create_new_client(db, client_data)

    if result is None:
        raise HTTPException(
            status_code=409,
            detail="Cliente já cadastrado com este e-mail.",
        )

    return result["client"]