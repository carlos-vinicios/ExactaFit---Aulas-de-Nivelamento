"""Aula 12: testes do serviço de consultas com um banco de teste de verdade.

A fixture banco (em conftest.py) copia o escola.db para uma pasta temporária e aponta a
DATABASE_URL para a cópia. Cada teste recebe a sua.
"""

from pathlib import Path

import pytest

from secretaria.erros import NaoEncontradoError
from secretaria.servicos import consultas, notas


def test_boletim_de_um_aluno(banco: Path) -> None:
    boletim = consultas.consultar_boletim("2025001")

    assert boletim.aluno.nome == "Ana Beatriz Souza"
    assert len(boletim.linhas) == 5
    assert boletim.media == 6.67


def test_boletim_de_aluno_inexistente(banco: Path) -> None:
    with pytest.raises(NaoEncontradoError):
        consultas.consultar_boletim("1999999")


def test_nota_lancada_fica_no_banco(banco: Path) -> None:
    notas.lancar_nota("2025001", "CC201", "2026.2", 7.25)

    linha = consultas.consultar_matricula("2025001", "CC201", "2026.2")
    assert linha.matricula.nota == 7.2
