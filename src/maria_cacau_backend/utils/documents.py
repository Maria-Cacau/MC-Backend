"""Utilitários de CPF e CNPJ."""

import re

_PUNCTUATION = re.compile(r"[.\-/\s]")
_CPF = re.compile(r"[0-9]{11}")
# O CNPJ aceita letras nas 12 primeiras posições; os dígitos verificadores são sempre números.
_CNPJ = re.compile(r"[0-9A-Z]{12}[0-9]{2}")


def is_valid_cpf_cnpj(raw: str) -> bool:
    """Confere os dois dígitos verificadores, com ou sem pontuação."""
    document = _PUNCTUATION.sub("", raw).upper()
    if _CPF.fullmatch(document):
        max_weight = 11
    elif _CNPJ.fullmatch(document):
        max_weight = 9
    else:
        return False
    if len(set(document)) == 1:
        return False
    return all(
        _check_digit(document[:size], max_weight) == int(document[size])
        for size in (len(document) - 2, len(document) - 1)
    )


def _check_digit(base: str, max_weight: int) -> int:
    # Pesos de 2 em diante, da direita para a esquerda; no CNPJ voltam a 2 depois do 9.
    total = sum(
        (ord(char) - ord("0")) * (index % (max_weight - 1) + 2)
        for index, char in enumerate(reversed(base))
    )
    remainder = total % 11
    return 0 if remainder < 2 else 11 - remainder
