"""Valida o corpo do cadastro e monta o pedido. Junta todos os campos inválidos antes de recusar."""

import math
import re
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from typing import Any

from .....shared.models import (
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
from .....utils import is_valid_cpf_cnpj
from .errors import InvalidOrderError
from .models import FieldError

_NO_SHIPPING_TYPES = frozenset({"FABRICA", "ENTREGA", "CASA"})
_ADDRESS_FIELDS = ("zip", "street", "number", "neighborhood", "city", "state")
_EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
_ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_CENT = Decimal("0.01")
# Teto de sanidade: acima disso as contas estouram a precisão, e nenhum pedido chega perto.
_MAX_NUMBER = 10**9


class _Fields:
    """Lê campos do corpo pelo caminho (`customer.name`), anotando o que estiver errado. A chave
    lida é o último trecho do caminho."""

    def __init__(self) -> None:
        self.errors: list[FieldError] = []

    def fail(self, path: str, message: str) -> None:
        self.errors.append(FieldError(path, message))

    def _value(self, data: dict, path: str, required: bool) -> Any:
        value = data.get(path.rpartition(".")[2])
        if isinstance(value, str):
            value = value.strip() or None
        if value is None and required:
            self.fail(path, "Campo obrigatório")
        return value

    def _typed(
        self, data: dict, path: str, kind: type, message: str, required: bool = False
    ) -> Any:
        value = self._value(data, path, required)
        if value is None or isinstance(value, kind):
            return value
        self.fail(path, message)
        return None

    def object(self, data: dict, path: str) -> dict:
        return self._typed(data, path, dict, "Objeto inválido") or {}

    def array(self, data: dict, path: str) -> list:
        return self._typed(data, path, list, "Lista inválida") or []

    def objects(self, items: list, path: str) -> list[tuple[str, dict]]:
        """(caminho, objeto) de cada item da lista que é um objeto."""
        found = []
        for index, item in enumerate(items):
            if isinstance(item, dict):
                found.append((f"{path}[{index}]", item))
            else:
                self.fail(f"{path}[{index}]", "Objeto inválido")
        return found

    def text(self, data: dict, path: str, required: bool = False) -> str:
        return self._typed(data, path, str, "Texto inválido", required) or ""

    def boolean(self, data: dict, path: str) -> bool | None:
        return self._typed(data, path, bool, "Use verdadeiro ou falso")

    def number(self, data: dict, path: str, required: bool = False) -> Decimal | None:
        value = self._value(data, path, required)
        if value is None:
            return None
        # `bool` é subclasse de `int`, e o JSON do Python aceita NaN e infinito.
        valid = (
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and 0 <= value <= _MAX_NUMBER
            and math.isfinite(value)
        )
        if not valid:
            self.fail(path, "Número inválido")
            return None
        return Decimal(str(value))

    def quantity(self, data: dict, path: str) -> int | None:
        value = self._value(data, path, required=True)
        if value is None:
            return None
        if type(value) is not int or not 0 < value <= _MAX_NUMBER:
            self.fail(path, "Use um número inteiro maior que zero")
            return None
        return value

    def day(self, data: dict, path: str, required: bool = False) -> str:
        value = self.text(data, path, required)
        if not value:
            return ""
        try:
            if _ISO_DATE.fullmatch(value):
                return date.fromisoformat(value).isoformat()
        except ValueError:
            pass
        self.fail(path, "Data inválida")
        return ""


def _money(value: Decimal | None) -> float | None:
    return None if value is None else float(value)


def _cents(value: Decimal) -> Decimal:
    return value.quantize(_CENT, rounding=ROUND_HALF_UP)


def _ships(delivery_type: str) -> bool:
    return "".join(delivery_type.split()).upper() not in _NO_SHIPPING_TYPES


def parse_order(body: Any) -> NewOrder:
    """Devolve o pedido do corpo, ou levanta `InvalidOrderError` com todos os campos errados. Campo
    desconhecido é ignorado."""
    if not isinstance(body, dict):
        raise InvalidOrderError([FieldError("body", "Corpo inválido")])

    fields = _Fields()
    delivery = _delivery(fields, fields.object(body, "delivery"))
    financial = fields.object(body, "financial")

    before_sum = len(fields.errors)
    products = _products(fields, body)
    discount = fields.number(financial, "financial.discount")
    surcharge = fields.number(financial, "financial.surcharge")
    shipping = fields.number(financial, "financial.shipping")
    total = fields.number(financial, "financial.total", required=True)
    # Só confere a soma quando todas as parcelas dela são válidas; o nome do produto não é uma.
    if all(error.field.endswith(".name") for error in fields.errors[before_sum:]):
        expected = sum((Decimal(str(p.total)) for p in products), Decimal())
        expected += (surcharge or 0) - (discount or 0) + (shipping or 0)
        if _cents(expected) != _cents(total):
            fields.fail("financial.total", "Total diferente da soma")

    order = NewOrder(
        customer=_customer(
            fields, fields.object(body, "customer"), _ships(delivery.type)
        ),
        receiver=_receiver(fields, fields.object(body, "receiver")),
        customization=_customization(fields, fields.object(body, "customization")),
        products=products,
        delivery=delivery,
        payments=_payments(fields, financial),
        source=fields.text(body, "source"),
        discount=_money(discount),
        surcharge=_money(surcharge),
        shipping=_money(shipping),
        pay_on_pickup=fields.boolean(financial, "financial.pay_on_pickup"),
    )
    if fields.errors:
        raise InvalidOrderError(fields.errors)
    return order


def _customer(fields: _Fields, data: dict, ships: bool) -> Customer:
    customer = Customer(
        name=fields.text(data, "customer.name", required=True),
        relationship=fields.text(data, "customer.relationship"),
        phone=fields.text(data, "customer.phone", required=ships),
        cpf=fields.text(data, "customer.cpf"),
        email=fields.text(data, "customer.email"),
    )
    if customer.cpf and not is_valid_cpf_cnpj(customer.cpf):
        fields.fail("customer.cpf", "CPF/CNPJ inválido")
    if customer.email and not _EMAIL.fullmatch(customer.email):
        fields.fail("customer.email", "E-mail inválido")
    return customer


def _receiver(fields: _Fields, data: dict) -> Receiver:
    event = fields.object(data, "receiver.event")
    kind = fields.text(event, "receiver.event.type")
    day = fields.day(event, "receiver.event.date")
    return Receiver(
        name=fields.text(data, "receiver.name"),
        gender=fields.text(data, "receiver.gender"),
        event=Event(type=kind, date=day) if kind or day else None,
    )


def _customization(fields: _Fields, data: dict) -> Customization:
    return Customization(
        label_name=fields.text(data, "customization.label_name"),
        label_theme=fields.text(data, "customization.label_theme"),
        box_name=fields.text(data, "customization.box_name"),
        box_art=fields.text(data, "customization.box_art"),
    )


def _products(fields: _Fields, body: dict) -> list[ProductItem]:
    items = fields.array(body, "products")
    if not items:
        fields.fail("products", "Informe ao menos um produto")

    products = []
    for path, item in fields.objects(items, "products"):
        name = fields.text(item, f"{path}.name", required=True)
        quantity = fields.quantity(item, f"{path}.quantity")
        price = fields.number(item, f"{path}.price", required=True)
        if quantity is not None and price is not None:
            total = float(quantity * price)
            products.append(ProductItem(name, quantity, float(price), total))
    return products


def _payments(fields: _Fields, financial: dict) -> list[NewPayment]:
    items = fields.array(financial, "financial.payments")
    return [
        NewPayment(
            date=fields.day(item, f"{path}.date", required=True),
            amount=_money(fields.number(item, f"{path}.amount", required=True)),
            type=fields.text(item, f"{path}.type", required=True),
            confirmed=fields.boolean(item, f"{path}.confirmed"),
        )
        for path, item in fields.objects(items, "financial.payments")
    ]


def _delivery(fields: _Fields, data: dict) -> Delivery:
    recipient = fields.object(data, "delivery.recipient")
    kind = fields.text(data, "delivery.type", required=True)
    return Delivery(
        date=fields.day(data, "delivery.date", required=True),
        type=kind,
        receiver_name=fields.text(recipient, "delivery.recipient.name", required=True),
        address=_address(fields, fields.object(data, "delivery.address"), _ships(kind)),
        factory_notes=fields.text(data, "delivery.factory_notes"),
        motoboy_info=fields.text(data, "delivery.motoboy_info"),
    )


def _address(fields: _Fields, data: dict, required: bool) -> Address | None:
    values = {
        name: fields.text(data, f"delivery.address.{name}", required=required)
        for name in _ADDRESS_FIELDS
    }
    complement = fields.text(data, "delivery.address.complement")
    if not complement and not any(values.values()):
        return None
    return Address(**values, complement=complement)
