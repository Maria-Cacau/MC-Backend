"""`_SheetsViewModel`: leitura por data e por número e gravação do Meta, sobre a planilha falsa.

Cenários de `fetch`:
- pedidos de um dia, de vários dias não seguidos e de um dia sem pedido;
- data da célula e da busca nos dois formatos de ano;
- mais de 100 intervalos de linhas (lote da API); linha maior que o cabeçalho é erro;
- colunas achadas pelo título (caixa, quebra de linha, título alternativo), em qualquer posição;
- sem a coluna da data: erro.

Cenários de `fetch_by_order_number`:
- "90003" acha "90003,0"; ponto e hífen valem como vírgula; pedido ausente é `None`;
- depois de uma busca, célula editada, linha inserida acima ou último pedido apagado não enganam a próxima;
- sem a coluna do pedido: erro.

Cenários de `update_order`:
- Status e data gravados na célula certa do pedido certo, sem tocar no resto, e achados pelos títulos
  literais da planilha;
- com o app aberto: linha inserida acima, coluna inserida antes das colunas do Meta ou antes do
  pedido, título da coluna trocado;
- pedido ausente, coluna ausente e falha do Google: erro e nada gravado.

- cache da linha do pedido: a segunda busca do mesmo pedido lê só a linha; outro pedido ou linha trocada lê a
  coluna PEDIDO de novo; linha curta volta completa.

Cenários de `reserve`:
- próximo número depois do último ",0", na linha seguinte ao último PEDIDO preenchido, só o número;
- marcador e número num lote; recusa por marcador repetido tenta de novo (até 3), marcador órfão é apagado;
  outro erro do Google sobe na hora;
- reposição: próximo sufixo do original, sem contar o 9; sem sufixo livre (DS24) ou original ausente;
- pedido que não cabe, coluna ausente ou aba sem pedido: nenhum número ocupado;
- linhas criadas só quando a aba acaba.

Cenários de `write_order`:
- na última linha com o número, num lote com a remoção do marcador; repetir não duplica;
- outro comprador na linha, número ausente, coluna ausente e recusa do Google: nada gravado;
- cabeçalho relido antes de reservar e de gravar.

Fora deste arquivo: erros de leitura do Google (rede, aba renomeada), a contagem de chamadas da cota e o
encaixe do pedido nas colunas (`test_order_row.py`).
"""

import pytest

from maria_cacau_backend.data_source import SheetCols
from maria_cacau_backend.data_source._viewmodel import _SheetsViewModel
from maria_cacau_backend.data_source.errors._errors import (
    ApiQuotaExceededError,
    ApiUnexpectedResponseError,
    OrderNotFoundError,
    SheetColumnNotFoundError,
    SheetWriteError,
    TooManyPaymentsError,
    TooManyReplacementsError,
    UnexpectedSheetStructureError,
)
from tests.mocks.google_sheet import (
    SpreadsheetSpy,
    StaleRowsSpreadsheet,
    api_error,
    cadastro_header,
)
from tests.mocks.new_order import new_order, payments
from tests.mocks.sheet import SheetBuilder

HEADER = ["Pedido", "Data", "Total", "Meta Status", "Meta Dt Envio"]


def grid() -> list[list[str]]:
    return [
        list(HEADER),
        ["90001,0", "07/12/2026", "25,00"],
        ["90002,0", "08/12/26", "10,00", "Enviado", "05/12/2026"],
        ["90003,0", "08/12/2026", "30,00"],
        ["90004,0", "15/12/2026", "40,00"],
    ]


def view_model(builder: SheetBuilder) -> _SheetsViewModel:
    return _SheetsViewModel(builder.client, "planilha")


