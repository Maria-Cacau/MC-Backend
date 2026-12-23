"""`order_cells` e `update_cell`: o pedido encaixado nas colunas da aba "Cadastro".

Cenários:
- pedido completo: cada campo na coluna do título, datas em número de série, sim/não e fixos;
- pedido mínimo: campo não informado (`None` ou vazio) não entra nem exige a coluna;
- evento e endereço: ausentes, completos e com rua/número/cidade/UF pela metade;
- até 7 produtos nas vagas; os demais no texto de "Outro Espec." com a soma em "Valor Outro";
- ajuste = acréscimo - desconto, cada um sozinho e juntos;
- fórmulas com as letras do cabeçalho e a linha pedida, também com as colunas em outra ordem;
- títulos tortos da planilha real ("-", "valor pg 1", "data 6ªpgto", "data postagem");
- coluna ausente é DS19; mais de 6 parcelas é DS23;
- tipo de cada célula no request: texto nunca vira número, data ou fórmula.

Fora deste arquivo: a reserva e a gravação na planilha (`test_viewmodel.py`).
"""

import pytest

from maria_cacau_backend.data_source._order_row import order_cells, update_cell
from maria_cacau_backend.data_source.errors._errors import (
    SheetColumnNotFoundError,
    TooManyPaymentsError,
)
from maria_cacau_backend.shared.models import (
    Address,
    Customer,
    Customization,
    Delivery,
    Event,
    NewOrder,
    NewPayment,
    ProductItem,
    Receiver,
)
from tests.mocks.google_sheet import cadastro_header
from tests.mocks.new_order import new_order, payments, products

FORMULA_TITLES = {
    *(f"Valor{n}" for n in range(1, 8)),
    "Total",
    "Quanto\nfalta\npagar?",
    "Confere Soma (zero)",
}


def cells_by_title(order: NewOrder, header: list[str] | None = None) -> dict:
    header = header or cadastro_header()
    return {
        header[col - 1]: value for col, value in order_cells(header, order, 2).items()
    }


def values_by_title(order: NewOrder, header: list[str] | None = None) -> dict:
    """Só o que o pedido informa e os fixos, sem as fórmulas."""
    cells = cells_by_title(order, header)
    return {title: v for title, v in cells.items() if title not in FORMULA_TITLES}


def full_order() -> NewOrder:
    return new_order(
        source="Instagram",
        customer=Customer(
            "Ana Souza", "Mãe", "11 98888-7777", "529.982.247-25", "ana@example.com"
        ),
        receiver=Receiver("Bia", "F", Event("Batizado", "2027-01-15")),
        customization=Customization("Beatriz", "Safari", "Bia S.", "Floral"),
        products=[
            ProductItem("Bombom", 12, 10.5, 126.0),
            ProductItem("Trufa", 30, 1200.0, 36000.0),
        ],
        delivery=Delivery(
            date="2026-12-23",
            type="Motoboy",
            receiver_name="Carla",
            address=Address(
                "01310-100",
                "Rua X",
                "123",
                "apto 45",
                "Centro",
                "São Paulo",
                "SP",
            ),
            factory_notes="sem nozes",
            motoboy_info="portaria 2",
        ),
        payments=[
            NewPayment("2026-01-01", 1500.0, "Pix", True),
            NewPayment("2027-02-03", 250.75, "Cartão", False),
        ],
        discount=15.5,
        shipping=25.9,
        pay_on_pickup=True,
    )


FIXED = {
    "Tiny": 0,
    "Valor Rótulo Clássico": 0,
    "PLP/NF Impressa": False,
    "Despachado": False,
    "D+1": False,
}


