"""Aula 12: testes do manager de relatórios, sem banco e sem dublê."""

from secretaria.dominio import Situacao
from secretaria.managers import relatorios
from testes import fabricas


def test_relatorio_conta_as_tres_situacoes() -> None:
    turma = fabricas.turma()
    matriculas = [
        fabricas.matricula(nota=8.0, quem=fabricas.aluno("2025001")),
        fabricas.matricula(nota=5.0, quem=fabricas.aluno("2025002")),
        fabricas.matricula(nota=7.0, quem=fabricas.aluno("2025003")),
    ]

    relatorio = relatorios.montar_relatorio_turma(turma, matriculas)

    assert relatorio.media == 6.67
    assert relatorio.contagem == {
        Situacao.CURSANDO: 0,
        Situacao.APROVADO: 2,
        Situacao.REPROVADO: 1,
    }


def test_relatorio_de_turma_vazia() -> None:
    relatorio = relatorios.montar_relatorio_turma(fabricas.turma(), [])

    assert relatorio.linhas == []
    assert relatorio.media is None
    assert sum(relatorio.contagem.values()) == 0


def test_boletim_ignora_nota_nao_lancada() -> None:
    aluno = fabricas.aluno()
    matriculas = [fabricas.matricula(nota=9.0), fabricas.matricula(nota=None)]

    boletim = relatorios.montar_boletim(aluno, matriculas)

    assert boletim.media == 9.0
    assert [linha.situacao for linha in boletim.linhas] == [
        Situacao.APROVADO,
        Situacao.CURSANDO,
    ]
