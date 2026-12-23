"""Cliente gspread falso, no nível da aba: o `_SheetsViewModel`, o normalizador e os mappers
rodam de verdade em cima dele."""

import ast
import json
import operator
import re
from copy import deepcopy
from datetime import date, timedelta

import requests
from gspread.exceptions import APIError, WorksheetNotFound
from gspread.utils import a1_to_rowcol

from ..utils import normalize_decimal
from ._faults import raise_pending, raise_pending_connect, raise_pending_write
from .data import HEADER, TAB, rows

_ROW_RANGE = re.compile(r"^(\d+):(\d+)$")
_SPARE_ROWS = 10
_SERIAL_EPOCH = date(1899, 12, 30)
_OPERATORS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul}


def _money(value: float) -> str:
    return f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


def _display(title: str, value: object) -> str:
    """O texto que a planilha mostraria para o valor tipado, pelo formato da coluna."""
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, str):
        return value
    title = title.lower()
    if title == "pedido":
        return f"{value:.1f}".replace(".", ",")
    if title.startswith("data"):
        return (_SERIAL_EPOCH + timedelta(days=int(value))).strftime("%d/%m/%Y")
    return str(value) if isinstance(value, int) else _money(value)


def _api_error(message: str) -> APIError:
    response = requests.Response()
    response.status_code = 400
    error = {"code": 400, "message": message, "status": "INVALID_ARGUMENT"}
    response._content = json.dumps({"error": error}).encode()
    return APIError(response)


def _trim(row: list[str]) -> list[str]:
    """A API devolve cada linha sem as células vazias do final."""
    end = len(row)
    while end and row[end - 1] == "":
        end -= 1
    return row[:end]


class _FakeWorksheet:
    id = 0
    spreadsheet: "_FakeSpreadsheet"

    def __init__(self, grid: list[list[str]]) -> None:
        self._grid = grid
        self._rows_added = len(grid) + _SPARE_ROWS

    @property
    def row_count(self) -> int:
        return max(self._rows_added, len(self._grid))

    def append_rows_to_grid(self, count: int) -> None:
        self._rows_added = self.row_count + count

    def write_cells(self, cells: list[tuple[int, int, dict]]) -> None:
        """Grava células tipadas e, depois de todas, calcula as fórmulas entre elas."""
        formulas: dict[tuple[int, int], str] = {}
        for row, col, entered in cells:
            kind, value = next(iter(entered.items()))
            if kind == "formulaValue":
                formulas[row, col] = value.removeprefix("=")
            else:
                header = self._grid[0]
                title = header[col - 1] if col <= len(header) else ""
                self._set(row, col, _display(title, value))
        for (row, col), formula in formulas.items():
            self._set(row, col, _money(self._evaluate(formula, formulas)))

    def _evaluate(self, formula: str, formulas: dict[tuple[int, int], str]) -> float:
        def walk(node: ast.expr) -> float:
            if isinstance(node, ast.BinOp):
                return _OPERATORS[type(node.op)](walk(node.left), walk(node.right))
            if isinstance(node, ast.UnaryOp):
                return -walk(node.operand)
            if isinstance(node, ast.Constant):
                return node.value
            position = a1_to_rowcol(node.id)
            if position in formulas:
                return walk(ast.parse(formulas[position], mode="eval").body)
            cell = self._cell(*position)
            return float(normalize_decimal(cell)) if cell else 0.0

        return walk(ast.parse(formula, mode="eval").body)

    def _cell(self, row: int, col: int) -> str:
        if row <= len(self._grid) and col <= len(self._grid[row - 1]):
            return self._grid[row - 1][col - 1]
        return ""

    def row_values(self, row: int) -> list[str]:
        raise_pending()
        return _trim(self._grid[row - 1]) if row <= len(self._grid) else []

    def col_values(self, col: int) -> list[str]:
        raise_pending()
        values = [row[col - 1] if col <= len(row) else "" for row in self._grid]
        return _trim(values)

    def batch_get(self, ranges: list[str]) -> list[list[list[str]]]:
        raise_pending()
        return [self._get(a1) for a1 in ranges]

    def batch_update(self, updates: list[dict]) -> None:
        for update in updates:
            row, col = a1_to_rowcol(update["range"])
            self._set(row, col, update["values"][0][0])

    def _get(self, a1: str) -> list[list[str]]:
        match = _ROW_RANGE.match(a1)
        if match:
            first, last = int(match.group(1)), int(match.group(2))
            rows = [self.row_values(r) for r in range(first, last + 1)]
        else:
            row, col = a1_to_rowcol(a1)
            rows = [_trim([self._cell(row, col)])]
        while rows and not rows[-1]:
            rows.pop()
        return rows

    def _set(self, row: int, col: int, value: str) -> None:
        while len(self._grid) < row:
            self._grid.append([])
        cells = self._grid[row - 1]
        cells.extend([""] * (col - len(cells)))
        cells[col - 1] = value


class _FakeSpreadsheet:
    def __init__(self, worksheets: dict[str, _FakeWorksheet]) -> None:
        self._worksheets = worksheets
        self._metadata: set[int] = set()

    def worksheet(self, title: str) -> _FakeWorksheet:
        if title not in self._worksheets:
            raise WorksheetNotFound(title)
        worksheet = self._worksheets[title]
        worksheet.spreadsheet = self
        return worksheet

    def batch_update(self, body: dict) -> None:
        """Aceita os requests do cadastro. Como no Google, a chamada entra inteira ou não entra."""
        metadata = set(self._metadata)
        appends: list[dict] = []
        cells: list[tuple[int, int, dict]] = []
        reserving = False
        for request in body["requests"]:
            kind, data = next(iter(request.items()))
            if kind == "appendDimension":
                appends.append(data)
            elif kind == "createDeveloperMetadata":
                key = data["developerMetadata"]["metadataId"]
                if key in metadata:
                    raise _api_error(f"Developer metadata {key} already exists.")
                metadata.add(key)
                reserving = True
            elif kind == "deleteDeveloperMetadata":
                lookup = data["dataFilter"]["developerMetadataLookup"]
                metadata.discard(lookup["metadataId"])
            else:
                start = data["start"]
                entered = data["rows"][0]["values"][0]["userEnteredValue"]
                cells.append((start["rowIndex"] + 1, start["columnIndex"] + 1, entered))
        if not reserving:
            raise_pending_write()

        # Uma aba só: o `sheetId` dos requests é sempre o dela.
        worksheet = next(iter(self._worksheets.values()))
        for data in appends:
            worksheet.append_rows_to_grid(data["length"])
        worksheet.write_cells(cells)
        self._metadata = metadata


class _FakeClient:
    """Cada instância guarda a própria cópia dos dados: o que o teste grava vale só até a
    reconexão ou a saída."""

    def __init__(self) -> None:
        grid = [list(HEADER), *deepcopy(rows())]
        self._spreadsheet = _FakeSpreadsheet({TAB: _FakeWorksheet(grid)})

    def open_by_key(self, key: str) -> _FakeSpreadsheet:
        return self._spreadsheet


def create_sheets_client() -> _FakeClient:
    raise_pending_connect()
    return _FakeClient()