class TestFetch:
    def test_returns_only_orders_of_the_day(self) -> None:
        """Os pedidos do dia chegam com todas as colunas, pelo título em minúsculas."""
        # Given
        vm = view_model(SheetBuilder(grid()))

        # When
        result = vm.fetch({"08/12/2026"})

        # Then
        assert result == [
            {
                "pedido": "90002,0",
                "data": "08/12/26",
                "total": "10,00",
                "meta status": "Enviado",
                "meta dt envio": "05/12/2026",
            },
            {
                "pedido": "90003,0",
                "data": "08/12/2026",
                "total": "30,00",
                "meta status": "",
                "meta dt envio": "",
            },
        ]

    @pytest.mark.parametrize("requested", ["08/12/2026", "08/12/26"])
    def test_cell_with_two_or_four_digit_year_matches_either_request(
        self, requested: str
    ) -> None:
        """ "08/12/26" e "08/12/2026" na planilha são o mesmo dia, qualquer que seja o formato pedido."""
        # Given
        vm = view_model(SheetBuilder(grid()))

        # When
        result = vm.fetch({requested})

        # Then
        assert [row["pedido"] for row in result] == ["90002,0", "90003,0"]

    def test_several_days_not_next_to_each_other(self) -> None:
        """Dias com linhas separadas trazem cada pedido, na ordem da planilha."""
        # Given
        vm = view_model(SheetBuilder(grid()))

        # When
        result = vm.fetch({"15/12/2026", "07/12/2026"})

        # Then
        assert [row["pedido"] for row in result] == ["90001,0", "90004,0"]

    def test_short_rows_are_padded_to_the_header(self) -> None:
        """A API corta as células vazias do fim: o pedido volta com todas as colunas do cabeçalho."""
        # Given
        vm = view_model(SheetBuilder(grid()))

        # When
        [order] = vm.fetch({"07/12/2026"})

        # Then
        assert order == {
            "pedido": "90001,0",
            "data": "07/12/2026",
            "total": "25,00",
            "meta status": "",
            "meta dt envio": "",
        }

    def test_day_without_orders_is_empty(self) -> None:
        """Nenhuma linha no dia: lista vazia."""
        # Given
        vm = view_model(SheetBuilder(grid()))

        # When
        result = vm.fetch({"09/12/2026"})

        # Then
        assert result == []

    def test_more_than_one_batch_of_ranges_is_read(self) -> None:
        """101 pedidos do mesmo dia, em linhas não vizinhas, passam do primeiro lote de 100 intervalos."""
        # Given
        rows = [list(HEADER)]
        for n in range(101):
            rows.append([f"{n},0", "07/12/2026", "1,00"])
            rows.append([f"x{n},0", "08/12/2026", "1,00"])
        vm = view_model(SheetBuilder(rows))

        # When
        result = vm.fetch({"07/12/2026"})

        # Then
        assert [row["pedido"] for row in result] == [f"{n},0" for n in range(101)]

    def test_row_longer_than_header_is_an_error(self) -> None:
        """Dado fora das colunas do cabeçalho indica planilha com outra estrutura."""
        # Given
        rows = grid()
        rows[1].extend(["", "", "sobra"])
        vm = view_model(SheetBuilder(rows))

        # When / Then
        with pytest.raises(UnexpectedSheetStructureError):
            vm.fetch({"07/12/2026"})

    @pytest.mark.parametrize(
        "header",
        [
            ["Total", "DATA", "Pedido"],
            ["Pedido", "Total", "Data\nPostagem"],
            ["Pedido", "  data   postagem ", "Total"],
        ],
    )
    def test_date_column_is_found_by_title_wherever_it_is(
        self, header: list[str]
    ) -> None:
        """O título decide a coluna: caixa, quebra de linha e o nome alternativo valem, em qualquer posição."""
        # Given
        date_col = next(i for i, title in enumerate(header) if "data" in title.lower())
        row = ["x"] * len(header)
        row[date_col] = "07/12/2026"
        vm = view_model(SheetBuilder([header, row]))

        # When
        result = vm.fetch({"07/12/2026"})

        # Then
        assert len(result) == 1

    def test_without_date_column_is_an_error(self) -> None:
        """Sem a coluna da data, ler tudo devolveria pedidos de outros dias."""
        # Given
        vm = view_model(SheetBuilder([["Pedido", "Total"], ["90001,0", "25,00"]]))

        # When / Then
        with pytest.raises(SheetColumnNotFoundError) as error:
            vm.fetch({"07/12/2026"})
        assert error.value.column == "data"


