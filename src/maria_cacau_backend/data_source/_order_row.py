"""Encaixe de um pedido nas colunas da aba Cadastro: valores, fórmulas e o tipo de cada célula."""

from datetime import date
from decimal import Decimal

from gspread.utils import rowcol_to_a1

from ..shared.models import NewOrder
from . import _utils as utils
from ._normalizer import SheetNormalizer
from .errors._errors import SheetColumnNotFoundError, TooManyPaymentsError
from .sheet_mapper import (
    PAYMENT_SLOTS,
    PRODUCT_SLOTS,
    PaymentCols,
    ProductCols,
    SheetCols,
)

# Dia zero das datas guardadas como número de série.
_SERIAL_EPOCH = date(1899, 12, 30)


class _Formula(str):
    """Texto que a planilha deve calcular em vez de guardar."""


class _Columns:
    """Coluna (1-based) de cada nome, resolvida pelas mesmas regras da leitura."""

    def __init__(self, header: list[str]) -> None:
        positions = list(range(1, len(header) + 1))
        self._cols = SheetNormalizer.normalize(utils.to_dicts(header, [positions]))[0]

    def __getitem__(self, name: str) -> int:
        if name not in self._cols:
            raise SheetColumnNotFoundError(column=name)
        return self._cols[name]


def order_cells(header: list[str], order: NewOrder, row: int) -> dict[int, object]:
    """Coluna → valor de cada célula que o pedido grava na linha `row`, sem a do número.

    Campo não informado não entra. Levanta erro se o pedido não couber ou faltar uma coluna.
    """
    if len(order.payments) > PAYMENT_SLOTS:
        raise TooManyPaymentsError(count=len(order.payments))

    columns = _Columns(header)
    values = {
        **_buyer_values(order),
        **_product_values(order),
        **_financial_values(order),
        **_delivery_values(order),
    }
    cells = {
        columns[name]: value
        for name, value in values.items()
        if value is not None and value != ""
    }
    for name, formula in _formulas(columns, row).items():
        cells[columns[name]] = _Formula(formula)
    return cells


def update_cell(sheet_id: int, row: int, col: int, value: object) -> dict:
    """Request que grava uma célula com o tipo do valor: texto nunca vira número ou data."""
    if isinstance(value, bool):
        kind = "boolValue"
    elif isinstance(value, _Formula):
        kind = "formulaValue"
    elif isinstance(value, str):
        kind = "stringValue"
    else:
        kind = "numberValue"
    return {
        "updateCells": {
            "start": {
                "sheetId": sheet_id,
                "rowIndex": row - 1,
                "columnIndex": col - 1,
            },
            "rows": [{"values": [{"userEnteredValue": {kind: value}}]}],
            "fields": "userEnteredValue",
        }
    }


def _serial(day: str) -> int | None:
    return (date.fromisoformat(day) - _SERIAL_EPOCH).days if day else None


def _flag(value: bool | None) -> int | None:
    return None if value is None else int(value)


def _buyer_values(order: NewOrder) -> dict[str, object]:
    customer, receiver = order.customer, order.receiver
    event, art = receiver.event, order.customization
    return {
        SheetCols.SOURCE: order.source,
        SheetCols.CUSTOMER_NAME: customer.name,
        SheetCols.CUSTOMER_RELATIONSHIP: customer.relationship,
        SheetCols.CUSTOMER_PHONE: customer.phone,
        SheetCols.CUSTOMER_CPF: customer.cpf,
        SheetCols.CUSTOMER_EMAIL: customer.email,
        SheetCols.RECEIVER_NAME: receiver.name,
        SheetCols.RECEIVER_GENDER: receiver.gender,
        SheetCols.EVENT_TYPE: event.type if event else None,
        SheetCols.EVENT_DATE: _serial(event.date) if event else None,
        SheetCols.LABEL_NAME: art.label_name,
        SheetCols.LABEL_THEME: art.label_theme,
        SheetCols.BOX_NAME: art.box_name,
        SheetCols.BOX_ART: art.box_art,
    }


