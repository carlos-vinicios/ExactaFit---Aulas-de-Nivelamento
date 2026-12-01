"""Montagem dos relatórios: boletim do aluno, relatório da turma e ranking."""

from secretaria.dominio import (
    Aluno,
    Boletim,
    Matricula,
    PosicaoRanking,
    RelatorioTurma,
    Situacao,
    Turma,
)

from .avaliacao import classificar, media


def montar_boletim(aluno: Aluno, matriculas: list[Matricula]) -> Boletim:
    notas = [m.nota for m in matriculas]
    return Boletim(aluno, classificar(matriculas), media(notas))


def montar_relatorio_turma(turma: Turma, matriculas: list[Matricula]) -> RelatorioTurma:
    """Linhas classificadas, média da turma e quantos alunos em cada situação.

    A contagem tem as três situações, mesmo as que ficam com zero.
    """
    linhas = classificar(matriculas)
    contagem = {s: 0 for s in Situacao}
    for linha in linhas:
        contagem[linha.situacao] += 1
    notas = [m.nota for m in matriculas]
    return RelatorioTurma(turma, linhas, media(notas), contagem)


def ranking(matriculas: list[Matricula], top: int) -> list[PosicaoRanking]:
    """Os `top` alunos de maior média; no empate, a ordem é pelo nome.

    Quem não tem nenhuma nota lançada fica fora do ranking.
    """
    alunos: dict[str, Aluno] = {}
    notas: dict[str, list[float | None]] = {}
    for m in matriculas:
        alunos[m.aluno.matricula] = m.aluno
        notas.setdefault(m.aluno.matricula, []).append(m.nota)

    medias: list[tuple[float, Aluno]] = []
    for chave, aluno in alunos.items():
        valor = media(notas[chave])
        if valor is not None:
            medias.append((valor, aluno))

    medias.sort(key=lambda par: (-par[0], par[1].nome))
    return [
        PosicaoRanking(posicao, aluno, valor)
        for posicao, (valor, aluno) in enumerate(medias[:top], start=1)
    ]
