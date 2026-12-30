"""Planilha do Google em memória, com o que o gerador da planilha de teste usa do gspread. Como na de verdade,
escrever não apaga o que sobra embaixo.

Para o cadastro de pedido: os títulos da aba "Cadastro" escritos à mão, o `batch_update` espiado e a aba
com a contagem de linhas parada, como o objeto em cache do gspread."""

import json
from collections.abc import Callable
from copy import deepcopy

import requests
from gspread.exceptions import APIError

from maria_cacau_backend.testing._sheets import _FakeSpreadsheet, _FakeWorksheet
from tests.mocks.sheet import SheetBuilder

_FIXED_TITLES = [
    "Pedido",
    "Como Conheceu",
    "Tiny",
    "PLP/NF Impressa",
    "Nome Comprador",
    "Parentesco",
    "Tel",
    "CPF",
    "Email",
    "Nome Bebe/Presenteado",
    "Sexo",
    "Evento",
    "Data Evento",
    "Nome da Etiqueta",
    "Etiqueta /Tema",
    "Nome na Caixa",
    "Arte/Tecido da Caixa",
    "Desconto",
    "$Frete",
    "Total",
    "Quanto\nfalta\npagar?",
    "Confere Soma (zero)",
    "Valor Rótulo Clássico",
    "Vai Pagar Retira",
    "Outro Espec.",
    "Valor Outro",
    "Data",
    "Despachado",
    "D+1",
    "Modalidade",
    "Destinatário",
    "Rua",
    "Compl.",
    "Bairro",
    "Cidade",
    "CEP",
    "Obs Fábrica",
    "Info Motoboy",
    "Meta Status",
    "Meta Dt Envio",
]


def cadastro_header() -> list[str]:
    """As 92 colunas: 40 fixas, 7 vagas de produto (da 41ª à 68ª) e 6 de parcela (da 69ª à 92ª)."""
    products = [
        title
        for n in range(1, 8)
        for title in (f"Prod{n}", f"Q{n}", f"$Unit{n}", f"Valor{n}")
    ]
    payments = [
        title
        for n in range(1, 7)
        for title in (
            f"Data {n}ªPgto",
            f"Valor Pg{n}",
            f"Forma {n}º Pgto",
            f"Pagou?{n} 0-não 1-sim",
        )
    ]
    return [*_FIXED_TITLES, *products, *payments]


def api_error(message: str, status: int = 400) -> APIError:
    response = requests.Response()
    response.status_code = status
    error = {"code": status, "message": message, "status": "FAILED"}
    response._content = json.dumps({"error": error}).encode()
    return APIError(response)


class SpreadsheetSpy(_FakeSpreadsheet):
    """Spy: guarda o corpo de cada `batch_update`. `errors` é levantado um por chamada, antes de gravar, e
    `before_next` roda uma vez, como outra pessoa mexendo na planilha entre a leitura e a gravação."""

    def __init__(
        self, builder: SheetBuilder, errors: tuple[APIError, ...] = ()
    ) -> None:
        super().__init__({"Cadastro": builder.worksheet})
        builder.client._spreadsheet = self
        self.bodies: list[list[dict]] = []
        self.errors = list(errors)
        self.before_next: Callable[[], object] | None = None

    def batch_update(self, body: dict) -> None:
        self.bodies.append(deepcopy(body["requests"]))
        hook, self.before_next = self.before_next, None
        if hook:
            hook()
        if self.errors:
            raise self.errors.pop(0)
        super().batch_update(body)


class _StaleHandle(_FakeWorksheet):
    def __init__(self, backing: _FakeWorksheet) -> None:
        self._grid = backing._grid
        self._count = backing.row_count

    @property
    def row_count(self) -> int:
        return self._count


class StaleRowsSpreadsheet(SpreadsheetSpy):
    """Spy: a aba começa sem linha livre e cada abertura guarda a contagem de linhas daquele momento."""

    def __init__(self, builder: SheetBuilder, spare_rows: int = 0) -> None:
        super().__init__(builder)
        builder.worksheet._rows_added = len(builder.grid) + spare_rows

    def worksheet(self, title: str) -> _FakeWorksheet:
        handle = _StaleHandle(super().worksheet(title))
        handle.spreadsheet = self
        return handle


class FakeTab:
    def __init__(self, title: str, values: list[list[str]] | None = None) -> None:
        self.title = title
        self.values = values or []
        self.size: tuple[int, int] | None = None
        self.input_option: str | None = None
        self.formats: dict[str, dict] = {}

    def update_title(self, title: str) -> None:
        self.title = title

    def resize(self, rows: int, cols: int) -> None:
        self.size = (rows, cols)

    def clear(self) -> None:
        self.values = []

    def update(
        self, grid: list[list[str]], start: str, value_input_option: str
    ) -> None:
        assert start == "A1"
        self.values = [*(list(row) for row in grid), *self.values[len(grid) :]]
        self.input_option = value_input_option

    def batch_format(self, formats: list[dict]) -> None:
        self.formats = {item["range"]: item["format"] for item in formats}

    def freeze(self, rows: int) -> None: ...

    def get_all_values(self) -> list[list[str]]:
        return self.values


class FakeSheet:
    def __init__(self, title: str, *tabs: FakeTab) -> None:
        self.title = title
        self.tabs = list(tabs)

    def worksheets(self) -> list[FakeTab]:
        return list(self.tabs)

    def worksheet(self, title: str) -> FakeTab:
        return next(tab for tab in self.tabs if tab.title == title)

    def add_worksheet(self, title: str, rows: int, cols: int) -> FakeTab:
        self.tabs.append(FakeTab(title))
        return self.tabs[-1]


class FakeClient:
    """Abre qualquer id com a planilha de mesmo id em `sheets`."""

    def __init__(self, sheets: dict[str, FakeSheet]) -> None:
        self.sheets = sheets

    def open_by_key(self, key: str) -> FakeSheet:
        return self.sheets[key]
