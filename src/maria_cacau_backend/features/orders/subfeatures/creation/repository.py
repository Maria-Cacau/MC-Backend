"""Repositório do cadastro — único lugar da feature que fala com o data source."""

from .....data_source import data_source
from .....shared.models import NewOrder


class CreationRepository:
    def reserve(self, order: NewOrder, original: str | None = None) -> str:
        if original is None:
            return data_source.reserve_order(order)
        return data_source.reserve_replacement(original, order)

    def write(self, number: str, order: NewOrder) -> None:
        data_source.write_order(number, order)
