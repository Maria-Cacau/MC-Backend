"""Construtor do `NewOrder` do domínio: o mínimo que o cadastro aceita, e o teste troca só o que importa."""

from maria_cacau_backend.shared.models import (
    Customer,
    Customization,
    Delivery,
    NewOrder,
    NewPayment,
    ProductItem,
    Receiver,
)


def new_order(**changes: object) -> NewOrder:
    """Comprador "Ana Souza", um produto, entrega em 23/12/2026 e nenhuma parcela."""
    fields: dict = {
        "customer": Customer(name="Ana Souza"),
        "receiver": Receiver(name="Bia"),
        "customization": Customization(),
        "products": [ProductItem("Bombom", 12, 10.5, 126.0)],
        "delivery": Delivery(date="2026-12-23", type="Retira", receiver_name="Ana"),
        "payments": [],
    }
    return NewOrder(**{**fields, **changes})


def products(count: int) -> list[ProductItem]:
    """Produtos "Produto 1" a "Produto N", com quantidade, preço e total diferentes entre si."""
    return [
        ProductItem(f"Produto {n}", n + 10, n + 0.5, (n + 10) * (n + 0.5))
        for n in range(1, count + 1)
    ]


def payments(count: int) -> list[NewPayment]:
    return [NewPayment("2026-01-01", 100.0 * n, "Pix") for n in range(1, count + 1)]