class TestOrderCells:
    def test_full_order_lands_in_the_titled_columns(self) -> None:
        """Cada campo na sua coluna; datas em número de série e sim/não em 1/0."""
        # Given
        order = full_order()

        # When
        result = values_by_title(order)

        # Then
        assert result == {
            **FIXED,
            "Como Conheceu": "Instagram",
            "Nome Comprador": "Ana Souza",
            "Parentesco": "Mãe",
            "Tel": "11 98888-7777",
            "CPF": "529.982.247-25",
            "Email": "ana@example.com",
            "Nome Bebe/Presenteado": "Bia",
            "Sexo": "F",
            "Evento": "Batizado",
            "Data Evento": 46402,
            "Nome da Etiqueta": "Beatriz",
            "Etiqueta /Tema": "Safari",
            "Nome na Caixa": "Bia S.",
            "Arte/Tecido da Caixa": "Floral",
            "Prod1": "Bombom",
            "Q1": 12,
            "$Unit1": 10.5,
            "Prod2": "Trufa",
            "Q2": 30,
            "$Unit2": 1200.0,
            "Desconto": -15.5,
            "$Frete": 25.9,
            "Vai Pagar Retira": 1,
            "Data 1ªPgto": 46023,
            "Valor Pg1": 1500.0,
            "Forma 1º Pgto": "Pix",
            "Pagou?1 0-não 1-sim": 1,
            "Data 2ªPgto": 46421,
            "Valor Pg2": 250.75,
            "Forma 2º Pgto": "Cartão",
            "Pagou?2 0-não 1-sim": 0,
            "Data": 46379,
            "Modalidade": "Motoboy",
            "Destinatário": "Carla",
            "Rua": "Rua X, 123",
            "Compl.": "apto 45",
            "Bairro": "Centro",
            "Cidade": "São Paulo - SP",
            "CEP": "01310-100",
            "Obs Fábrica": "sem nozes",
            "Info Motoboy": "portaria 2",
        }

    def test_fields_nobody_informed_are_left_out(self) -> None:
        """Sem evento, endereço, parcela, ajuste, frete ou textos opcionais, essas células não entram."""
        # Given
        order = new_order()

        # When
        result = values_by_title(order)

        # Then
        assert result == {
            **FIXED,
            "Nome Comprador": "Ana Souza",
            "Nome Bebe/Presenteado": "Bia",
            "Prod1": "Bombom",
            "Q1": 12,
            "$Unit1": 10.5,
            "Data": 46379,
            "Modalidade": "Retira",
            "Destinatário": "Ana",
        }

    def test_column_of_a_field_nobody_informed_is_not_required(self) -> None:
        """A planilha sem a coluna "CEP" aceita pedido sem endereço."""
        # Given
        header = [title for title in cadastro_header() if title != "CEP"]

        # When
        result = values_by_title(new_order(), header)

        # Then
        assert result["Modalidade"] == "Retira"

    def test_address_with_only_the_complement(self) -> None:
        """Só o complemento entra; CEP, rua e cidade vazios não viram célula."""
        # Given
        address = Address("", "", "", "Bloco 12", "", "", "")
        order = new_order(delivery=Delivery("2026-12-23", "Retira", "Ana", address))

        # When
        result = cells_by_title(order)

        # Then
        assert result["Compl."] == "Bloco 12"
        assert not {"CEP", "Rua", "Cidade"} & set(result)

    @pytest.mark.parametrize(("answer", "cell"), [(True, 1), (False, 0)])
    def test_pay_on_pickup_is_one_or_zero(self, answer: bool, cell: int) -> None:
        """ "Não" é informação: grava 0."""
        # Given
        order = new_order(pay_on_pickup=answer)

        # When
        result = cells_by_title(order)

        # Then
        assert result["Vai Pagar Retira"] == cell
        assert type(result["Vai Pagar Retira"]) is int

    @pytest.mark.parametrize(
        ("street", "number", "city", "state", "street_cell", "city_cell"),
        [
            ("Rua X", "", "Santos", "", "Rua X", "Santos"),
            ("", "123", "", "SP", "123", "SP"),
        ],
    )
    def test_address_parts_missing_leave_no_separator(
        self,
        street: str,
        number: str,
        city: str,
        state: str,
        street_cell: str,
        city_cell: str,
    ) -> None:
        """Só um dos pedaços de "rua, número" ou "cidade - UF": sem vírgula nem traço sobrando."""
        # Given
        address = Address("01310-100", street, number, None, "", city, state)
        order = new_order(delivery=Delivery("2026-12-23", "Sedex", "Ana", address))

        # When
        result = cells_by_title(order)

        # Then
        assert (result["Rua"], result["Cidade"]) == (street_cell, city_cell)

    @pytest.mark.parametrize(
        ("discount", "surcharge", "cell"),
        [(15.5, None, -15.5), (None, 1200.0, 1200.0), (0.1, 0.3, 0.2)],
    )
    def test_adjustment_is_surcharge_minus_discount(
        self, discount: float | None, surcharge: float | None, cell: float
    ) -> None:
        """Uma coluna só, somada no total: desconto negativo, acréscimo positivo, sem resto de ponto flutuante."""
        # Given
        order = new_order(discount=discount, surcharge=surcharge)

        # When
        result = cells_by_title(order)

        # Then
        assert result["Desconto"] == cell

    def test_seven_products_fill_the_slots_and_no_note(self) -> None:
        """O sétimo ainda cabe numa vaga."""
        # Given
        order = new_order(products=products(7))

        # When
        result = cells_by_title(order)

        # Then
        assert (result["Prod7"], result["Q7"], result["$Unit7"]) == (
            "Produto 7",
            17,
            7.5,
        )
        assert "Outro Espec." not in result
        assert "Valor Outro" not in result

    def test_products_past_the_slots_are_joined_with_their_sum(self) -> None:
        """O 8º em diante vão para o texto, "quantidade nome", com a soma dos totais informados."""
        # Given
        extra = [
            ProductItem("Produto 8", 8, 1.0, 10.1),
            ProductItem("Produto 9", 9, 1.0, 20.2),
        ]
        order = new_order(products=[*products(7), *extra])

        # When
        result = cells_by_title(order)

        # Then
        assert result["Outro Espec."] == "8 Produto 8 // 9 Produto 9"
        assert result["Valor Outro"] == 30.3
        assert result["Prod7"] == "Produto 7"

    def test_formulas_use_the_columns_and_the_row(self) -> None:
        """Valor de cada vaga, total, conferência da soma e quanto falta pagar, na linha pedida."""
        # Given
        header = cadastro_header()

        # When
        cells = order_cells(header, new_order(), 1234)
        result = {header[col - 1]: value for col, value in cells.items()}

        # Then
        assert {title: result[title] for title in FORMULA_TITLES} == {
            "Valor1": "=AP1234*AQ1234",
            "Valor2": "=AT1234*AU1234",
            "Valor3": "=AX1234*AY1234",
            "Valor4": "=BB1234*BC1234",
            "Valor5": "=BF1234*BG1234",
            "Valor6": "=BJ1234*BK1234",
            "Valor7": "=BN1234*BO1234",
            "Total": "=S1234+R1234+Z1234+BP1234+BL1234+BH1234+BD1234+AZ1234+AV1234"
            "+AR1234+W1234",
            "Confere Soma (zero)": "=CL1234+CH1234+CD1234+BZ1234+BV1234+BR1234-T1234",
            "Quanto\nfalta\npagar?": "=(T1234-(CN1234*CL1234+CJ1234*CH1234"
            "+CF1234*CD1234+CB1234*BZ1234+BX1234*BV1234+BT1234*BR1234))*-1+1E-13",
        }

    def test_another_column_order_moves_values_and_formulas(self) -> None:
        """Coluna nova no começo e "Total" levado para o fim: tudo segue o título, inclusive as letras."""
        # Given
        titles = cadastro_header()
        titles.remove("Total")
        header = ["Obs", *titles, "Total"]

        # When
        cells = order_cells(header, new_order(), 2)
        result = {header[col - 1]: value for col, value in cells.items()}

        # Then
        assert result["Nome Comprador"] == "Ana Souza"
        assert result["Valor1"] == "=AP2*AQ2"
        assert result["Confere Soma (zero)"] == "=CL2+CH2+CD2+BZ2+BV2+BR2-CO2"
        assert "Obs" not in result

    def test_crooked_titles_of_the_real_sheet_are_understood(self) -> None:
        """ "-" é o 4º produto, "valor pg 1" o 1º valor, "data 6ªpgto" a 3ª data e "data postagem" a entrega."""
        # Given
        crooked = {
            "Prod4": "-",
            "Valor Pg1": "Valor pg 1",
            "Data 3ªPgto": "Data 6ªPgto",
            "Data": "Data\nPostagem",
        }
        header = [crooked.get(t, t) for t in cadastro_header() if t != "Data 6ªPgto"]
        order = new_order(products=products(4), payments=payments(3))

        # When
        result = values_by_title(order, header)

        # Then
        assert result["-"] == "Produto 4"
        assert result["Valor pg 1"] == 100.0
        assert result["Data 6ªPgto"] == 46023
        assert result["Data\nPostagem"] == 46379

    @pytest.mark.xfail(
        strict=True,
        raises=AssertionError,
        reason="o cabeçalho vira dict: outra coluna '-' depois rouba a posição do 4º produto",
    )
    def test_another_dash_column_does_not_take_the_fourth_product(self) -> None:
        """Com o 4º produto titulado "-", uma segunda coluna "-" no fim não recebe o nome dele."""
        # Given
        header = ["-" if t == "Prod4" else t for t in cadastro_header()] + ["-"]
        order = new_order(products=products(4))

        # When
        cells = order_cells(header, order, 2)

        # Then
        assert cells.get(53) == "Produto 4"
        assert 93 not in cells

    @pytest.mark.parametrize("missing", ["CEP", "Total", "Forma 2º Pgto"])
    def test_missing_column_is_an_error(self, missing: str) -> None:
        """Coluna de um valor informado ou de uma fórmula: DS19 com o nome dela."""
        # Given
        header = [title for title in cadastro_header() if title != missing]

        # When / Then
        with pytest.raises(SheetColumnNotFoundError) as error:
            order_cells(header, full_order(), 2)
        assert error.value.column == missing.lower()

    def test_six_payments_fit(self) -> None:
        """A sexta parcela ocupa a última vaga."""
        # Given
        order = new_order(payments=payments(6))

        # When
        result = cells_by_title(order)

        # Then
        assert result["Valor Pg6"] == 600.0

    def test_seventh_payment_does_not_fit(self) -> None:
        """Mais de 6 parcelas é DS23, não um pedido cortado."""
        # Given
        order = new_order(payments=payments(7))

        # When / Then
        with pytest.raises(TooManyPaymentsError) as error:
            order_cells(cadastro_header(), order, 2)
        assert (error.value.code, error.value.count) == ("DS23", 7)
        assert error.value.user_message == (
            "A planilha só comporta 6 parcelas por pedido."
        )


