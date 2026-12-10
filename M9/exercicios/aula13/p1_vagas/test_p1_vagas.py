"""Aula 13, Prática 1: turma lotada, uma regra que depende do estado do banco.

Rode:  python -m pytest exercicios/aula13/p1_vagas
Os testes já estão prontos: a prática é escrever o código que faz todos passarem.
"""

from pathlib import Path

import pytest

from secretaria import acesso_orm as dados
from secretaria import config
from secretaria.erros import RegraDeNegocioError
from secretaria.managers import matriculas as regras
from secretaria.servicos import matriculas
from testes import fabricas


# Manager: a decisão, com o número de vagas ocupadas já contado.
@pytest.mark.parametrize("ocupadas", [0, 14])
def test_com_vaga_a_matricula_passa(ocupadas: int) -> None:
    regras.conferir_matricula(fabricas.aluno(), fabricas.turma(), False, ocupadas)


@pytest.mark.parametrize("ocupadas", [15, 16])
def test_turma_cheia_recusa(ocupadas: int) -> None:
    with pytest.raises(RegraDeNegocioError) as erro:
        regras.conferir_matricula(fabricas.aluno(), fabricas.turma(), False, ocupadas)

    assert erro.value.codigo == "turma_lotada"
    assert f"{ocupadas} de 15 vagas ocupadas" in str(erro.value)


# Acesso a dados: a contagem.
def test_contar_matriculas(banco: Path) -> None:
    with dados.abrir() as con:
        atual = dados.buscar_turma(con, "CC201", "2026.2")
        anterior = dados.buscar_turma(con, "CC201", "2026.1")
        assert atual is not None and anterior is not None
        assert dados.contar_matriculas(con, atual.id) == 14
        assert dados.contar_matriculas(con, anterior.id) == 11


# Serviço: o estado muda com as matrículas e os cancelamentos.
def test_ultima_vaga(banco: Path) -> None:
    matriculas.matricular("2026005", "CC201", "2026.2")

    with dados.abrir() as con:
        turma = dados.buscar_turma(con, "CC201", "2026.2")
        assert turma is not None
        assert dados.contar_matriculas(con, turma.id) == 15


def test_turma_lotada_no_servico(banco: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "VAGAS_POR_TURMA", 14)

    with pytest.raises(RegraDeNegocioError) as erro:
        matriculas.matricular("2026005", "CC201", "2026.2")

    assert erro.value.codigo == "turma_lotada"


def test_cancelamento_libera_vaga(banco: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "VAGAS_POR_TURMA", 14)

    matriculas.cancelar_matricula("2025001", "CC201", "2026.2")
    linha = matriculas.matricular("2026005", "CC201", "2026.2")

    assert linha.matricula.aluno.matricula == "2026005"
