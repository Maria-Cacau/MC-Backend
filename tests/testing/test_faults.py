"""`fail_next_write`: a falha programada da gravação de um pedido.

Cenários:
- a reserva passa; a gravação seguinte levanta a exceção dada, sem gravar, e só ela;
- falha não consumida é contada e descartada por `reset_faults`.

Fora deste arquivo: falhas de leitura, conexão, Meta e ViaCEP.
"""

import pytest
import requests

from maria_cacau_backend.data_source._viewmodel import _SheetsViewModel
from maria_cacau_backend.data_source.errors._errors import NetworkUnavailableError
from maria_cacau_backend.testing import fail_next_write, reset_faults
from tests.mocks.google_sheet import cadastro_header
from tests.mocks.new_order import new_order
from tests.mocks.sheet import SheetBuilder


def reserved() -> tuple[SheetBuilder, _SheetsViewModel]:
    builder = SheetBuilder([cadastro_header(), ["91009,0"]])
    return builder, _SheetsViewModel(builder.client, "planilha")


class TestFailNextWrite:
    def test_only_the_next_order_write_fails(self) -> None:
        """A reserva não consome a falha; a gravação falha uma vez, sem gravar, e a repetição passa."""
        # Given
        builder, vm = reserved()
        fail_next_write(requests.exceptions.ConnectionError("sem rede"))
        number = vm.reserve(new_order())

        # When
        with pytest.raises(NetworkUnavailableError):
            vm.write_order(number, new_order())
        after_failure = list(builder.grid[2])
        vm.write_order(number, new_order())

        # Then
        assert after_failure == ["91010,0"]
        assert builder.grid[2][4] == "Ana Souza"

    def test_unused_fault_is_counted_and_discarded(self) -> None:
        """Depois do reset a gravação passa."""
        # Given
        builder, vm = reserved()
        number = vm.reserve(new_order())
        fail_next_write(RuntimeError("sobrou"))

        # When
        left = reset_faults()
        vm.write_order(number, new_order())

        # Then
        assert left == 1
        assert builder.grid[2][4] == "Ana Souza"
