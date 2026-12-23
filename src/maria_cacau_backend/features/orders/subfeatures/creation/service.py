"""Cadastro de pedido: valida, reserva o número, guarda o pendente e grava."""

import re
from typing import Any

from ....._runtime import runtime
from .....data_source import DataSourceError
from .....shared.models import NewOrder
from .errors import InvalidOrderError, PendingNotFoundError, PendingOrderError
from .events import CreationEvent
from .pending import PendingOrders
from .repository import CreationRepository
from .validator import parse_order

# Número vindo da URL, que vira nome de arquivo: só dígitos e um sufixo.
_NUMBER = re.compile(r"([0-9]{1,12})(?:[.,-]([0-9]))?")
_WRITE_ATTEMPTS = 2


class CreationService:
    def __init__(self) -> None:
        self._repo = CreationRepository()
        self._pending = PendingOrders()

    def create(self, body: Any, original: str | None = None) -> str:
        order = parse_order(body)
        number = self._repo.reserve(order, original)
        self._pending.save(number, body)
        self._write(number, order)
        return number

    def retry(self, raw_number: str) -> str:
        match = _NUMBER.fullmatch(raw_number.strip())
        if not match:
            raise PendingNotFoundError()
        number = f"{int(match[1])},{match[2] or 0}"

        body = self._pending.load(number)
        if body is None:
            raise PendingNotFoundError()
        try:
            order = parse_order(body)
        except InvalidOrderError as error:
            runtime.observer.log(CreationEvent.PENDING_CORRUPTED, order=number)
            raise PendingNotFoundError() from error
        self._write(number, order)
        return number

    def _write(self, number: str, order: NewOrder) -> None:
        # Gravar de novo na mesma linha não duplica o pedido, então a repetição é sem conferência.
        for attempt in range(1, _WRITE_ATTEMPTS + 1):
            try:
                self._repo.write(number, order)
                break
            except DataSourceError as error:
                if attempt == _WRITE_ATTEMPTS:
                    runtime.observer.log(
                        CreationEvent.ORDER_PENDING, order=number, code=error.code
                    )
                    raise PendingOrderError(number) from error
        self._pending.delete(number)
