"""Aula 13, Prática 3: quando o estado muda entre a conferência e a gravação.

Rode:  python -m pytest exercicios/aula13/p3_corrida
Para simular dois pedidos ao mesmo tempo, um stub faz buscar_matricula dizer que a matrícula
não existe (como se o outro pedido ainda não tivesse gravado); o INSERT encontra a matrícula que
já está no banco.
"""

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from secretaria import acesso_orm as dados
from secretaria.erros import RegraDeNegocioError
from secretaria.servicos import matriculas


def ainda_nao_gravada(con: object, aluno_id: int, turma_id: int) -> None:
    return None


def test_corrida_no_servico(banco: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(dados, "buscar_matricula", ainda_nao_gravada)

    with pytest.raises(RegraDeNegocioError) as erro:
        matriculas.matricular("2025001", "CC201", "2026.2")

    assert erro.value.codigo == "ja_matriculado"


def test_corrida_na_api(cliente: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(dados, "buscar_matricula", ainda_nao_gravada)

    resposta = cliente.post(
        "/turmas/CC201/2026.2/matriculas", json={"matricula": "2025001"}
    )

    assert resposta.status_code == 409
    assert resposta.json()["erro"] == "ja_matriculado"


def test_nada_foi_duplicado(banco: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(dados, "buscar_matricula", ainda_nao_gravada)
    with pytest.raises(RegraDeNegocioError):
        matriculas.matricular("2025001", "CC201", "2026.2")

    with dados.abrir() as con:
        turma = dados.buscar_turma(con, "CC201", "2026.2")
        assert turma is not None
        assert dados.contar_matriculas(con, turma.id) == 14
