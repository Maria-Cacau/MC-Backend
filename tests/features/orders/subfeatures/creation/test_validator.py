"""`parse_order`: validação do corpo do cadastro e montagem do pedido.

Cenários:
- pedido completo vira `NewOrder` com cada campo no seu lugar, texto sem espaços nas pontas;
- opcional ausente ou nulo é aceito; corpo mínimo de retirada passa;
- obrigatórios, um por vez; telefone e endereço só dispensados em FABRICA, ENTREGA e CASA;
- quantidade inteira maior que zero; valores de zero até o teto de sanidade;
- total igual a produtos - desconto + acréscimo + frete, comparado em centavos;
- parcelas podem somar diferente do total e não têm máximo aqui;
- CPF/CNPJ, e-mail e datas ISO conferidos quando presentes;
- tipo errado de objeto, lista, texto e booleano;
- todos os campos errados saem juntos.

Fora deste arquivo: os dígitos verificadores (`test_documents.py`) e a ordem dos passos
(`test_service.py`).
"""

from typing import Any

import pytest

from maria_cacau_backend.features.orders.subfeatures.creation.errors import (
    InvalidOrderError,
)
from maria_cacau_backend.features.orders.subfeatures.creation.validator import (
    parse_order,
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
from tests.mocks.order_creation import REMOVE, order_body

ADDRESS_FIELDS = ["zip", "street", "number", "neighborhood", "city", "state"]


def errors_of(body: Any) -> list[tuple[str, str]]:
    with pytest.raises(InvalidOrderError) as raised:
        parse_order(body)
    return [(error.field, error.message) for error in raised.value.fields]


def fields_of(body: Any) -> list[str]:
    return [field for field, _ in errors_of(body)]


class TestParseOrderResult:
    def test_every_field_goes_to_its_place(self) -> None:
        """Cada valor do corpo aparece no atributo certo do pedido."""
        # Given
        body = order_body()

        # When
        order = parse_order(body)

        # Then
        assert order == NewOrder(
            customer=Customer(
                name="Ana Teste",
                relationship="Mãe",
                phone="(11) 90000-0001",
                cpf="529.982.247-25",
                email="ana@exemplo.com",
            ),
            receiver=Receiver(
                name="Bia",
                gender="Feminino",
                event=Event(type="Aniversário", date="2031-03-10"),
            ),
            customization=Customization(
                label_name="Bia etiqueta",
                label_theme="Safari",
                box_name="Bia caixa",
                box_art="Rosa",
            ),
            products=[
                ProductItem("Bombom", 12, 3.5, 42.0),
                ProductItem("Trufa", 10, 125.9, 1259.0),
            ],
            delivery=Delivery(
                date="2031-03-08",
                type="MOTOBOY",
                receiver_name="Carla",
                address=Address(
                    zip="01310-100",
                    street="Avenida Paulista",
                    number="1000",
                    complement="Apto 41",
                    neighborhood="Bela Vista",
                    city="São Paulo",
                    state="SP",
                ),
                factory_notes="Sem nozes",
                motoboy_info="Portaria 24h",
            ),
            payments=[NewPayment("2031-02-21", 600.0, "Pix", True)],
            source="Instagram",
            discount=11.0,
            surcharge=7.0,
            shipping=25.0,
            pay_on_pickup=False,
        )

    @pytest.mark.parametrize("absent", [REMOVE, None])
    def test_optional_fields_may_be_missing_or_null(self, absent: object) -> None:
        """Retirada na fábrica só com o obrigatório; o resto fica vazio ou `None`."""
        # Given
        body = order_body(
            {
                "source": absent,
                "receiver": absent,
                "customization": absent,
                "customer.relationship": absent,
                "customer.phone": absent,
                "customer.cpf": absent,
                "customer.email": absent,
                "financial.discount": absent,
                "financial.surcharge": absent,
                "financial.shipping": absent,
                "financial.pay_on_pickup": absent,
                "financial.payments": absent,
                "financial.total": 1301.0,
                "delivery.type": "FABRICA",
                "delivery.address": absent,
                "delivery.factory_notes": absent,
                "delivery.motoboy_info": absent,
            }
        )

        # When
        order = parse_order(body)

        # Then
        assert order.customer == Customer("Ana Teste", "", "", "", "")
        assert order.receiver == Receiver("", "", None)
        assert order.customization == Customization("", "", "", "")
        assert order.delivery == Delivery(
            "2031-03-08", "FABRICA", "Carla", None, "", ""
        )
        assert (order.source, order.payments, order.pay_on_pickup) == ("", [], None)
        assert (order.discount, order.surcharge, order.shipping) == (None, None, None)

    def test_text_is_trimmed(self) -> None:
        """Espaços nas pontas não vão para o pedido."""
        # Given
        body = order_body({"customer.name": "  Ana Teste  "})

        # When
        order = parse_order(body)

        # Then
        assert order.customer.name == "Ana Teste"

    def test_unknown_field_is_ignored(self) -> None:
        """Campo que o contrato não tem não derruba o pedido."""
        # Given
        body = order_body({"coupon": "X1"})

        # When
        order = parse_order(body)

        # Then
        assert order.source == "Instagram"

    @pytest.mark.parametrize(
        "changes",
        [
            {"receiver.event": {"type": "Batizado"}},
            {"receiver.event": {"date": "2031-04-11"}},
        ],
    )
    def test_event_with_only_one_side_is_kept(self, changes: dict) -> None:
        """Só o tipo ou só a data já formam o evento."""
        # Given
        body = order_body(changes)

        # When
        event = parse_order(body).receiver.event

        # Then
        assert event == Event(**{"type": "", "date": "", **changes["receiver.event"]})


class TestParseOrderRequired:
    @pytest.mark.parametrize("value", [REMOVE, None, "", "   "])
    def test_blank_counts_as_missing(self, value: object) -> None:
        """Ausente, nulo, vazio e só espaços são a mesma falta."""
        # Given
        body = order_body({"customer.name": value})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [("customer.name", "Campo obrigatório")]

    @pytest.mark.parametrize(
        ("path", "field"),
        [
            ("products.0.name", "products[0].name"),
            ("products.1.quantity", "products[1].quantity"),
            ("products.1.price", "products[1].price"),
            ("financial.total", "financial.total"),
            ("delivery.date", "delivery.date"),
            ("delivery.type", "delivery.type"),
            ("delivery.recipient.name", "delivery.recipient.name"),
            ("customer.phone", "customer.phone"),
            *(
                (f"delivery.address.{n}", f"delivery.address.{n}")
                for n in ADDRESS_FIELDS
            ),
            ("financial.payments.0.date", "financial.payments[0].date"),
            ("financial.payments.0.amount", "financial.payments[0].amount"),
            ("financial.payments.0.type", "financial.payments[0].type"),
        ],
    )
    def test_required_field(self, path: str, field: str) -> None:
        """Sem um obrigatório, o erro aponta só para ele."""
        # Given
        body = order_body({path: REMOVE})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [(field, "Campo obrigatório")]

    def test_address_complement_is_optional(self) -> None:
        """O endereço vale sem complemento."""
        # Given
        body = order_body({"delivery.address.complement": REMOVE})

        # When
        order = parse_order(body)

        # Then
        assert order.delivery.address.complement == ""

    @pytest.mark.parametrize("products", [[], REMOVE, None])
    def test_at_least_one_product(self, products: object) -> None:
        """Lista vazia, ausente ou nula é recusada."""
        # Given
        body = order_body({"products": products})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [("products", "Informe ao menos um produto")]

    def test_products_have_no_maximum(self) -> None:
        """Cinquenta itens são aceitos, todos."""
        # Given
        item = {"name": "Bombom", "quantity": 2, "price": 10.0}
        body = order_body({"products": [item] * 50, "financial.total": 1021.0})

        # When
        order = parse_order(body)

        # Then
        assert len(order.products) == 50


class TestParseOrderShippingTypes:
    @pytest.mark.parametrize(
        "kind", ["FABRICA", "ENTREGA", "CASA", "fabrica", "Casa", "Entre ga"]
    )
    def test_no_phone_nor_address_needed(self, kind: str) -> None:
        """Sem envio, telefone e endereço são dispensados."""
        # Given
        body = order_body(
            {
                "delivery.type": kind,
                "customer.phone": REMOVE,
                "delivery.address": REMOVE,
            }
        )

        # When
        order = parse_order(body)

        # Then
        assert (order.delivery.type, order.delivery.address) == (kind, None)

    @pytest.mark.parametrize("kind", ["MOTOBOY", "SEDEX 10", "CASAMENTO"])
    def test_other_types_need_phone_and_address(self, kind: str) -> None:
        """Qualquer outra modalidade exige telefone e os seis campos do endereço."""
        # Given
        body = order_body(
            {
                "delivery.type": kind,
                "customer.phone": REMOVE,
                "delivery.address": REMOVE,
            }
        )

        # When
        fields = fields_of(body)

        # Then
        assert sorted(fields) == sorted(
            ["customer.phone", *(f"delivery.address.{n}" for n in ADDRESS_FIELDS)]
        )

    def test_partial_address_is_kept_without_shipping(self) -> None:
        """Na retirada, o que foi informado do endereço não se perde."""
        # Given
        body = order_body(
            {"delivery.type": "CASA", "delivery.address": {"complement": "Bloco 12"}}
        )

        # When
        address = parse_order(body).delivery.address

        # Then
        assert address == Address("", "", "", "Bloco 12", "", "", "")


class TestParseOrderNumbers:
    @pytest.mark.parametrize("quantity", [0, -12, 1.5, 12.0, "12", True, 10**9 + 1])
    def test_invalid_quantity(self, quantity: object) -> None:
        """Quantidade é inteiro maior que zero."""
        # Given
        body = order_body({"products.0.quantity": quantity})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [
            ("products[0].quantity", "Use um número inteiro maior que zero")
        ]

    @pytest.mark.parametrize("quantity", [1, 10**9])
    def test_quantity_limits_are_accepted(self, quantity: int) -> None:
        """Um e o teto passam."""
        # Given
        body = order_body(
            {
                "products": [{"name": "Brinde", "quantity": quantity, "price": 0}],
                "financial.total": 21.0,
            }
        )

        # When
        order = parse_order(body)

        # Then
        assert order.products[0].quantity == quantity

    @pytest.mark.parametrize(
        ("path", "field"),
        [
            ("products.0.price", "products[0].price"),
            ("financial.discount", "financial.discount"),
            ("financial.surcharge", "financial.surcharge"),
            ("financial.shipping", "financial.shipping"),
            ("financial.total", "financial.total"),
            ("financial.payments.0.amount", "financial.payments[0].amount"),
        ],
    )
    def test_negative_value(self, path: str, field: str) -> None:
        """Nenhum valor pode ser negativo."""
        # Given
        body = order_body({path: -0.01})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [(field, "Número inválido")]

    @pytest.mark.parametrize(
        "value", ["25,00", True, float("nan"), float("inf"), 10**9 + 1, [25]]
    )
    def test_not_a_number(self, value: object) -> None:
        """Texto, booleano, NaN, infinito e acima do teto são recusados."""
        # Given
        body = order_body({"financial.shipping": value})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [("financial.shipping", "Número inválido")]

    def test_zero_values_are_accepted(self) -> None:
        """Preço, desconto, acréscimo, frete, total e parcela podem ser zero."""
        # Given
        body = order_body(
            {
                "products": [{"name": "Brinde", "quantity": 15, "price": 0}],
                "financial.discount": 0,
                "financial.surcharge": 0,
                "financial.shipping": 0,
                "financial.total": 0,
                "financial.payments.0.amount": 0,
            }
        )

        # When
        order = parse_order(body)

        # Then
        assert (order.shipping, order.payments[0].amount) == (0.0, 0.0)

    def test_value_at_the_ceiling_is_accepted(self) -> None:
        """Um bilhão ainda é um número válido."""
        # Given
        body = order_body({"financial.payments.0.amount": 10**9})

        # When
        order = parse_order(body)

        # Then
        assert order.payments[0].amount == 1_000_000_000.0


class TestParseOrderTotal:
    @pytest.mark.parametrize("total", [1321.99, 1322.01, 1301.0])
    def test_total_different_from_the_sum(self, total: float) -> None:
        """Um centavo a mais ou a menos, ou só os produtos, é recusado."""
        # Given
        body = order_body({"financial.total": total})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [("financial.total", "Total diferente da soma")]

    @pytest.mark.parametrize(
        ("price", "quantity", "total"),
        [(0.1, 3, 0.3), (0.125, 1, 0.13), (1234.56, 12, 14814.72), (10.0, 1, 10.004)],
    )
    def test_compared_in_cents(self, price: float, quantity: int, total: float) -> None:
        """A soma e o total são arredondados ao centavo, com meio para cima."""
        # Given
        body = order_body(
            {
                "products": [{"name": "Item", "quantity": quantity, "price": price}],
                "financial": {"total": total},
            }
        )

        # When
        order = parse_order(body)

        # Then
        assert order.products[0].price == price

    def test_not_checked_when_a_part_is_invalid(self) -> None:
        """Com uma parcela da soma inválida, o total não é acusado junto."""
        # Given
        body = order_body({"financial.discount": "11"})

        # When
        fields = fields_of(body)

        # Then
        assert fields == ["financial.discount"]

    def test_checked_when_only_a_product_name_is_missing(self) -> None:
        """O nome não entra na soma: nome faltando e total errado saem juntos."""
        # Given
        body = order_body({"products.0.name": REMOVE, "financial.total": 999.0})

        # When
        fields = fields_of(body)

        # Then
        assert fields == ["products[0].name", "financial.total"]


class TestParseOrderPayments:
    @pytest.mark.parametrize("amount", [1.0, 5000.0])
    def test_sum_may_differ_from_total(self, amount: float) -> None:
        """Parcelas abaixo ou acima do total são aceitas."""
        # Given
        body = order_body({"financial.payments.0.amount": amount})

        # When
        order = parse_order(body)

        # Then
        assert order.payments[0].amount == amount

    def test_no_maximum(self) -> None:
        """Doze parcelas passam na validação; o limite é da fonte de dados."""
        # Given
        payment = {"date": "2031-02-21", "amount": 10.0, "type": "Pix"}
        body = order_body({"financial.payments": [payment] * 12})

        # When
        order = parse_order(body)

        # Then
        assert len(order.payments) == 12


class TestParseOrderFormats:
    @pytest.mark.parametrize(
        ("path", "value", "message"),
        [
            ("customer.cpf", "529.982.247-26", "CPF/CNPJ inválido"),
            ("customer.email", "ana.exemplo.com", "E-mail inválido"),
            ("customer.email", "ana@exemplo", "E-mail inválido"),
            ("customer.email", "@exemplo.com", "E-mail inválido"),
            ("customer.email", "ana@@exemplo.com", "E-mail inválido"),
            ("customer.email", "ana maria@exemplo.com", "E-mail inválido"),
            ("customer.email", "ana@exemplo.com x", "E-mail inválido"),
        ],
    )
    def test_invalid_document_or_email(
        self, path: str, value: str, message: str
    ) -> None:
        """CPF e e-mail presentes precisam ser válidos."""
        # Given
        body = order_body({path: value})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [(path, message)]

    @pytest.mark.parametrize(
        "value", ["08/03/2031", "20310308", "2031-02-29", "2031-13-01", "2031-W10-1"]
    )
    @pytest.mark.parametrize(
        ("path", "field"),
        [
            ("delivery.date", "delivery.date"),
            ("receiver.event.date", "receiver.event.date"),
            ("financial.payments.0.date", "financial.payments[0].date"),
        ],
    )
    def test_date_must_be_iso(self, path: str, field: str, value: str) -> None:
        """Só `aaaa-mm-dd` de um dia que existe."""
        # Given
        body = order_body({path: value})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [(field, "Data inválida")]

    @pytest.mark.parametrize(
        ("path", "value", "field", "message"),
        [
            ("receiver", "Bia", "receiver", "Objeto inválido"),
            ("customization", [1], "customization", "Objeto inválido"),
            ("receiver.event", "Natal", "receiver.event", "Objeto inválido"),
            ("financial.payments", {}, "financial.payments", "Lista inválida"),
            ("financial.payments", ["Pix"], "financial.payments[0]", "Objeto inválido"),
            ("source", 12, "source", "Texto inválido"),
            (
                "financial.pay_on_pickup",
                "false",
                "financial.pay_on_pickup",
                "Use verdadeiro ou falso",
            ),
            (
                "financial.payments.0.confirmed",
                1,
                "financial.payments[0].confirmed",
                "Use verdadeiro ou falso",
            ),
        ],
    )
    def test_wrong_type(
        self, path: str, value: object, field: str, message: str
    ) -> None:
        """Tipo errado é recusado mesmo em campo opcional."""
        # Given
        body = order_body({path: value})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [(field, message)]

    def test_product_that_is_not_an_object(self) -> None:
        """O item errado é apontado pela posição."""
        # Given
        body = order_body({"products.1": "Trufa"})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [("products[1]", "Objeto inválido")]

    def test_product_after_a_bad_item_keeps_its_position(self) -> None:
        """Um item que não é objeto não desloca o caminho do seguinte."""
        # Given
        body = order_body({"products.0": "x", "products.1.price": REMOVE})

        # When
        errors = errors_of(body)

        # Then
        assert errors == [
            ("products[0]", "Objeto inválido"),
            ("products[1].price", "Campo obrigatório"),
        ]

    @pytest.mark.parametrize("body", [None, [], "pedido", 12])
    def test_body_that_is_not_an_object(self, body: object) -> None:
        """Sem objeto no corpo, há um único erro."""
        # Given / When
        errors = errors_of(body)

        # Then
        assert errors == [("body", "Corpo inválido")]


class TestParseOrderAllErrors:
    def test_all_bad_fields_come_together(self) -> None:
        """Erros de blocos diferentes saem numa resposta só."""
        # Given
        body = order_body(
            {
                "customer.name": REMOVE,
                "customer.email": "x",
                "products.0.quantity": 0,
                "products.1.price": -1,
                "financial.payments.0.date": "ontem",
                "delivery.date": REMOVE,
                "delivery.address.city": REMOVE,
            }
        )

        # When
        fields = fields_of(body)

        # Then
        assert sorted(fields) == [
            "customer.email",
            "customer.name",
            "delivery.address.city",
            "delivery.date",
            "financial.payments[0].date",
            "products[0].quantity",
            "products[1].price",
        ]
