"""Erros do cadastro de pedido.

`NP*` — pedido inválido, pendente de gravação ou pendente inexistente.
"""

from dataclasses import asdict

from .....errors import BackendError
from .models import FieldError


class CreationError(BackendError):
    def __init__(self) -> None:
        super().__init__(self.dev_message)


class InvalidOrderError(CreationError):
    code = "NP01"
    user_message = "Confira os campos do pedido."
    dev_message = "One or more order fields are missing or invalid."
    http_status = 422

    def __init__(self, fields: list[FieldError]) -> None:
        super().__init__()
        self.fields = fields

    def details(self) -> dict:
        return {"fields": [asdict(field) for field in self.fields]}


class PendingOrderError(CreationError):
    code = "NP02"
    user_message = (
        "O número foi reservado, mas o pedido ficou pendente. Tente gravar de novo."
    )
    dev_message = "Order number reserved, but the order could not be written."
    http_status = 502

    def __init__(self, number: str) -> None:
        super().__init__()
        self.number = number

    def details(self) -> dict:
        return {"number": self.number}


class PendingNotFoundError(CreationError):
    code = "NP03"
    user_message = "Não há pedido pendente com esse número."
    dev_message = "No pending order stored for this number."
    http_status = 404
