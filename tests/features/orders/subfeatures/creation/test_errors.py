"""Erros do cadastro: corpo e status de `NP01`, `NP02` e `NP03`.

Fora deste arquivo: quando cada um é levantado (`test_service.py`, `test_validator.py`).
"""

from maria_cacau_backend.features.orders.subfeatures.creation.errors import (
    InvalidOrderError,
    PendingNotFoundError,
    PendingOrderError,
)
from maria_cacau_backend.features.orders.subfeatures.creation.models import FieldError


class TestCreationErrors:
    def test_invalid_order_lists_every_field(self) -> None:
        """NP01 leva cada campo com a sua mensagem, na ordem recebida."""
        # Given
        error = InvalidOrderError(
            [FieldError("customer.name", "A"), FieldError("products", "B")]
        )

        # When
        body = error.to_dict()

        # Then
        assert (error.http_status, body) == (
            422,
            {
                "code": "NP01",
                "user_message": "Confira os campos do pedido.",
                "dev_message": "One or more order fields are missing or invalid.",
                "fields": [
                    {"field": "customer.name", "message": "A"},
                    {"field": "products", "message": "B"},
                ],
            },
        )

    def test_pending_order_carries_the_number(self) -> None:
        """NP02 leva o número reservado."""
        # Given
        error = PendingOrderError("31044,0")

        # When
        body = error.to_dict()

        # Then
        assert (error.http_status, body) == (
            502,
            {
                "code": "NP02",
                "user_message": "O número foi reservado, mas o pedido ficou pendente. "
                "Tente gravar de novo.",
                "dev_message": "Order number reserved, but the order could not be written.",
                "number": "31044,0",
            },
        )

    def test_pending_not_found_has_no_extra_key(self) -> None:
        """NP03 só tem código e mensagens."""
        # Given
        error = PendingNotFoundError()

        # When
        body = error.to_dict()

        # Then
        assert (error.http_status, body) == (
            404,
            {
                "code": "NP03",
                "user_message": "Não há pedido pendente com esse número.",
                "dev_message": "No pending order stored for this number.",
            },
        )