class TestFetchByOrderNumber:
    @pytest.mark.parametrize("typed", ["90003", "90003.0", "90003-0", " 90003 "])
    def test_number_finds_the_order(self, typed: str) -> None:
        """Sem separador vale ",0"; ponto e hífen são a vírgula."""
        # Given
        vm = view_model(SheetBuilder(grid()))

        # When
        result = vm.fetch_by_order_number(typed)

        # Then
        assert result == {
            "pedido": "90003,0",
            "data": "08/12/2026",
            "total": "30,00",
            "meta status": "",
            "meta dt envio": "",
        }

    def test_cell_without_comma_matches_the_number(self) -> None:
        """A célula do pedido sem a vírgula também é achada."""
        # Given
        rows = grid()
        rows.append(["90005", "09/12/2026", "5,00"])
        vm = view_model(SheetBuilder(rows))

        # When
        result = vm.fetch_by_order_number("90005,0")

        # Then
        assert result["total"] == "5,00"

    def test_missing_order_is_none(self) -> None:
        """Pedido que não está na planilha não é erro."""
        # Given
        vm = view_model(SheetBuilder(grid()))

        # When
        result = vm.fetch_by_order_number("99999")

        # Then
        assert result is None

    def test_second_lookup_sees_the_edited_cell(self) -> None:
        """Quem edita a planilha com o app aberto não é desmentido pela busca anterior."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.fetch_by_order_number("90003")
        builder.grid[3][2] = "99,00"

        # When
        result = vm.fetch_by_order_number("90003")

        # Then
        assert result["total"] == "99,00"

    def test_second_lookup_of_the_same_order_does_not_reread_the_order_column(
        self,
    ) -> None:
        """Linha já localizada: a segunda busca lê só a linha, não a coluna PEDIDO inteira."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.fetch_by_order_number("90003")
        builder.worksheet.batch_reads.clear()

        # When
        result = vm.fetch_by_order_number("90003")

        # Then
        assert builder.worksheet.column_reads == [1]
        assert builder.worksheet.batch_reads == [["4:4"]]
        assert result["pedido"] == "90003,0"

    def test_other_order_is_a_cache_miss(self) -> None:
        """Pedido ainda não localizado lê a coluna PEDIDO de novo."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.fetch_by_order_number("90003")

        # When
        result = vm.fetch_by_order_number("90004")

        # Then
        assert builder.worksheet.column_reads == [1, 1]
        assert result["pedido"] == "90004,0"

    def test_stale_row_is_a_cache_miss(self) -> None:
        """Linha guardada que mudou de dono obriga a ler a coluna PEDIDO de novo."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.fetch_by_order_number("90003")
        builder.insert_row(1, ["90000,0", "01/12/2026", "1,00"])

        # When
        vm.fetch_by_order_number("90003")

        # Then
        assert builder.worksheet.column_reads == [1, 1]

    def test_second_lookup_after_row_inserted_above(self) -> None:
        """A linha guardada passa a ser de outro pedido: a busca acha o pedido onde ele foi parar."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.fetch_by_order_number("90003")
        builder.insert_row(1, ["90000,0", "01/12/2026", "1,00"])

        # When
        result = vm.fetch_by_order_number("90003")

        # Then
        assert result["pedido"] == "90003,0"
        assert result["total"] == "30,00"

    def test_second_lookup_after_last_order_was_deleted(self) -> None:
        """Pedido da última linha apagado depois de achado volta `None`."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        number = "90004,0"
        vm.fetch_by_order_number(number)
        builder.delete_row(4)

        # When
        result = vm.fetch_by_order_number(number)

        # Then
        assert result is None

    def test_without_order_column_is_an_error(self) -> None:
        """Sem a coluna do pedido não há como achá-lo."""
        # Given
        vm = view_model(SheetBuilder([["Data", "Total"], ["07/12/2026", "25,00"]]))

        # When / Then
        with pytest.raises(SheetColumnNotFoundError) as error:
            vm.fetch_by_order_number("90001")
        assert error.value.column == "pedido"


