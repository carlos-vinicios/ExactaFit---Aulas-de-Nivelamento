"""Aula 14, Prática 3: uma linha de log por pedido, com tempo e identificador.

Rode:  python -m pytest exercicios/aula14/p3_acesso
"""

import logging
import re

import pytest
from fastapi.testclient import TestClient

LINHA = re.compile(r"pedido=(\w+) (\w+) (\S+) status=(\d{3}) duracao_ms=\d+\.\d")


def linhas_de_acesso(caplog: pytest.LogCaptureFixture) -> list[str]:
    return [r.getMessage() for r in caplog.records if r.name == "secretaria.api.acesso"]


def test_uma_linha_por_pedido(
    cliente: TestClient, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)

    cliente.get("/saude")
    cliente.get("/alunos/1999999/boletim")

    linhas = linhas_de_acesso(caplog)
    assert len(linhas) == 2
    primeira = LINHA.fullmatch(linhas[0])
    segunda = LINHA.fullmatch(linhas[1])
    assert primeira and primeira.group(2, 3, 4) == ("GET", "/saude", "200")
    assert segunda and segunda.group(2, 3, 4) == (
        "GET",
        "/alunos/1999999/boletim",
        "404",
    )


def test_devolve_o_identificador(
    cliente: TestClient, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)

    resposta = cliente.get("/saude")

    identificador = resposta.headers["X-Request-ID"]
    encontrado = LINHA.fullmatch(linhas_de_acesso(caplog)[0])
    assert encontrado and encontrado.group(1) == identificador


def test_usa_o_identificador_recebido(
    cliente: TestClient, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)

    resposta = cliente.get("/saude", headers={"X-Request-ID": "chamado42"})

    assert resposta.headers["X-Request-ID"] == "chamado42"
    assert linhas_de_acesso(caplog)[0].startswith(
        "pedido=chamado42 GET /saude status=200"
    )
