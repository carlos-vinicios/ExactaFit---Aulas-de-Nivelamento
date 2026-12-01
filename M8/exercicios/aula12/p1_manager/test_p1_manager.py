"""Aula 12, Prática 1: testes do manager de matrículas (secretaria/managers/matriculas.py).

Rode:  python -m pytest exercicios/aula12/p1_manager
Sem banco e sem dublê: o manager recebe objetos do domínio, feitos com testes/fabricas.py.
"""

import pytest

from secretaria.erros import RegraDeNegocioError  # noqa: F401 (para os seus testes)
from secretaria.managers import matriculas as regras  # noqa: F401 (para os seus testes)
from testes import fabricas  # noqa: F401 (para os seus testes)


def test_matricula_permitida() -> None:
    """Semestre atual, mesmo curso, sem matrícula anterior: não levanta nada."""
    pytest.fail("TODO Aula 12, Prática 1")


def test_semestre_encerrado() -> None:
    """Turma de 2026.1: "matrículas só no semestre em andamento (2026.2)"."""
    pytest.fail("TODO Aula 12, Prática 1")


def test_disciplina_de_outro_curso() -> None:
    """Aluno de SI numa turma de CC: a mensagem diz os dois cursos (confira o texto inteiro)."""
    pytest.fail("TODO Aula 12, Prática 1")


def test_ja_matriculado() -> None:
    """ja_matriculado=True: "2025001 já está matriculado em CC201 (2026.2)"."""
    pytest.fail("TODO Aula 12, Prática 1")


def test_ordem_das_regras() -> None:
    """Semestre encerrado e curso diferente ao mesmo tempo: vale a primeira regra, a do semestre."""
    pytest.fail("TODO Aula 12, Prática 1")


def test_cancelamento_permitido() -> None:
    """Semestre atual e sem nota: não levanta nada."""
    pytest.fail("TODO Aula 12, Prática 1")


@pytest.mark.parametrize(
    ("nota", "semestre", "mensagem"),
    [
        # TODO Aula 12, Prática 1: preencha esta lista
    ],
)
def test_cancelamento_recusado(
    nota: float | None, semestre: str, mensagem: str
) -> None:
    """Preencha a lista: com nota 7.0, com nota 0.0 e em semestre encerrado."""
    pytest.fail("TODO Aula 12, Prática 1")
