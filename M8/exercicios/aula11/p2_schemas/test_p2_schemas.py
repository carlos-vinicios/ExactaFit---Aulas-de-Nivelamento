"""Aula 11, Prática 2: testes do formato da entrada (secretaria/api/schemas.py).

Rode:  python -m pytest exercicios/aula11/p2_schemas
"""

import pytest
from pydantic import ValidationError  # noqa: F401 (para os seus testes)

from secretaria.api.schemas import (
    MatriculaEntrada,  # noqa: F401 (para os seus testes)
    NotaEntrada,  # noqa: F401 (para os seus testes)
    codigo_valido,  # noqa: F401 (para os seus testes)
    matricula_valida,  # noqa: F401 (para os seus testes)
)


@pytest.mark.parametrize("valor", ["2025001", "2026005", "0000000"])
def test_matricula_valida_aceita(valor: str) -> None:
    """Sete dígitos: a função devolve o próprio valor."""
    pytest.fail("TODO Aula 11, Prática 2")


@pytest.mark.parametrize(
    "valor",
    [
        # TODO Aula 11, Prática 2: preencha esta lista
    ],
)
def test_matricula_valida_recusa(valor: str) -> None:
    """ValueError com "7 dígitos". Preencha a lista acima com pelo menos 4 valores recusados."""
    pytest.fail("TODO Aula 11, Prática 2")


def test_codigo_em_minusculas_e_recusado() -> None:
    """cc201 não é aceito: o código vai em maiúsculas, como CC201."""
    pytest.fail("TODO Aula 11, Prática 2")


@pytest.mark.parametrize("nota", [0, 6.0, 10])
def test_nota_nos_limites_e_aceita(nota: float) -> None:
    """0 e 10 fazem parte do intervalo."""
    pytest.fail("TODO Aula 11, Prática 2")


@pytest.mark.parametrize(
    ("nota", "tipo"),
    [
        (-0.1, "greater_than_equal"),
        (10.5, "less_than_equal"),
        ("dez", "float_parsing"),
    ],
)
def test_nota_fora_do_formato(nota: object, tipo: str) -> None:
    """ValidationError, com o tipo de erro esperado em erro.value.errors()[0]["type"]."""
    pytest.fail("TODO Aula 11, Prática 2")


def test_nota_como_texto_numerico() -> None:
    """O texto "8.5" vira o número 8.5. Escreva o teste e responda no enunciado: isso é bom?"""
    pytest.fail("TODO Aula 11, Prática 2")


def test_campo_fora_do_contrato() -> None:
    """MatriculaEntrada com um campo a mais (observacao) é recusada: extra_forbidden."""
    pytest.fail("TODO Aula 11, Prática 2")