class TestUpdateOrder:
    def test_writes_status_and_date_in_the_orders_row(self) -> None:
        """Os dois valores vão para as colunas Meta do pedido pedido; o resto da planilha fica igual."""
        # Given
        builder = SheetBuilder(grid())

        # When
        view_model(builder).update_order(
            "90003", {"meta status": "Enviado", "meta dt envio": "13/12/2026"}
        )

        # Then
        assert builder.grid == [
            list(HEADER),
            ["90001,0", "07/12/2026", "25,00"],
            ["90002,0", "08/12/26", "10,00", "Enviado", "05/12/2026"],
            ["90003,0", "08/12/2026", "30,00", "Enviado", "13/12/2026"],
            ["90004,0", "15/12/2026", "40,00"],
        ]

    def test_meta_columns_are_found_by_their_literal_titles(self) -> None:
        """Os títulos "Meta Status" e "Meta Dt Envio" da planilha são os que o enum de colunas nomeia."""
        # Given
        builder = SheetBuilder(
            [["Pedido", "Meta Status", "Meta Dt Envio"], ["90001,0"]]
        )

        # When
        view_model(builder).update_order(
            "90001",
            {SheetCols.META_STATUS: "Enviado", SheetCols.META_SENT: "13/12/2026"},
        )

        # Then
        assert builder.grid[1] == ["90001,0", "Enviado", "13/12/2026"]

    def test_writes_only_the_given_field(self) -> None:
        """Gravar só o status não apaga a data que já estava lá."""
        # Given
        builder = SheetBuilder(grid())

        # When
        view_model(builder).update_order("90002,0", {"meta status": "Erro"})

        # Then
        assert builder.grid[2] == ["90002,0", "08/12/26", "10,00", "Erro", "05/12/2026"]

    def test_row_inserted_above_with_app_open(self) -> None:
        """Linha inserida acima: a gravação vai para o pedido certo, não para a linha antiga."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.update_order("90003", {"meta status": "Erro"})
        builder.insert_row(1, ["90000,0", "01/12/2026", "1,00"])

        # When
        vm.update_order("90003", {"meta status": "Enviado"})

        # Then
        assert builder.grid == [
            list(HEADER),
            ["90000,0", "01/12/2026", "1,00"],
            ["90001,0", "07/12/2026", "25,00"],
            ["90002,0", "08/12/26", "10,00", "Enviado", "05/12/2026"],
            ["90003,0", "08/12/2026", "30,00", "Enviado"],
            ["90004,0", "15/12/2026", "40,00"],
        ]

    def test_column_inserted_before_meta_columns_with_app_open(self) -> None:
        """Coluna nova antes das colunas do Meta: o valor cai nas colunas pelo título, e a nova fica vazia."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.fetch_by_order_number("90003")
        builder.insert_column(3, "Obs")

        # When
        vm.update_order(
            "90003", {"meta status": "Enviado", "meta dt envio": "13/12/2026"}
        )

        # Then
        assert builder.grid == [
            ["Pedido", "Data", "Total", "Obs", "Meta Status", "Meta Dt Envio"],
            ["90001,0", "07/12/2026", "25,00", ""],
            ["90002,0", "08/12/26", "10,00", "", "Enviado", "05/12/2026"],
            ["90003,0", "08/12/2026", "30,00", "", "Enviado", "13/12/2026"],
            ["90004,0", "15/12/2026", "40,00", ""],
        ]

    def test_column_inserted_before_order_column_with_app_open(self) -> None:
        """Coluna nova antes do pedido: o pedido é achado na coluna onde está agora."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.fetch_by_order_number("90003")
        builder.insert_column(0, "Id", "z")

        # When
        vm.update_order("90003", {"meta status": "Enviado"})

        # Then
        assert builder.grid == [
            ["Id", "Pedido", "Data", "Total", "Meta Status", "Meta Dt Envio"],
            ["z", "90001,0", "07/12/2026", "25,00"],
            ["z", "90002,0", "08/12/26", "10,00", "Enviado", "05/12/2026"],
            ["z", "90003,0", "08/12/2026", "30,00", "Enviado"],
            ["z", "90004,0", "15/12/2026", "40,00"],
        ]

    def test_column_inserted_before_order_only_with_order_last(self) -> None:
        """Com o pedido na última coluna, a coluna nova antes dele desloca só o pedido."""
        # Given
        rows = [
            ["Meta Status", "Meta Dt Envio", "Pedido"],
            ["", "", "90001,0"],
            ["", "", "90002,0"],
        ]
        builder = SheetBuilder(rows)
        vm = view_model(builder)
        vm.update_order("90001", {"meta status": "Erro"})
        builder.insert_column(2, "Obs")

        # When
        vm.update_order("90001", {"meta status": "Enviado"})

        # Then
        assert builder.grid == [
            ["Meta Status", "Meta Dt Envio", "Obs", "Pedido"],
            ["Enviado", "", "", "90001,0"],
            ["", "", "", "90002,0"],
        ]

    def test_meta_column_retitled_with_app_open_is_not_written(self) -> None:
        """Título trocado: a coluna que estava ali não é mais a do Meta, e nada é sobrescrito."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.update_order("90003", {"meta status": "Erro"})
        builder.grid[0][3] = "Observação"

        # When / Then
        with pytest.raises(SheetColumnNotFoundError) as error:
            vm.update_order("90003", {"meta status": "Enviado"})
        assert error.value.column == "meta status"
        assert builder.grid[3] == ["90003,0", "08/12/2026", "30,00", "Erro"]

    def test_missing_order_is_not_created(self) -> None:
        """Pedido que não existe é erro, e a planilha não ganha linha."""
        # Given
        builder = SheetBuilder(grid())

        # When / Then
        with pytest.raises(OrderNotFoundError) as error:
            view_model(builder).update_order("99999", {"meta status": "Enviado"})
        assert error.value.number == "99999"
        assert builder.grid == grid()

    def test_order_deleted_after_being_known_is_not_found(self) -> None:
        """Pedido apagado com o app aberto: nada é gravado na linha que ficou no lugar."""
        # Given
        builder = SheetBuilder(grid())
        vm = view_model(builder)
        vm.update_order("90003", {"meta status": "Erro"})
        builder.delete_row(3)
        before = [list(row) for row in builder.grid]

        # When / Then
        with pytest.raises(OrderNotFoundError):
            vm.update_order("90003", {"meta status": "Enviado"})
        assert builder.grid == before

    def test_missing_second_meta_column_writes_nothing(self) -> None:
        """Se uma das colunas pedidas não existe, a outra também não é gravada."""
        # Given
        rows = grid()
        for row in rows:
            del row[4:]
        builder = SheetBuilder(rows)

        # When / Then
        with pytest.raises(SheetColumnNotFoundError) as error:
            view_model(builder).update_order(
                "90003", {"meta status": "Enviado", "meta dt envio": "13/12/2026"}
            )
        assert error.value.column == "meta dt envio"
        assert builder.grid[3] == ["90003,0", "08/12/2026", "30,00"]

    def test_without_order_column_is_an_error(self) -> None:
        """Sem a coluna do pedido não há como saber a linha."""
        # Given
        builder = SheetBuilder([["Data", "Meta Status"], ["07/12/2026", ""]])

        # When / Then
        with pytest.raises(SheetColumnNotFoundError) as error:
            view_model(builder).update_order("90001", {"meta status": "Enviado"})
        assert error.value.column == "pedido"

    def test_google_refusing_the_write_is_a_write_error(self) -> None:
        """A falha da gravação chega como erro de gravação, com a causa."""
        # Given
        cause = RuntimeError("recusado")
        vm = view_model(SheetBuilder(grid(), write_error=cause))

        # When / Then
        with pytest.raises(SheetWriteError) as error:
            vm.update_order("90003", {"meta status": "Enviado"})
        assert error.value.cause is cause


