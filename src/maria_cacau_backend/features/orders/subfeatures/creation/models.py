from dataclasses import dataclass


@dataclass(frozen=True)
class FieldError:
    field: str  # caminho no corpo, ex.: `products[0].quantity`
    message: str
