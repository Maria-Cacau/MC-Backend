"""Preenche a aba Cadastro de uma planilha de teste e confere se ela está no estado inicial."""

import gspread
from gspread.utils import rowcol_to_a1

from maria_cacau_backend.data_source.sheet_mapper import (
    PAYMENT_SLOTS,
    PRODUCT_SLOTS,
    PaymentCols,
    ProductCols,
    SheetCols,
    SheetTabs,
)

_SPARE_ROWS = 10

_NUMBER = {"type": "NUMBER", "pattern": "0.0"}
_DATE = {"type": "DATE", "pattern": "dd/mm/yyyy"}
_MONEY = {"type": "NUMBER", "pattern": "#,##0.00"}
_CURRENCY = {"type": "CURRENCY", "pattern": '"R$ "#,##0.00'}

_PRODUCTS = range(1, PRODUCT_SLOTS + 1)
_PAYMENTS = range(1, PAYMENT_SLOTS + 1)

# Como a planilha da loja mostra o que o cadastro grava com tipo; o texto do `fill` não muda.
_FORMATS: dict[str, dict[str, str]] = {
    SheetCols.ORDER: _NUMBER,
    SheetCols.DELIVERY_DATE: _DATE,
    SheetCols.EVENT_DATE: _DATE,
    SheetCols.DISCOUNT: _MONEY,
    SheetCols.SHIPPING: _MONEY,
    SheetCols.TOTAL: _MONEY,
    SheetCols.AMOUNT_PENDENT: _MONEY,
    SheetCols.TOTAL_CHECK: _MONEY,
    SheetCols.PRODUCTS_NOTE_TOTAL: _MONEY,
    **{ProductCols.PRICE.slot(n): _MONEY for n in _PRODUCTS},
    **{ProductCols.TOTAL.slot(n): _CURRENCY for n in _PRODUCTS},
    **{PaymentCols.DATE.slot(n): _DATE for n in _PAYMENTS},
    **{PaymentCols.AMOUNT.slot(n): _MONEY for n in _PAYMENTS},
}


def _tab(sheet: gspread.Spreadsheet) -> gspread.Worksheet:
    """A aba Cadastro; numa planilha recém-criada, a única aba, vazia, é renomeada."""
    tabs = {tab.title: tab for tab in sheet.worksheets()}
    if SheetTabs.DATABASE in tabs:
        return tabs[SheetTabs.DATABASE]
    only = next(iter(tabs.values()))
    if len(tabs) == 1 and not only.get_all_values():
        only.update_title(SheetTabs.DATABASE)
        return only
    return sheet.add_worksheet(SheetTabs.DATABASE, rows=1, cols=1)


def _column_formats(header: list[str], rows: int) -> list[dict]:
    return [
        {
            "range": f"{rowcol_to_a1(2, col)}:{rowcol_to_a1(rows, col)}",
            "format": {"numberFormat": _FORMATS[title]},
        }
        for col, title in enumerate(header, start=1)
        if title in _FORMATS
    ]


def fill(sheet: gspread.Spreadsheet, grid: list[list[str]]) -> int:
    """Troca tudo pelo conteúdo de `grid` e devolve quantos pedidos escreveu. Os valores vão como texto (RAW), para
    o Google não converter data, dinheiro e número de pedido; o formato das colunas vale para o que o cadastro grava."""
    tab, rows = _tab(sheet), len(grid) + _SPARE_ROWS
    tab.resize(rows=rows, cols=len(grid[0]))
    tab.clear()
    tab.update(grid, "A1", value_input_option="RAW")
    tab.batch_format(_column_formats(grid[0], rows))
    tab.freeze(rows=1)
    return len(grid) - 1


def differences(sheet: gspread.Spreadsheet, grid: list[list[str]]) -> list[str]:
    """O que está diferente do estado inicial, uma linha por célula; vazio quando está igual."""
    found = sheet.worksheet(SheetTabs.DATABASE).get_all_values()
    header, problems = grid[0], []
    for index in range(max(len(grid), len(found))):
        expected = grid[index] if index < len(grid) else []
        actual = found[index] if index < len(found) else []
        for column in range(max(len(expected), len(actual))):
            wanted, value = (
                line[column] if column < len(line) else ""
                for line in (expected, actual)
            )
            if wanted != value:
                title = (
                    header[column] if column < len(header) else f"coluna {column + 1}"
                )
                problems.append(
                    f"linha {index + 1}, {title}: esperado {wanted!r}, está {value!r}"
                )
    return problems
