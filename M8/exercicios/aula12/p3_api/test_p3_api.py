"""Aula 12, Prática 3: as rotas de turma pela API, com o TestClient (secretaria/api/rotas).

Rode:  python -m pytest exercicios/aula12/p3_api
A fixture cliente (conftest.py) já usa o banco de teste.
"""

import pytest
from fastapi.testclient import TestClient

TURMA = "/turmas/CC201/2026.2"


def test_relatorio_da_turma(cliente: TestClient) -> None:
    """GET /turmas/CC201/2026.1: 200, 11 alunos, média 7.77, 9 aprovados e 2 reprovados."""
    pytest.fail("TODO Aula 12, Prática 3")


def test_lancar_nota(cliente: TestClient) -> None:
    """PUT .../matriculas/2025001/nota com {"nota": 8.5}: 200, nota 8.5 e situação aprovado."""
    pytest.fail("TODO Aula 12, Prática 3")


def test_nota_acima_de_dez(cliente: TestClient) -> None:
    """{"nota": 11}: 422 e um detalhe no body, campo nota, "deve ser no máximo 10"."""
    pytest.fail("TODO Aula 12, Prática 3")


def test_matricular_devolve_201_e_location(cliente: TestClient) -> None:
    """POST .../matriculas com 2026005: 201, Location da matrícula nova, e o GET nela dá 200."""
    pytest.fail("TODO Aula 12, Prática 3")


def test_matricula_repetida_devolve_409(cliente: TestClient) -> None:
    """POST com 2025001, que já está na turma: 409 e erro "regra_de_negocio"."""
    pytest.fail("TODO Aula 12, Prática 3")


def test_cancelar_devolve_204_sem_corpo(cliente: TestClient) -> None:
    """DELETE .../matriculas/2025001: 204 e corpo vazio; o GET seguinte dá 404."""
    pytest.fail("TODO Aula 12, Prática 3")


def test_codigo_em_minusculas(cliente: TestClient) -> None:
    """GET /turmas/cc201/2026.2: 422, com o detalhe no path, campo codigo."""
    pytest.fail("TODO Aula 12, Prática 3")
