"""Aula 14, Prática 1: registrar os eventos de negócio.

Rode:  python -m pytest exercicios/aula14/p1_eventos
A fixture caplog, do pytest, guarda tudo o que foi registrado durante o teste.
"""

import logging
from pathlib import Path

import pytest

from secretaria.erros import RegraDeNegocioError
from secretaria.servicos import matriculas, notas


def mensagens(caplog: pytest.LogCaptureFixture, origem: str) -> list[str]:
    return [r.getMessage() for r in caplog.records if r.name == origem]


def test_nota_lancada(banco: Path, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.INFO)

    notas.lancar_nota("2025001", "CC201", "2026.2", 8.5)

    assert mensagens(caplog, "secretaria.servicos.notas") == [
        "nota lançada: aluno=2025001 turma=CC201 semestre=2026.2"
    ]


def test_log_sem_a_nota_e_sem_o_nome(
    banco: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)

    notas.lancar_nota("2025001", "CC201", "2026.2", 8.5)

    assert "8.5" not in caplog.text
    assert "Ana Beatriz" not in caplog.text


def test_matricula_cancelada(banco: Path, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.INFO)

    matriculas.cancelar_matricula("2025001", "CC201", "2026.2")

    registros = [
        r for r in caplog.records if r.name == "secretaria.servicos.matriculas"
    ]
    assert [r.levelname for r in registros] == ["INFO"]
    assert registros[0].getMessage() == (
        "matrícula cancelada: aluno=2025001 turma=CC201 semestre=2026.2"
    )


def test_recusa_nao_vira_evento(banco: Path, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.INFO)

    with pytest.raises(RegraDeNegocioError):
        matriculas.cancelar_matricula("2025001", "CC101", "2026.1")

    assert mensagens(caplog, "secretaria.servicos.matriculas") == []
