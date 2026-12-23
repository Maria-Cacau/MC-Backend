"""Utilitários de formatação numérica."""

import re

_CURRENCY = re.compile(r"R\$|\s")


def normalize_decimal(value: str) -> str:
    """Converte número no formato brasileiro para o formato inglês.

    Remove o "R$", os espaços e o separador de milhar (.), e troca a vírgula decimal por ponto.
    Exemplos: "1.234,56" → "1234.56" | "R$ 99,90" → "99.90"
    """
    return _CURRENCY.sub("", value).replace(".", "").replace(",", ".")
