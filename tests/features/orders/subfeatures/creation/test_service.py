"""`CreationService`: validar, reservar, guardar o pendente, gravar e apagar o pendente.

Cenários:
- cadastro e reposição: devolvem o número reservado e gravam o pedido nele;
- inválido não reserva; reserva que falha não deixa pendente nem mexe no que já havia;
- pendente guardado depois da reserva e antes da gravação; apagado no sucesso;
- gravação que falha é tentada duas vezes; depois `PendingOrderError` e o pendente fica;
- reenvio: grava no número já reservado, sem reservar; formatos do número; número malformado ou sem
  pendente; pendente com conteúdo que não é um pedido.

Fora deste arquivo: regras do corpo (`test_validator.py`), o disco (`test_pending.py`) e o HTTP
(`test_route.py`). O pendente roda em memória (ambiente de teste), salvo onde o teste olha o arquivo.
"""

from pathlib import Path

import pytest

from maria_cacau_backend import Environment
from maria_cacau_backend._runtime import runtime
from maria_cacau_backend.data_source.errors._errors import (
    ApiQuotaExceededError,
    NetworkTimeoutError,
    NetworkUnavailableError,
)
from maria_cacau_backend.features.orders.subfeatures.creation import repository
from maria_cacau_backend.features.orders.subfeatures.creation.errors import (
    InvalidOrderError,
    PendingNotFoundError,
    PendingOrderError,
)
from maria_cacau_backend.features.orders.subfeatures.creation.service import (
    CreationService,
)
from tests.mocks.observer import ObserverSpy
from tests.mocks.order_creation import MockOrderSheet, order_body


@pytest.fixture
def sheet(monkeypatch: pytest.MonkeyPatch) -> MockOrderSheet:
    mock = MockOrderSheet()
    monkeypatch.setattr(repository, "data_source", mock)
    return mock