class TestUpdateCell:
    @pytest.mark.parametrize(
        ("value", "entered"),
        [
            (True, {"boolValue": True}),
            (False, {"boolValue": False}),
            ("=1+1", {"stringValue": "=1+1"}),
            ("10-12", {"stringValue": "10-12"}),
            (0, {"numberValue": 0}),
            (1200.5, {"numberValue": 1200.5}),
        ],
    )
    def test_value_keeps_its_type(self, value: object, entered: dict) -> None:
        """O request leva o tipo do valor e a posição 0-based da célula."""
        # When
        result = update_cell(7, 1234, 92, value)

        # Then
        assert result == {
            "updateCells": {
                "start": {"sheetId": 7, "rowIndex": 1233, "columnIndex": 91},
                "rows": [{"values": [{"userEnteredValue": entered}]}],
                "fields": "userEnteredValue",
            }
        }

    def test_only_the_rows_own_formulas_are_sent_as_formulas(self) -> None:
        """A fórmula montada vai como fórmula; o texto digitado igual a uma fórmula continua texto."""
        # Given
        order = new_order(customer=Customer(name="=AP2*AQ2"))
        cells = order_cells(cadastro_header(), order, 2)

        # When
        kinds = [
            update_cell(0, 2, col, cells[col])["updateCells"]["rows"][0]["values"][0][
                "userEnteredValue"
            ]
            for col in (5, 44)
        ]

        # Then
        assert kinds == [{"stringValue": "=AP2*AQ2"}, {"formulaValue": "=AP2*AQ2"}]