def cadastro(*numbers: str) -> SheetBuilder:
    """Aba "Cadastro" com um pedido de "Outra Pessoa" por número, nas 92 colunas."""
    header = cadastro_header()
    rows = [[number, "", "", "", "Outra Pessoa"] for number in numbers]
    return SheetBuilder([header, *rows])


def snapshot(builder: SheetBuilder) -> list[list[str]]:
    return [list(row) for row in builder.grid]


def duplicate_marker() -> object:
    return api_error("Developer metadata 910100 already exists.")


class TestReserve:
    def test_next_number_follows_the_last_order_not_a_replacement(self) -> None:
        """Reposições e célula sem número no fim da aba não contam; só o número é gravado, depois delas."""
        # Given
        builder = cadastro("91009,0", "26512,0", "26512,1", "26512,2", "obs")
        before = snapshot(builder)

        # When
        number = view_model(builder).reserve(new_order())

        # Then
        assert number == "26513,0"
        assert builder.grid == [*before, ["26513,0"]]

    def test_row_comes_after_the_last_filled_order_cell(self) -> None:
        """Buraco no meio não é reaproveitado, e o que há nas outras colunas da linha fica."""
        # Given
        builder = cadastro("90001,0", "", "90002,0")
        builder.grid.append(["", "nota solta"])

        # When
        view_model(builder).reserve(new_order())

        # Then
        assert builder.grid[2][0] == ""
        assert builder.grid[4] == ["90003,0", "nota solta"]

    def test_number_and_marker_go_in_one_batch(self) -> None:
        """O marcador tem id único por número e vai junto da gravação do número."""
        # Given
        builder = cadastro("91009,0")
        spy = SpreadsheetSpy(builder)

        # When
        view_model(builder).reserve(new_order())

        # Then
        assert spy.bodies == [
            [
                {
                    "createDeveloperMetadata": {
                        "developerMetadata": {
                            "metadataId": 910100,
                            "metadataKey": "reserva",
                            "visibility": "DOCUMENT",
                            "location": {"sheetId": 0},
                        }
                    }
                },
                {
                    "updateCells": {
                        "start": {"sheetId": 0, "rowIndex": 2, "columnIndex": 0},
                        "rows": [
                            {"values": [{"userEnteredValue": {"numberValue": 91010.0}}]}
                        ],
                        "fields": "userEnteredValue",
                    }
                },
            ]
        ]

    def test_two_reservations_do_not_share_a_row(self) -> None:
        """Outra reserva entra entre a leitura e a gravação: o marcador recusa e a segunda leitura avança."""
        # Given
        builder = cadastro("90001,0")
        spy = SpreadsheetSpy(builder)
        other = view_model(builder)
        others: list[str] = []
        spy.before_next = lambda: others.append(other.reserve(new_order()))

        # When
        number = view_model(builder).reserve(new_order())

        # Then
        assert (others, number) == (["90002,0"], "90003,0")
        assert [row[0] for row in builder.grid[2:]] == ["90002,0", "90003,0"]
        assert "deleteDeveloperMetadata" not in spy.bodies[-1][0]

    def test_marker_left_by_an_erased_number_is_removed(self) -> None:
        """Número apagado à mão deixa o marcador: a nova tentativa o apaga no mesmo lote e usa o número."""
        # Given
        builder = cadastro("90001,0")
        spy = SpreadsheetSpy(builder)
        vm = view_model(builder)
        vm.reserve(new_order())
        builder.grid[2][0] = ""

        # When
        number = vm.reserve(new_order())

        # Then
        assert number == "90002,0"
        assert builder.grid[2] == ["90002,0"]
        assert spy.bodies[-1][0] == {
            "deleteDeveloperMetadata": {
                "dataFilter": {"developerMetadataLookup": {"metadataId": 900020}}
            }
        }
        assert "createDeveloperMetadata" in spy.bodies[-1][1]

    def test_third_attempt_still_reserves(self) -> None:
        """Duas recusas por marcador repetido ainda deixam uma tentativa."""
        # Given
        builder = cadastro("91009,0")
        SpreadsheetSpy(builder, errors=(duplicate_marker(), duplicate_marker()))

        # When
        number = view_model(builder).reserve(new_order())

        # Then
        assert number == "91010,0"
        assert builder.grid[2] == ["91010,0"]

    def test_gives_up_after_three_refusals(self) -> None:
        """A terceira recusa vira erro e a planilha fica como estava."""
        # Given
        builder = cadastro("91009,0")
        spy = SpreadsheetSpy(
            builder, errors=tuple(duplicate_marker() for _ in range(4))
        )
        before = snapshot(builder)

        # When / Then
        with pytest.raises(ApiUnexpectedResponseError):
            view_model(builder).reserve(new_order())
        assert len(spy.bodies) == 3
        assert builder.grid == before

    @pytest.mark.parametrize(
        ("status", "expected"),
        [(400, ApiUnexpectedResponseError), (429, ApiQuotaExceededError)],
    )
    def test_other_google_errors_are_not_retried(
        self, status: int, expected: type[Exception]
    ) -> None:
        """Só o marcador repetido é tentado de novo."""
        # Given
        builder = cadastro("91009,0")
        spy = SpreadsheetSpy(builder, errors=(api_error("Invalid range.", status),))
        before = snapshot(builder)

        # When / Then
        with pytest.raises(expected):
            view_model(builder).reserve(new_order())
        assert len(spy.bodies) == 1
        assert builder.grid == before

    @pytest.mark.parametrize("numbers", [(), ("26512,1", "obs")])
    def test_without_an_order_to_follow_is_an_error(
        self, numbers: tuple[str, ...]
    ) -> None:
        """Aba sem nenhum pedido original não inventa número."""
        # Given
        builder = cadastro(*numbers)
        before = snapshot(builder)

        # When / Then
        with pytest.raises(ApiUnexpectedResponseError):
            view_model(builder).reserve(new_order())
        assert builder.grid == before

    def test_order_that_does_not_fit_takes_no_number(self) -> None:
        """7 parcelas: DS23 antes de qualquer gravação."""
        # Given
        builder = cadastro("91009,0")
        spy = SpreadsheetSpy(builder)

        # When / Then
        with pytest.raises(TooManyPaymentsError):
            view_model(builder).reserve(new_order(payments=payments(7)))
        assert spy.bodies == []

    @pytest.mark.parametrize("title", ["Pedido", "Total"])
    def test_missing_column_takes_no_number(self, title: str) -> None:
        """Sem a coluna do número, ou uma que o pedido usa, nada é gravado."""
        # Given
        builder = cadastro("91009,0")
        builder.grid[0][builder.grid[0].index(title)] = "?"
        spy = SpreadsheetSpy(builder)

        # When / Then
        with pytest.raises(SheetColumnNotFoundError) as error:
            view_model(builder).reserve(new_order())
        assert error.value.column == title.lower()
        assert spy.bodies == []

    def test_header_is_read_again(self) -> None:
        """Coluna inserida com o app aberto: o número vai para onde "Pedido" está agora."""
        # Given
        builder = cadastro("90001,0")
        vm = view_model(builder)
        vm.reserve(new_order())
        builder.insert_column(0, "Obs")

        # When
        number = vm.reserve(new_order())

        # Then
        assert number == "90003,0"
        assert builder.grid[3] == ["", "90003,0"]

    @pytest.mark.parametrize(
        ("spare_rows", "appended"),
        [
            (
                0,
                [{"appendDimension": {"sheetId": 0, "dimension": "ROWS", "length": 1}}],
            ),
            (1, []),
        ],
    )
    def test_rows_are_appended_only_when_the_tab_is_full(
        self, spare_rows: int, appended: list[dict]
    ) -> None:
        """Última linha da aba ainda serve; passando dela, a linha é criada no mesmo lote."""
        # Given
        builder = cadastro("91009,0")
        spy = StaleRowsSpreadsheet(builder, spare_rows)

        # When
        view_model(builder).reserve(new_order())

        # Then
        assert [r for r in spy.bodies[0] if "appendDimension" in r] == appended

    def test_row_count_is_fresh_after_appending(self) -> None:
        """Depois de criar linhas, a contagem em cache não vale mais: a próxima cria só a que falta."""
        # Given
        builder = cadastro("91009,0")
        spy = StaleRowsSpreadsheet(builder)
        vm = view_model(builder)
        vm.reserve(new_order())

        # When
        vm.reserve(new_order())

        # Then
        assert spy.bodies[1][0]["appendDimension"]["length"] == 1


