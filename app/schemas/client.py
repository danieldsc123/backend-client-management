from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import EmailStr


class ClientCreate(BaseModel):
    cliente_nome: str
    cliente_email: EmailStr
    tipo_solicitacao: str
    valor_patrimonio: float


class ClientResponse(BaseModel):
    id: int
    cliente_nome: str
    cliente_email: EmailStr
    tipo_solicitacao: str
    valor_patrimonio: float
    status: str
    prioridade: str | None = None

    model_config = ConfigDict(from_attributes=True)