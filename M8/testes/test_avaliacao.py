"""Aula 11: os primeiros testes. Regras de situação do manager de avaliação."""

import pytest

from secretaria.dominio import Situacao
from secretaria.managers import avaliacao


def test_nota_seis_aprova() -> None:
    # preparar
    nota = 6.0
    # agir
    resultado = avaliacao.situacao(nota)
    # conferir
    assert resultado == Situacao.APROVADO


def test_sem_nota_esta_cursando() -> None:
    assert avaliacao.situacao(None) == Situacao.CURSANDO


@pytest.mark.parametrize(
    ("nota", "esperada"),
    [
        (0.0, Situacao.REPROVADO),
        (5.9, Situacao.REPROVADO),
        (6.0, Situacao.APROVADO),
        (10.0, Situacao.APROVADO),
    ],
)
def test_situacao_nas_fronteiras(nota: float, esperada: Situacao) -> None:
    assert avaliacao.situacao(nota) == esperada