class TestReserveReplacement:
    @pytest.mark.parametrize(
        ("numbers", "original", "expected"),
        [
            (("26512,0", "90001,4"), "26512", "26512,1"),
            (("26512,0", "26512,2", "26512,1"), "26512,1", "26512,3"),
            (("26512,0", "26512,9"), "26512.0", "26512,1"),
            (("26512,0", "26512,2", "26512,9"), "26512", "26512,3"),
            (("26512,0", "26512,7"), "26512", "26512,8"),
        ],
    )
    def test_next_suffix_of_the_original(
        self, numbers: tuple[str, ...], original: str, expected: str
    ) -> None:
        """Maior sufixo do mesmo pedido mais um, sem contar o 9, gravado no fim da aba."""
        # Given
        builder = cadastro(*numbers)

        # When
        number = view_model(builder).reserve(new_order(), original=original)

        # Then
        assert number == expected
        assert builder.grid[-1] == [expected]
        assert len(builder.grid) == len(numbers) + 2

    def test_marker_id_carries_the_suffix(self) -> None:
        """Id = número x 10 + sufixo."""
        # Given
        builder = cadastro("26512,0")
        spy = SpreadsheetSpy(builder)

        # When
        view_model(builder).reserve(new_order(), original="26512")

        # Then
        marker = spy.bodies[0][0]["createDeveloperMetadata"]["developerMetadata"]
        assert marker["metadataId"] == 265121

    def test_after_the_eighth_replacement_is_an_error(self) -> None:
        """Não sobra sufixo: DS24 e nada gravado."""
        # Given
        builder = cadastro("26512,0", "26512,8")
        before = snapshot(builder)

        # When / Then
        with pytest.raises(TooManyReplacementsError) as error:
            view_model(builder).reserve(new_order(), original="26512")
        assert (error.value.code, error.value.number) == ("DS24", "26512")
        assert error.value.user_message == (
            "Este pedido já atingiu o limite de reposições."
        )
        assert builder.grid == before

    @pytest.mark.parametrize("original", ["99999", "abc"])
    def test_unknown_original_is_an_error(self, original: str) -> None:
        """Não se repõe pedido que não está na aba."""
        # Given
        builder = cadastro("26512,0")
        before = snapshot(builder)

        # When / Then
        with pytest.raises(OrderNotFoundError) as error:
            view_model(builder).reserve(new_order(), original=original)
        assert error.value.number == original
        assert builder.grid == before


