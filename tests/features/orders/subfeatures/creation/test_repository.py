"""`CreationRepository`: a escolha entre pedido novo e reposição, e a gravação.

Cenários: sem original reserva um pedido; com original reserva a reposição dele; a gravação entrega
número e pedido como vieram.

Fora deste arquivo: a planilha em si (testes do data source).
"""

import pytest

from maria_cacau_backend.features.orders.subfeatures.creation import repository
from tests.mocks.order_creation import MockOrderSheet


@pytest.fixture
def sheet(monkeypatch: pytest.MonkeyPatch) -> MockOrderSheet:
    mock = MockOrderSheet(number="31044,1")
    monkeypatch.setattr(repository, "data_source", mock)
    return mock


class TestCreationRepository:
    def test_new_order(self, sheet: MockOrderSheet) -> None:
        """Sem original, pede o próximo número."""
        # Given
        order = object()

        # When
        number = repository.CreationRepository().reserve(order)

        # Then
        assert number == "31044,1"
        assert sheet.calls == [("reserve", order)]

    def test_replacement(self, sheet: MockOrderSheet) -> None:
        """Com original, pede o número de reposição dele."""
        # Given
        order = object()

        # When
        number = repository.CreationRepository().reserve(order, "31044,0")

        # Then
        assert number == "31044,1"
        assert sheet.calls == [("replacement", "31044,0", order)]

    def test_write(self, sheet: MockOrderSheet) -> None:
        """Número e pedido chegam à fonte de dados."""
        # Given
        order = object()

        # When
        repository.CreationRepository().write("26901,0", order)

        # Then
        assert sheet.calls == [("write", "26901,0", order)]