@pytest.fixture
def folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Pendente em arquivo, numa pasta temporária. Pedir depois do `observer`."""
    monkeypatch.setattr(runtime, "environment", Environment.PROD)
    monkeypatch.setattr(runtime, "storage_dir", tmp_path)
    return tmp_path


def leave_pending(
    service: CreationService,
    sheet: MockOrderSheet,
    number: str = "26901,0",
    name: str = "Ana Teste",
) -> None:
    """Cadastra um pedido cuja gravação falha, deixando o pendente guardado."""
    sheet.number = number
    sheet.write_errors = [NetworkUnavailableError(), NetworkUnavailableError()]
    with pytest.raises(PendingOrderError):
        service.create(order_body({"customer.name": name}))
    sheet.calls.clear()


class TestCreationServiceCreate:
    @pytest.mark.parametrize("number", ["26901,0", "31044,0"])
    def test_reserves_then_writes_on_the_reserved_number(
        self, sheet: MockOrderSheet, number: str
    ) -> None:
        """Reserva uma vez, grava uma vez no número devolvido e o devolve."""
        # Given
        sheet.number = number

        # When
        result = CreationService().create(order_body())

        # Then
        assert result == number
        assert sheet.names == ["reserve", "write"]
        assert sheet.written == [(number, "Ana Teste")]

    def test_replacement_reserves_from_the_original(
        self, sheet: MockOrderSheet
    ) -> None:
        """A reposição reserva o próximo sufixo do pedido original."""
        # Given
        sheet.number = "26901,2"

        # When
        result = CreationService().create(order_body(), original="26901,0")

        # Then
        assert result == "26901,2"
        assert sheet.names == ["replacement", "write"]
        assert sheet.calls[0][1] == "26901,0"

    def test_success_leaves_no_pending(self, sheet: MockOrderSheet) -> None:
        """Depois de gravado, o reenvio do número não encontra nada."""
        # Given
        service = CreationService()
        service.create(order_body())

        # When / Then
        with pytest.raises(PendingNotFoundError):
            service.retry("26901,0")

    def test_invalid_order_reserves_nothing(self, sheet: MockOrderSheet) -> None:
        """Pedido inválido não chega à planilha."""
        # Given
        service = CreationService()

        # When
        with pytest.raises(InvalidOrderError):
            service.create(order_body({"customer.name": ""}))

        # Then
        assert sheet.calls == []

    @pytest.mark.parametrize("original", [None, "26900,0"])
    def test_failed_reservation_keeps_pending_orders_as_they_were(
        self, sheet: MockOrderSheet, original: str | None
    ) -> None:
        """O erro da fonte sobe, nada é gravado e o pendente anterior continua o mesmo."""
        # Given
        service = CreationService()
        leave_pending(service, sheet, name="Primeira")
        sheet.reserve_errors = [ApiQuotaExceededError()]

        # When
        with pytest.raises(ApiQuotaExceededError):
            service.create(order_body({"customer.name": "Segunda"}), original=original)

        # Then
        assert "write" not in sheet.names
        sheet.calls.clear()
        service.retry("26901,0")
        assert sheet.written == [("26901,0", "Primeira")]

    def test_pending_is_saved_between_reservation_and_write(
        self, sheet: MockOrderSheet, folder: Path
    ) -> None:
        """Na reserva ainda não há pendente; na gravação já há."""
        # Given
        seen: list[tuple[str, bool]] = []
        file = folder / "26901,0.json"
        sheet.on_reserve = lambda: seen.append(("reserve", file.exists()))
        sheet.on_write = lambda: seen.append(("write", file.exists()))

        # When
        CreationService().create(order_body())

        # Then
        assert seen == [("reserve", False), ("write", True)]


class TestCreationServiceWriteFailure:
    def test_second_attempt_succeeds(
        self, sheet: MockOrderSheet, observer: ObserverSpy
    ) -> None:
        """Uma falha é absorvida: o número volta e não sobra pendente."""
        # Given
        service = CreationService()
        sheet.write_errors = [NetworkTimeoutError()]

        # When
        result = service.create(order_body())

        # Then
        assert result == "26901,0"
        assert sheet.names == ["reserve", "write", "write"]
        assert observer.calls == []
        with pytest.raises(PendingNotFoundError):
            service.retry("26901,0")

    @pytest.mark.parametrize(
        ("number", "error", "code"),
        [
            ("26901,0", NetworkUnavailableError(), "DS06"),
            ("31044,1", NetworkTimeoutError(), "DS07"),
        ],
    )
    def test_two_failures_leave_the_order_pending(
        self,
        sheet: MockOrderSheet,
        observer: ObserverSpy,
        number: str,
        error: Exception,
        code: str,
    ) -> None:
        """São duas tentativas, mesmo que uma terceira fosse passar; o evento não leva o cliente."""
        # Given
        service = CreationService()
        sheet.number = number
        sheet.write_errors = [error, error]

        # When
        with pytest.raises(PendingOrderError) as raised:
            service.create(order_body())

        # Then
        assert raised.value.number == number
        assert sheet.names == ["reserve", "write", "write"]
        assert [(e.value, extra) for e, extra in observer.calls] == [
            ("ORDER_PENDING", {"order": number, "code": code})
        ]
        sheet.calls.clear()
        service.retry(number)
        assert sheet.written == [(number, "Ana Teste")]

    def test_unexpected_error_is_not_repeated_and_keeps_the_pending(
        self, sheet: MockOrderSheet
    ) -> None:
        """Falha que não é da fonte sobe na primeira vez, com o pendente já guardado."""
        # Given
        service = CreationService()
        sheet.write_errors = [RuntimeError("boom")]

        # When
        with pytest.raises(RuntimeError):
            service.create(order_body())

        # Then
        assert sheet.names == ["reserve", "write"]
        sheet.calls.clear()
        service.retry("26901,0")
        assert sheet.written == [("26901,0", "Ana Teste")]


class TestCreationServiceRetry:
    @pytest.mark.parametrize(
        ("raw", "number"),
        [
            ("26901", "26901,0"),
            ("26901,0", "26901,0"),
            ("26901.0", "26901,0"),
            ("26901-0", "26901,0"),
            (" 26901,0 ", "26901,0"),
            ("026901", "26901,0"),
            ("26901,2", "26901,2"),
            ("26901-2", "26901,2"),
            ("123456789012", "123456789012,0"),
        ],
    )
    def test_writes_the_pending_on_its_number_without_reserving(
        self, sheet: MockOrderSheet, raw: str, number: str
    ) -> None:
        """Cada formato aceito leva ao mesmo pendente; só há gravação."""
        # Given
        service = CreationService()
        leave_pending(service, sheet, number=number, name="Bruna")

        # When
        result = service.retry(raw)

        # Then
        assert result == number
        assert sheet.names == ["write"]
        assert sheet.written == [(number, "Bruna")]

    def test_success_deletes_only_that_pending(self, sheet: MockOrderSheet) -> None:
        """O número reenviado some; o outro pendente continua."""
        # Given
        service = CreationService()
        leave_pending(service, sheet, number="26901,0", name="Primeira")
        leave_pending(service, sheet, number="26902,0", name="Segunda")

        # When
        service.retry("26901,0")

        # Then
        with pytest.raises(PendingNotFoundError):
            service.retry("26901,0")
        sheet.calls.clear()
        service.retry("26902,0")
        assert sheet.written == [("26902,0", "Segunda")]

    def test_failure_keeps_the_pending(self, sheet: MockOrderSheet) -> None:
        """Duas falhas no reenvio devolvem o mesmo erro e o pedido segue pendente."""
        # Given
        service = CreationService()
        leave_pending(service, sheet)
        sheet.write_errors = [NetworkTimeoutError(), NetworkTimeoutError()]

        # When
        with pytest.raises(PendingOrderError) as raised:
            service.retry("26901")

        # Then
        assert raised.value.number == "26901,0"
        assert sheet.names == ["write", "write"]
        sheet.calls.clear()
        assert service.retry("26901") == "26901,0"

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "abc",
            "26901,",
            "26901,00",
            "26901_0",
            "26901/0",
            "../26901",
            "26901,0/../x",
            "..\\26901",
            "x26901",
            "26901x",
            "-26901",
            "0000000026901",
            "\uff12\uff16\uff19\uff10\uff11",
        ],
    )
    def test_malformed_number(self, sheet: MockOrderSheet, raw: str) -> None:
        """Mesmo havendo o pendente 26901,0, o número malformado não o alcança."""
        # Given
        service = CreationService()
        leave_pending(service, sheet)

        # When
        with pytest.raises(PendingNotFoundError):
            service.retry(raw)

        # Then
        assert sheet.calls == []

    def test_number_without_pending(self, sheet: MockOrderSheet) -> None:
        """Outro sufixo do mesmo pedido não tem pendente."""
        # Given
        service = CreationService()
        leave_pending(service, sheet)

        # When
        with pytest.raises(PendingNotFoundError):
            service.retry("26901,1")

        # Then
        assert sheet.calls == []

    def test_pending_that_is_not_an_order(
        self, sheet: MockOrderSheet, observer: ObserverSpy, folder: Path
    ) -> None:
        """Conteúdo guardado que não passa na validação conta como ausente e é registrado."""
        # Given
        (folder / "26901,0.json").write_text('{"customer": {}}', encoding="utf-8")

        # When
        with pytest.raises(PendingNotFoundError):
            CreationService().retry("26901")

        # Then
        assert sheet.calls == []
        assert [(e.value, extra) for e, extra in observer.calls] == [
            ("PENDING_CORRUPTED", {"order": "26901,0"})
        ]