class TestWriteOrder:
    def test_writes_on_the_last_row_with_the_number(self) -> None:
        """Número repetido na aba: a linha reservada é a última, e a primeira fica intacta."""
        # Given
        builder = cadastro("90002,0", "90002,0")
        builder.grid[2] = ["90002,0"]
        first = list(builder.grid[1])

        # When
        view_model(builder).write_order("90002", new_order())

        # Then
        assert builder.grid[1] == first
        assert builder.grid[2][4] == "Ana Souza"
        assert builder.grid[2][19] == "126,00"
        assert len(builder.grid) == 3

    def test_values_and_marker_removal_go_in_one_batch(self) -> None:
        """Uma chamada só: as células do pedido e, por último, a remoção do marcador."""
        # Given
        builder = cadastro("91009,0")
        spy = SpreadsheetSpy(builder)
        vm = view_model(builder)
        number = vm.reserve(new_order())
        spy.bodies.clear()

        # When
        vm.write_order(number, new_order())

        # Then
        [batch] = spy.bodies
        assert batch[-1] == {
            "deleteDeveloperMetadata": {
                "dataFilter": {"developerMetadataLookup": {"metadataId": 910100}}
            }
        }
        assert {next(iter(request)) for request in batch[:-1]} == {"updateCells"}
        assert {r["updateCells"]["start"]["rowIndex"] for r in batch[:-1]} == {2}

    def test_repeating_the_write_does_not_duplicate(self) -> None:
        """Gravar de novo o mesmo pedido deixa a planilha igual."""
        # Given
        builder = cadastro("90001,0")
        vm = view_model(builder)
        number = vm.reserve(new_order())
        vm.write_order(number, new_order())
        written = snapshot(builder)

        # When
        vm.write_order(number, new_order())

        # Then
        assert builder.grid == written

    def test_row_of_another_buyer_is_not_overwritten(self) -> None:
        """A linha do número já tem outro comprador: erro e nenhuma gravação."""
        # Given
        builder = cadastro("90001,0")
        spy = SpreadsheetSpy(builder)
        before = snapshot(builder)

        # When / Then
        with pytest.raises(OrderNotFoundError) as error:
            view_model(builder).write_order("90001,0", new_order())
        assert error.value.number == "90001,0"
        assert spy.bodies == []
        assert builder.grid == before

    def test_number_that_left_the_sheet_is_an_error(self) -> None:
        """Sem a linha do número, nada é gravado em outra."""
        # Given
        builder = cadastro("90001,0")
        before = snapshot(builder)

        # When / Then
        with pytest.raises(OrderNotFoundError) as error:
            view_model(builder).write_order("99999,0", new_order())
        assert error.value.number == "99999,0"
        assert builder.grid == before

    def test_header_is_read_again_before_writing(self) -> None:
        """Coluna inserida entre a reserva e a gravação: valores e fórmulas seguem os títulos."""
        # Given
        builder = cadastro("90001,0")
        vm = view_model(builder)
        number = vm.reserve(new_order())
        builder.insert_column(1, "Obs")

        # When
        vm.write_order(number, new_order())

        # Then
        assert builder.grid[2][1] == ""
        assert builder.grid[2][5] == "Ana Souza"
        assert builder.grid[2][20] == "126,00"

    @pytest.mark.parametrize("title", ["Pedido", "Nome Comprador"])
    def test_missing_column_writes_nothing(self, title: str) -> None:
        """Coluna sumida depois da reserva: DS19 e a linha fica só com o número."""
        # Given
        builder = cadastro("90001,0")
        vm = view_model(builder)
        number = vm.reserve(new_order())
        builder.grid[0][builder.grid[0].index(title)] = "?"
        before = snapshot(builder)

        # When / Then
        with pytest.raises(SheetColumnNotFoundError) as error:
            vm.write_order(number, new_order())
        assert error.value.column == title.lower()
        assert builder.grid == before

    def test_google_refusing_the_write_keeps_the_reservation(self) -> None:
        """A falha chega como erro da fonte de dados, e a linha continua só com o número."""
        # Given
        builder = cadastro("90001,0")
        spy = SpreadsheetSpy(builder)
        vm = view_model(builder)
        number = vm.reserve(new_order())
        spy.errors.append(api_error("Backend error.", 500))
        before = snapshot(builder)

        # When / Then
        with pytest.raises(ApiUnexpectedResponseError):
            vm.write_order(number, new_order())
        assert builder.grid == before
