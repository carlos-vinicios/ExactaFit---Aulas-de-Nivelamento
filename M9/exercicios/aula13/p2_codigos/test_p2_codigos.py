"""Aula 13, Prática 2: um código de erro para cada situação.

Rode:  python -m pytest exercicios/aula13/p2_codigos
Faça a Prática 1 antes: os pedidos de matrícula passam pela regra das vagas.
"""

import pytest
from fastapi.testclient import TestClient

TURMA = "/turmas/CC201/2026.2"


@pytest.mark.parametrize(
    ("caminho", "codigo"),
    [
        ("/alunos/1999999/boletim", "aluno_nao_encontrado"),
        ("/turmas/CC999/2026.2", "turma_nao_encontrada"),
        (f"{TURMA}/matriculas/2026005", "matricula_nao_encontrada"),
    ],
)
def test_404_diz_o_que_faltou(cliente: TestClient, caminho: str, codigo: str) -> None:
    resposta = cliente.get(caminho)

    assert resposta.status_code == 404
    assert resposta.json()["erro"] == codigo


@pytest.mark.parametrize(
    ("caminho", "aluno", "codigo"),
    [
        ("/turmas/CC201/2026.1/matriculas", "2026005", "semestre_encerrado"),
        ("/turmas/ES201/2026.2/matriculas", "2026005", "outro_curso"),
        (f"{TURMA}/matriculas", "2025001", "ja_matriculado"),
    ],
)
def test_409_da_matricula(
    cliente: TestClient, caminho: str, aluno: str, codigo: str
) -> None:
    resposta = cliente.post(caminho, json={"matricula": aluno})

    assert resposta.status_code == 409
    assert resposta.json()["erro"] == codigo


def test_409_da_nota(cliente: TestClient) -> None:
    resposta = cliente.put(
        "/turmas/CC101/2026.1/matriculas/2025001/nota", json={"nota": 8.0}
    )

    assert resposta.status_code == 409
    assert resposta.json()["erro"] == "semestre_encerrado"


def test_409_do_cancelamento(cliente: TestClient) -> None:
    encerrado = cliente.delete("/turmas/CC101/2026.1/matriculas/2025001")
    cliente.put(f"{TURMA}/matriculas/2025001/nota", json={"nota": 8.0})
    com_nota = cliente.delete(f"{TURMA}/matriculas/2025001")

    assert (encerrado.status_code, encerrado.json()["erro"]) == (
        409,
        "semestre_encerrado",
    )
    assert (com_nota.status_code, com_nota.json()["erro"]) == (409, "nota_lancada")


def test_mensagem_continua_para_a_pessoa(cliente: TestClient) -> None:
    resposta = cliente.post(f"{TURMA}/matriculas", json={"matricula": "2025001"})

    assert (
        resposta.json()["mensagem"] == "2025001 já está matriculado em CC201 (2026.2)"
    )
