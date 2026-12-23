"""Rotas do cadastro pelo `BackendServer`, com a planilha falsa do back.

Cenários:
- `POST /orders` e `/replacements` respondem 201 com o número, e o pedido é lido de volta;
- corpo inválido ou ausente: 422 `NP01` sem reservar número;
- reserva que falha responde o erro da fonte, sem pendente; mais de 6 parcelas idem;
- gravação que falha duas vezes: 502 `NP02` com o número; o reenvio completa o mesmo número;
- reposição além do último sufixo: 409 `DS24`;
- reposição de pedido inexistente, reenvio sem pendente ou com número malformado;
- fonte não configurada: 503 nas três rotas;
- em produção o pendente vai para o `storage_dir` do `BackendServer` e outro processo o reenvia.

Fora deste arquivo: cada regra do corpo (`test_validator.py`) e a gravação na aba (data source).
"""

import json
from pathlib import Path

import pytest
import requests

from maria_cacau_backend import (
    Environment,
    HTTPMethod,
    HTTPRequest,
    HTTPResponse,
)
from maria_cacau_backend._runtime import runtime
from maria_cacau_backend._server import BackendServer
from maria_cacau_backend.data_source.errors._errors import NetworkUnavailableError
from maria_cacau_backend.features.orders import route as orders_route
from maria_cacau_backend.features.orders.subfeatures.creation import (
    repository,
    route,
)
from maria_cacau_backend.features.orders.subfeatures.creation.service import (
    CreationService,
)
from maria_cacau_backend.testing import fail_next_read, fail_next_write
from tests.mocks.network import DataSourceStub
from tests.mocks.order_creation import (
    MockOrderSheet,
    connect_fake_sheet,
    order_body,
)

OFFLINE = requests.exceptions.ConnectionError("offline")


