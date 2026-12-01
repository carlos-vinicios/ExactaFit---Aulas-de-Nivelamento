"""Aula 11, Prática 3: dublês no serviço de cancelamento (secretaria/servicos/matriculas.py).

Rode:  python -m pytest exercicios/aula11/p3_dubles
A fixture banco_falso (conftest.py) troca o acesso a dados pelo BancoFalso (testes/dubles.py).
"""

import pytest

from secretaria import acesso_orm as dados  # noqa: F401 (para os seus testes)
from secretaria.erros import NaoEncontradoError, RegraDeNegocioError  # noqa: F401 (para os seus testes)
from secretaria.servicos import matriculas  # noqa: F401 (para os seus testes)
from testes import fabricas  # noqa: F401 (para os seus testes)
from testes.dubles import BancoFalso


def test_cancela_matricula_sem_nota(banco_falso: BancoFalso) -> None:
    """Matrícula do semestre atual e sem nota: apagada (confira a espiã apagadas)."""
    pytest.fail("TODO Aula 11, Prática 3")


def test_matricula_com_nota_nao_e_apagada(banco_falso: BancoFalso) -> None:
    """Com nota 7.0: RegraDeNegocioError, e a espiã apagadas continua vazia."""
    pytest.fail("TODO Aula 11, Prática 3")


def test_semestre_encerrado_nao_e_apagado(banco_falso: BancoFalso) -> None:
    """Turma de 2026.1: RegraDeNegocioError com "encerrado", e nada apagado."""
    pytest.fail("TODO Aula 11, Prática 3")


def test_aluno_que_nao_esta_na_turma(banco_falso: BancoFalso) -> None:
    """Aluno e turma existem, a matrícula não: NaoEncontradoError com "não está matriculado"."""
    pytest.fail("TODO Aula 11, Prática 3")


def test_turma_inexistente_com_stub(monkeypatch: pytest.MonkeyPatch) -> None:
    """Sem o BancoFalso: um stub de abrir, um de buscar_aluno e um de buscar_turma (None)."""
    pytest.fail("TODO Aula 11, Prática 3")
