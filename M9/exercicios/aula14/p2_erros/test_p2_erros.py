"""Aula 14, Prática 2: erros com a causa no log, e não na resposta.

Rode:  python -m pytest exercicios/aula14/p2_erros
"""

import logging
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from secretaria.api.app import app
from secretaria.servicos import consultas


def test_banco_fora_do_ar(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path}/nao_existe/escola.db")

    resposta = TestClient(app).get("/alunos/2025001/boletim")

    assert resposta.status_code == 503
    assert "nao_existe" not in resposta.text  # nada do endereço para quem chamou
    erros = [r for r in caplog.records if r.levelno == logging.ERROR]
    assert len(erros) == 1
    assert erros[0].getMessage() == "banco indisponível: GET /alunos/2025001/boletim"
    assert "unable to open database file" in caplog.text  # a causa ficou no log


def test_erro_inesperado(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    def quebrar(matricula: str) -> None:
        raise RuntimeError("divisão por zero no cálculo da média")

    monkeypatch.setattr(consultas, "consultar_boletim", quebrar)
    cliente = TestClient(app, raise_server_exceptions=False)

    resposta = cliente.get("/alunos/2025001/boletim")

    assert resposta.status_code == 500
    assert "divisão por zero" not in resposta.text
    erros = [r for r in caplog.records if r.levelno == logging.ERROR]
    assert erros[0].getMessage() == "erro inesperado: GET /alunos/2025001/boletim"
    assert erros[0].exc_info is not None
    assert "divisão por zero no cálculo da média" in caplog.text


def test_recusa_vira_warning(
    cliente: TestClient, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)

    cliente.post("/turmas/CC201/2026.2/matriculas", json={"matricula": "2025001"})

    avisos = [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING]
    assert avisos == [
        "pedido recusado: POST /turmas/CC201/2026.2/matriculas erro=ja_matriculado"
    ]
