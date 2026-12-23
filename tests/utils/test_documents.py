"""`is_valid_cpf_cnpj`: os dois dígitos verificadores.

Cenários:
- CPF e CNPJ (numérico e alfanumérico) válidos, com ou sem pontuação, maiúsculas ou minúsculas;
- cada dígito verificador errado sozinho;
- dígitos todos iguais, tamanho errado, caracteres fora do formato e letra no dígito verificador.

Fora deste arquivo: o campo no cadastro (`test_validator.py`).
"""

import pytest

from maria_cacau_backend.utils import is_valid_cpf_cnpj


class TestIsValidCpfCnpj:
    @pytest.mark.parametrize(
        "raw",
        [
            "529.982.247-25",
            "52998224725",
            "111.444.777-35",
            " 529 982 247 25 ",
            "123.456.783-05",
            "123.456.788-10",
            "123.456.701-69",
            "11.222.333/0001-81",
            "11444777000161",
            "12.ABC.345/01DE-35",
            "12abc34501de35",
        ],
    )
    def test_valid(self, raw: str) -> None:
        """Documentos com os dois dígitos corretos, inclusive verificador zero."""
        # Given / When
        valid = is_valid_cpf_cnpj(raw)

        # Then
        assert valid is True

    @pytest.mark.parametrize(
        "raw",
        [
            "529.982.247-26",
            "529.982.247-33",
            "11.222.333/0001-82",
            "11.222.333/0001-90",
            "12.ABC.345/01DE-36",
        ],
    )
    def test_wrong_check_digit(self, raw: str) -> None:
        """Errar só o primeiro (com o segundo coerente) ou só o segundo já invalida."""
        # Given / When
        valid = is_valid_cpf_cnpj(raw)

        # Then
        assert valid is False

    @pytest.mark.parametrize(
        "raw",
        [
            "111.111.111-11",
            "00000000000",
            "00.000.000/0000-00",
            "",
            "5299822472",
            "529982247250",
            "1122233300018",
            "112223330001810",
            "529a982b247-25",
            "529,982,247-25",
            "12ABC34501DE3X",
            "ABC98224725",
            "112223330000099",
        ],
    )
    def test_invalid_format(self, raw: str) -> None:
        """Repetidos passam na conta mas não existem; o resto está fora do formato."""
        # Given / When
        valid = is_valid_cpf_cnpj(raw)

        # Then
        assert valid is False
