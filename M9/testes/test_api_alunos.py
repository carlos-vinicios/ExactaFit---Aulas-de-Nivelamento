"""Aula 12: testes da API com o TestClient, sem servidor e com o banco de teste."""

from fastapi.testclient import TestClient


def test_boletim_responde_200(cliente: TestClient) -> None:
    resposta = cliente.get("/alunos/2025001/boletim")

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["aluno"]["nome"] == "Ana Beatriz Souza"
    assert corpo["media"] == 6.67


def test_aluno_inexistente_responde_404(cliente: TestClient) -> None:
    resposta = cliente.get("/alunos/1999999/boletim")

    assert resposta.status_code == 404
    assert resposta.json() == {
        "erro": "nao_encontrado",
        "mensagem": "aluno 1999999 não encontrado",
        "detalhes": [],
    }


def test_matricula_fora_do_formato_responde_422(cliente: TestClient) -> None:
    resposta = cliente.get("/alunos/20251/boletim")

    assert resposta.status_code == 422
    assert resposta.json()["detalhes"] == [
        {
            "local": "path",
            "campo": "matricula",
            "mensagem": "deve ter 7 dígitos, como 2025001",
        }
    ]