def _product_values(order: NewOrder) -> dict[str, object]:
    values: dict[str, object] = {}
    for slot, item in enumerate(order.products[:PRODUCT_SLOTS], start=1):
        values[ProductCols.NAME.slot(slot)] = item.name
        values[ProductCols.QTY.slot(slot)] = item.quantity
        values[ProductCols.PRICE.slot(slot)] = item.price

    # O que passa dos slots vai num texto só, no formato que a leitura sabe separar.
    extra = order.products[PRODUCT_SLOTS:]
    if extra:
        values[SheetCols.PRODUCTS_NOTE] = " // ".join(
            f"{item.quantity} {item.name}" for item in extra
        )
        values[SheetCols.PRODUCTS_NOTE_TOTAL] = float(
            sum(Decimal(str(item.total)) for item in extra)
        )
    return values


def _financial_values(order: NewOrder) -> dict[str, object]:
    # A planilha tem uma coluna só, somada no total: acréscimo positivo, desconto negativo.
    adjustment = None
    if order.discount is not None or order.surcharge is not None:
        adjustment = float(
            Decimal(str(order.surcharge or 0)) - Decimal(str(order.discount or 0))
        )
    values: dict[str, object] = {
        SheetCols.DISCOUNT: adjustment,
        SheetCols.SHIPPING: order.shipping,
        SheetCols.PAY_ON_PICKUP: _flag(order.pay_on_pickup),
        SheetCols.TINY: 0,
        SheetCols.CLASSIC_LABEL_PRICE: 0,
        SheetCols.PLP_PRINTED: False,
        SheetCols.DISPATCHED: False,
        SheetCols.NEXT_DAY: False,
    }
    for slot, payment in enumerate(order.payments, start=1):
        values[PaymentCols.DATE.slot(slot)] = _serial(payment.date)
        values[PaymentCols.AMOUNT.slot(slot)] = payment.amount
        values[PaymentCols.TYPE.slot(slot)] = payment.type
        values[PaymentCols.CONFIRMED.slot(slot)] = _flag(payment.confirmed)
    return values


def _delivery_values(order: NewOrder) -> dict[str, object]:
    delivery = order.delivery
    values: dict[str, object] = {
        SheetCols.DELIVERY_DATE: _serial(delivery.date),
        SheetCols.DELIVERY_TYPE: delivery.type,
        SheetCols.DELIVERY_RECEIVER_NAME: delivery.receiver_name,
        SheetCols.FACTORY_NOTES: delivery.factory_notes,
        SheetCols.MOTOBOY_INFO: delivery.motoboy_info,
    }
    address = delivery.address
    if address:
        values |= {
            SheetCols.ADDRESS_ZIP: address.zip,
            SheetCols.ADDRESS_STREET: ", ".join(
                filter(None, (address.street, address.number))
            ),
            SheetCols.ADDRESS_COMPLEMENT: address.complement,
            SheetCols.ADDRESS_NEIGHBORHOOD: address.neighborhood,
            SheetCols.ADDRESS_CITY: " - ".join(
                filter(None, (address.city, address.state))
            ),
        }
    return values


def _formulas(columns: _Columns, row: int) -> dict[str, str]:
    def ref(name: str) -> str:
        return rowcol_to_a1(row, columns[name])

    products = range(1, PRODUCT_SLOTS + 1)
    payments = range(PAYMENT_SLOTS, 0, -1)
    total_parts = [
        SheetCols.SHIPPING,
        SheetCols.DISCOUNT,
        SheetCols.PRODUCTS_NOTE_TOTAL,
        *(ProductCols.TOTAL.slot(n) for n in reversed(products)),
        SheetCols.CLASSIC_LABEL_PRICE,
    ]
    amounts = "+".join(ref(PaymentCols.AMOUNT.slot(n)) for n in payments)
    paid = "+".join(
        f"{ref(PaymentCols.CONFIRMED.slot(n))}*{ref(PaymentCols.AMOUNT.slot(n))}"
        for n in payments
    )
    total = ref(SheetCols.TOTAL)
    formulas = {
        ProductCols.TOTAL.slot(
            n
        ): f"={ref(ProductCols.QTY.slot(n))}*{ref(ProductCols.PRICE.slot(n))}"
        for n in products
    }
    formulas[SheetCols.TOTAL] = "=" + "+".join(map(ref, total_parts))
    formulas[SheetCols.TOTAL_CHECK] = f"={amounts}-{total}"
    formulas[SheetCols.AMOUNT_PENDENT] = f"=({total}-({paid}))*-1+1E-13"
    return formulas
