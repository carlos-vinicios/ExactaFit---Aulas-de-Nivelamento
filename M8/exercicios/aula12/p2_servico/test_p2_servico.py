"""Aula 12, Prática 2: o serviço de matrículas com o banco de teste (secretaria/servicos).

Rode:  python -m pytest exercicios/aula12/p2_servico
A fixture banco (conftest.py) dá a cada teste uma cópia nova do escola.db.
Dados úteis: 2026005 (Olívia Santos, CC) não está em CC201 2026.2; 2025001 está, sem nota;
2025001 tirou 9.9 em CC101 2026.1.
"""

from pathlib import Path

import pytest

from secretaria.dominio import Situacao  # noqa: F401 (para os seus testes)
from secretaria.erros import NaoEncontradoError, RegraDeNegocioError  # noqa: F401 (para os seus testes)
from secretaria.servicos import consultas, matriculas, notas  # noqa: F401 (para os seus testes)


def test_matricula_nova_fica_no_banco(banco: Path) -> None:
    """Matricule 2026005 em CC201 2026.2; consultar_matricula encontra, cursando e sem nota."""
    pytest.fail("TODO Aula 12, Prática 2")


def test_matricula_repetida(banco: Path) -> None:
    """2025001 em CC201 2026.2 de novo: RegraDeNegocioError com "já está matriculado"."""
    pytest.fail("TODO Aula 12, Prática 2")


def test_cancelamento_apaga(banco: Path) -> None:
    """Cancele 2025001 em CC201 2026.2; depois, consultar_matricula levanta NaoEncontradoError."""
    pytest.fail("TODO Aula 12, Prática 2")


def test_cancelamento_do_teste_anterior_nao_vale_aqui(banco: Path) -> None:
    """O teste anterior cancelou a matrícula de 2025001; aqui ela tem de estar no banco."""
    pytest.fail("TODO Aula 12, Prática 2")


def test_semestre_encerrado_nao_muda_o_banco(banco: Path) -> None:
    """Cancelar 2025001 em CC101 2026.1 é recusado, e a nota 9.9 continua lá."""
    pytest.fail("TODO Aula 12, Prática 2")


def test_nota_lancada_impede_cancelamento(banco: Path) -> None:
    """Lance 8.0 para 2025001 em CC201 2026.2; depois, cancelar é recusado com "já tem nota"."""
    pytest.fail("TODO Aula 12, Prática 2")
