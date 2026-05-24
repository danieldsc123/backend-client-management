from app.graphql.mutations import CREATE_CARD_MUTATION
from app.graphql.mutations import UPDATE_CARD_FIELD_MUTATION
from app.models.client import Client


def build_create_card_payload(client: Client) -> dict:
    return {
        "query": CREATE_CARD_MUTATION,
        "variables": {
            "input": {
                "pipe_id": "PIPE_ID_EXEMPLO",
                "title": client.cliente_nome,
                "fields_attributes": [
                    {
                        "field_id": "cliente_nome",
                        "field_value": client.cliente_nome,
                    },
                    {
                        "field_id": "cliente_email",
                        "field_value": client.cliente_email,
                    },
                    {
                        "field_id": "valor_patrimonio",
                        "field_value": str(client.valor_patrimonio),
                    },
                ],
            }
        },
    }


def build_update_card_payload(
    card_id: str,
    field_id: str,
    value: str,
) -> dict:
    return {
        "query": UPDATE_CARD_FIELD_MUTATION,
        "variables": {
            "input": {
                "card_id": card_id,
                "field_id": field_id,
                "new_value": value,
            }
        },
    }