"""Planilha falsa (`create_sheets_client`): a gravação do cadastro como o Google a faria.

Cenários:
- cada tipo digitado aparece como a planilha mostraria;
- fórmulas calculadas depois dos valores do mesmo lote, entre si, com célula vazia valendo zero;
- marcador repetido recusa o lote inteiro; marcador apagado libera o id;
- linhas acrescentadas contam na aba; cada cliente começa da mesma planilha.

Fora deste arquivo: a leitura (coberta por quem a usa) e as falhas programadas (`test_faults.py`).
"""

import pytest
from gspread.exceptions import APIError

from maria_cacau_backend.testing import create_sheets_client


def worksheet(client: object | None = None) -> object:
    client = client or create_sheets_client()
    return client.open_by_key("planilha-de-teste").worksheet("Cadastro")


def cell(row: int, col: int, kind: str, value: object) -> dict:
    return {
        "updateCells": {
            "start": {"sheetId": 0, "rowIndex": row - 1, "columnIndex": col - 1},
            "rows": [{"values": [{"userEnteredValue": {kind: value}}]}],
            "fields": "userEnteredValue",
        }
    }


def marker(key: int) -> dict:
    return {"createDeveloperMetadata": {"developerMetadata": {"metadataId": key}}}


def unmark(key: int) -> dict:
    lookup = {"metadataId": key}
    return {
        "deleteDeveloperMetadata": {"dataFilter": {"developerMetadataLookup": lookup}}
    }


def send(tab: object, *requests: dict) -> None:
    tab.spreadsheet.batch_update({"requests": list(requests)})


class TestWriting:
    @pytest.mark.parametrize(
        ("col", "kind", "value", "shown"),
        [
            (1, "numberValue", 91010.0, "91010,0"),
            (13, "numberValue", 46402, "15/01/2027"),
            (19, "numberValue", 1234567.5, "1.234.567,50"),
            (42, "numberValue", 12, "12"),
            (28, "boolValue", False, "FALSE"),
            (28, "boolValue", True, "TRUE"),
            (5, "stringValue", "=1+1", "=1+1"),
        ],
    )
    def test_value_is_shown_as_the_sheet_would(
        self, col: int, kind: str, value: object, shown: str
    ) -> None:
        """Pedido com uma casa, data por extenso, número brasileiro, TRUE/FALSE e texto sem conversão."""
        # Given
        tab = worksheet()

        # When
        send(tab, cell(40, col, kind, value))

        # Then
        assert tab.row_values(40)[col - 1] == shown

    def test_formulas_see_every_value_and_formula_of_the_batch(self) -> None:
        """A fórmula vem antes dos operandos e usa outra fórmula; texto "1.234,50" e célula vazia contam."""
        # Given
        tab = worksheet()

        # When
        send(
            tab,
            cell(40, 1, "formulaValue", "=(B40-(C40))*-1+D40"),
            cell(40, 2, "formulaValue", "=E40*F40"),
            cell(40, 3, "stringValue", "1.234,50"),
            cell(40, 5, "numberValue", 12),
            cell(40, 6, "numberValue", 100.5),
        )

        # Then
        assert tab.row_values(40)[:2] == ["28,50", "1.206,00"]

    def test_duplicate_marker_refuses_the_whole_batch(self) -> None:
        """Como no Google: nada do lote entra, nem as linhas, nem o marcador novo."""
        # Given
        tab = worksheet()
        send(tab, marker(910100), cell(40, 1, "numberValue", 91010.0))
        rows = tab.row_count

        # When
        with pytest.raises(APIError, match="already exists"):
            send(
                tab,
                {"appendDimension": {"sheetId": 0, "dimension": "ROWS", "length": 5}},
                marker(910110),
                marker(910100),
                cell(40, 1, "numberValue", 1.0),
            )

        # Then
        assert tab.row_values(40) == ["91010,0"]
        assert tab.row_count == rows
        send(tab, marker(910110))

    def test_deleted_marker_can_be_created_again(self) -> None:
        """Apagar libera o id."""
        # Given
        tab = worksheet()
        send(tab, marker(910100))
        send(tab, unmark(910100))

        # When
        send(tab, marker(910100), cell(40, 1, "numberValue", 91010.0))

        # Then
        assert tab.row_values(40) == ["91010,0"]

    def test_appended_rows_count_in_the_tab(self) -> None:
        """As linhas acrescentadas somam às que a aba tinha."""
        # Given
        tab = worksheet()
        rows = tab.row_count

        # When
        send(
            tab, {"appendDimension": {"sheetId": 0, "dimension": "ROWS", "length": 25}}
        )

        # Then
        assert tab.row_count == rows + 25

    def test_new_client_starts_from_the_original_sheet(self) -> None:
        """O que um cliente gravou não aparece no próximo, nem o marcador."""
        # Given
        first = worksheet()
        send(first, marker(910100), cell(2, 5, "stringValue", "Gravado"))

        # When
        second = worksheet()
        send(second, marker(910100))

        # Then
        assert second.row_values(2)[4] != "Gravado"
