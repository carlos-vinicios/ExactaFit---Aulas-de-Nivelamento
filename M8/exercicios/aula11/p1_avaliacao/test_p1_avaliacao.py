"""Aula 11, Prática 1: testes do manager de avaliação (secretaria/managers/avaliacao.py).

Rode:  python -m pytest exercicios/aula11/p1_avaliacao
Cada teste começa com pytest.fail: troque essa linha pelo teste pedido na docstring.
"""

import pytest

from secretaria.dominio import Situacao  # noqa: F401 (para os seus testes)
from secretaria.erros import RegraDeNegocioError  # noqa: F401 (para os seus testes)
from secretaria.managers import avaliacao  # noqa: F401 (para os seus testes)
from testes import fabricas  # noqa: F401 (para os seus testes)


def test_media_de_tres_notas() -> None:
    """A média de 8.0, 5.0 e 7.0 é 6.67 (duas casas)."""
    pytest.fail("TODO Aula 11, Prática 1")


def test_media_ignora_nota_nao_lancada() -> None:
    """None é nota ainda não lançada: a média de 9.0 e None é 9.0."""
    pytest.fail("TODO Aula 11, Prática 1")


def test_media_sem_nenhuma_nota() -> None:
    """Sem nenhuma nota lançada, a média é None, e não 0. Confira com [None, None] e com []."""
    pytest.fail("TODO Aula 11, Prática 1")


@pytest.mark.parametrize(
    ("nota", "esperada"),
    [
        # TODO Aula 11, Prática 1: preencha esta lista
    ],
)
def test_preparar_nota_arredonda(nota: float, esperada: float) -> None:
    """Uma casa decimal. Preencha a lista acima com pelo menos 4 casos, um deles 8.45."""
    pytest.fail("TODO Aula 11, Prática 1")


def test_preparar_nota_em_semestre_encerrado() -> None:
    """Numa turma de 2026.1, RegraDeNegocioError com "o semestre 2026.1 está encerrado"."""
    pytest.fail("TODO Aula 11, Prática 1")


def test_classificar() -> None:
    """Três matrículas (5.9, 6.0 e sem nota) viram três Linhas: reprovado, aprovado, cursando."""
    pytest.fail("TODO Aula 11, Prática 1")
