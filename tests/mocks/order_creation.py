"""Dublês do cadastro de pedido: corpo de pedido válido, planilha que anota o que recebe e a
planilha falsa do back já conectada."""

from collections.abc import Callable
from copy import deepcopy
from typing import Any

import pytest

from maria_cacau_backend.data_source import data_source
from maria_cacau_backend.data_source._viewmodel import _SheetsViewModel

REMOVE = object()

_BODY: dict[str, Any] = {
    "source": "Instagram",
    "customer": {
        "name": "Ana Teste",
        "phone": "(11) 90000-0001",
        "cpf": "529.982.247-25",
        "email": "ana@exemplo.com",
        "relationship": "Mãe",
    },
    "receiver": {
        "name": "Bia",
        "gender": "Feminino",
        "event": {"type": "Aniversário", "date": "2031-03-10"},
    },
    "customization": {
        "label_name": "Bia etiqueta",
        "label_theme": "Safari",
        "box_name": "Bia caixa",
        "box_art": "Rosa",
    },
    "products": [
        {"name": "Bombom", "quantity": 12, "price": 3.5},
        {"name": "Trufa", "quantity": 10, "price": 125.9},
    ],
    "financial": {
        "discount": 11.0,
        "surcharge": 7.0,
        "shipping": 25.0,
        "total": 1322.0,
        "pay_on_pickup": False,
        "payments": [
            {"date": "2031-02-21", "amount": 600.0, "type": "Pix", "confirmed": True}
        ],
    },
    "delivery": {
        "date": "2031-03-08",
        "type": "MOTOBOY",
        "recipient": {"name": "Carla"},
        "address": {
            "zip": "01310-100",
            "street": "Avenida Paulista",
            "number": "1000",
            "complement": "Apto 41",
            "neighborhood": "Bela Vista",
            "city": "São Paulo",
            "state": "SP",
        },
        "factory_notes": "Sem nozes",
        "motoboy_info": "Portaria 24h",
    },
}


def order_body(changes: dict[str, Any] | None = None) -> dict[str, Any]:
    """Mock: corpo válido; `changes` troca ou remove (`REMOVE`) pelo caminho `products.0.price`."""
    body = deepcopy(_BODY)
    for path, value in (changes or {}).items():
        *parents, last = path.split(".")
        target: Any = body
        for key in parents:
            target = target[int(key) if isinstance(target, list) else key]
        key = int(last) if isinstance(target, list) else last
        if value is REMOVE:
            del target[key]
        else:
            target[key] = value
    return body


class MockOrderSheet:
    """Mock: fonte de dados do cadastro. Anota as chamadas; cada erro enfileirado é levantado uma
    vez, e `on_reserve`/`on_write` deixam o teste olhar o estado no momento da chamada."""

    def __init__(self, number: str = "26901,0") -> None:
        self.number = number
        self.calls: list[tuple] = []
        self.reserve_errors: list[BaseException] = []
        self.write_errors: list[BaseException | None] = []
        self.on_reserve: Callable[[], None] = lambda: None
        self.on_write: Callable[[], None] = lambda: None

    def reserve_order(self, order: object) -> str:
        return self._reserve(("reserve", order))

    def reserve_replacement(self, number: str, order: object) -> str:
        return self._reserve(("replacement", number, order))

    def write_order(self, number: str, order: object) -> None:
        self.calls.append(("write", number, order))
        self.on_write()
        error = self.write_errors.pop(0) if self.write_errors else None
        if error is not None:
            raise error

    @property
    def names(self) -> list[str]:
        return [call[0] for call in self.calls]

    @property
    def written(self) -> list[tuple[str, str]]:
        """(número, comprador) de cada gravação tentada."""
        return [(c[1], c[2].customer.name) for c in self.calls if c[0] == "write"]

    def _reserve(self, call: tuple) -> str:
        self.calls.append(call)
        self.on_reserve()
        if self.reserve_errors:
            raise self.reserve_errors.pop(0)
        return self.number


def connect_fake_sheet(monkeypatch: pytest.MonkeyPatch) -> None:
    """Liga a planilha falsa do back sem o pré-aquecimento, que roda em outra thread e poderia
    consumir a falha programada pelo teste. O `conftest` devolve a fonte de dados ao fim."""
    monkeypatch.setattr(_SheetsViewModel, "prewarm", lambda self: None)
    data_source.set_credentials({"type": "service_account"})
    data_source.set_sheet("test-sheet")