@pytest.fixture(autouse=True)
def new_service(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(route, "_service", CreationService())


@pytest.fixture
def connected(monkeypatch: pytest.MonkeyPatch) -> None:
    connect_fake_sheet(monkeypatch)


def post(path: str, body: object = None) -> HTTPResponse:
    return BackendServer(Environment.TEST).execute(
        HTTPRequest(path=path, method=HTTPMethod.POST, body=body)
    )


def read_order(number: str) -> dict:
    return (
        BackendServer(Environment.TEST)
        .execute(HTTPRequest(path=f"/orders/{number}"))
        .json()
    )


def outcome(response: HTTPResponse) -> tuple[int, str]:
    return response.status_code, response.json()["code"]


@pytest.mark.usefixtures("connected")
class TestCreationRoute:
    def test_creates_the_order(self) -> None:
        """201 só com o número, e o pedido passa a existir com o que foi enviado."""
        # When
        response = post("/orders", order_body())

        # Then
        assert (response.status_code, response.json()) == (201, {"number": "91010,0"})
        assert read_order("91010,0")["customer"]["name"] == "Ana Teste"

    def test_creates_a_replacement(self) -> None:
        """A reposição ganha o sufixo seguinte do original."""
        # Given
        post("/orders", order_body())

        # When
        response = post(
            "/orders/91010,0/replacements", order_body({"customer.name": "Bruna"})
        )

        # Then
        assert (response.status_code, response.json()) == (201, {"number": "91010,1"})
        assert read_order("91010,1")["customer"]["name"] == "Bruna"

    def test_replacement_past_the_last_suffix(self) -> None:
        """Depois da oitava reposição não há sufixo livre: conflito."""
        # Given
        post("/orders", order_body())
        for _ in range(8):
            post("/orders/91010,0/replacements", order_body())

        # When
        response = post("/orders/91010,0/replacements", order_body())

        # Then
        assert outcome(response) == (409, "DS24")

    def test_replacement_of_unknown_order(self) -> None:
        """Original que não existe responde o 404 da fonte."""
        # When
        response = post("/orders/55555,0/replacements", order_body())

        # Then
        assert outcome(response) == (404, "DS22")

    def test_published_example_is_accepted(self) -> None:
        """O exemplo do contrato é um pedido válido."""
        # Given
        example = Path(route.__file__).parent / "request" / "example.json"

        # When
        response = post("/orders", json.loads(example.read_text(encoding="utf-8")))

        # Then
        assert response.status_code == 201

    @pytest.mark.parametrize("path", ["/orders", "/orders/91010,0/replacements"])
    @pytest.mark.parametrize("body", [None, {}])
    def test_invalid_body_reserves_nothing(self, path: str, body: object) -> None:
        """Sem corpo ou vazio: NP01 com os campos, e o próximo número continua livre."""
        # When
        response = post(path, body)

        # Then
        assert outcome(response) == (422, "NP01")
        assert response.json()["fields"]
        assert post("/orders", order_body()).json() == {"number": "91010,0"}

    def test_failed_reservation_leaves_no_pending(self) -> None:
        """Sem internet na reserva: o erro da fonte, e nada a reenviar."""
        # Given
        fail_next_read(OFFLINE)

        # When
        response = post("/orders", order_body())

        # Then
        assert outcome(response) == (503, "DS06")
        assert outcome(post("/orders/91010,0/retry")) == (404, "NP03")

    def test_too_many_payments_for_the_sheet(self) -> None:
        """A sétima parcela é recusada antes de ocupar o número."""
        # Given
        payment = {"date": "2031-02-21", "amount": 10.0, "type": "Pix"}

        # When
        response = post("/orders", order_body({"financial.payments": [payment] * 7}))

        # Then
        assert outcome(response) == (422, "DS23")
        assert post("/orders", order_body()).json() == {"number": "91010,0"}

    def test_one_write_failure_is_absorbed(self) -> None:
        """A segunda tentativa grava e o cadastro responde 201."""
        # Given
        fail_next_write(OFFLINE)

        # When
        response = post("/orders", order_body())

        # Then
        assert response.status_code == 201
        assert read_order("91010,0")["customer"]["name"] == "Ana Teste"

    def test_pending_order_is_completed_by_retry(self) -> None:
        """502 com o número; o reenvio grava nele, sem reservar outro, e não repete."""
        # Given
        fail_next_write(OFFLINE)
        fail_next_write(OFFLINE)
        failed = post("/orders", order_body())

        # When
        retried = post("/orders/91010,0/retry")

        # Then
        assert outcome(failed) == (502, "NP02")
        assert failed.json()["number"] == "91010,0"
        assert (retried.status_code, retried.json()) == (201, {"number": "91010,0"})
        assert read_order("91010,0")["customer"]["name"] == "Ana Teste"
        assert outcome(post("/orders/91010,0/retry")) == (404, "NP03")
        assert post("/orders", order_body()).json() == {"number": "91011,0"}

    @pytest.mark.parametrize("number", ["91010,0", "abc", ".."])
    def test_retry_without_pending(self, number: str) -> None:
        """Sem pendente ou com número malformado: 404 NP03."""
        # When
        response = post(f"/orders/{number}/retry")

        # Then
        assert outcome(response) == (404, "NP03")

    @pytest.mark.xfail(
        strict=True,
        raises=AssertionError,
        reason="barra no número não casa com a rota e responde 500 SERVER_ERROR",
    )
    @pytest.mark.parametrize("number", ["..%2Fsecret", "91010%2F0"])
    def test_retry_with_slash_in_number(self, number: str) -> None:
        """Número com barra é malformado como outro qualquer."""
        # When
        response = post(f"/orders/{number}/retry")

        # Then
        assert outcome(response) == (404, "NP03")


class TestCreationRouteNotReady:
    @pytest.mark.parametrize(
        "path",
        ["/orders", "/orders/91010,0/retry", "/orders/91010,0/replacements"],
    )
    def test_data_source_not_configured(self, path: str) -> None:
        """Sem planilha conectada, nenhuma rota de cadastro roda."""
        # When
        response = post(path, order_body())

        # Then
        assert outcome(response) == (503, "DS18")


class TestCreationRouteStorage:
    def test_pending_survives_in_the_storage_dir(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Em produção o pendente vai para a pasta dada, e um serviço novo o reenvia e apaga."""
        # Given
        sheet = MockOrderSheet()
        sheet.write_errors = [NetworkUnavailableError(), NetworkUnavailableError()]
        monkeypatch.setattr(repository, "data_source", sheet)
        monkeypatch.setattr(orders_route, "data_source", DataSourceStub(ready=True))
        monkeypatch.setattr(runtime, "storage_dir", None)
        server = BackendServer(Environment.PROD, storage_dir=tmp_path)
        server.execute(
            HTTPRequest(path="/orders", method=HTTPMethod.POST, body=order_body())
        )
        saved = [p.name for p in tmp_path.iterdir()]
        monkeypatch.setattr(route, "_service", CreationService())

        # When
        response = server.execute(
            HTTPRequest(path="/orders/26901,0/retry", method=HTTPMethod.POST)
        )

        # Then
        assert saved == ["26901,0.json"]
        assert response.status_code == 201
        assert sheet.written[-1] == ("26901,0", "Ana Teste")
        assert list(tmp_path.iterdir()) == []
