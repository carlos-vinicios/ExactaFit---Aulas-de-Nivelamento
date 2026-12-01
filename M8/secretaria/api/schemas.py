"""Schemas da API: o formato do que entra e do que sai (o contrato, Aula 8).

Formato é diferente de regra de negócio: "a nota vai de 0 a 10" é formato e fica aqui;
"só se lança nota no semestre em andamento" depende do banco e fica no manager.
"""

import re
from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict, Field

from secretaria.dominio import (
    Aluno,
    Boletim,
    Linha,
    PosicaoRanking,
    RelatorioTurma,
    Situacao,
    Turma,
)


# Entrada: os valores do caminho e do corpo.
def matricula_valida(valor: str) -> str:
    if not re.fullmatch(r"\d{7}", valor):
        raise ValueError("deve ter 7 dígitos, como 2025001")
    return valor


def codigo_valido(valor: str) -> str:
    if not re.fullmatch(r"[A-Z]{2}\d{3}", valor):
        raise ValueError("deve ter 2 letras maiúsculas e 3 dígitos, como CC201")
    return valor


def semestre_valido(valor: str) -> str:
    if not re.fullmatch(r"\d{4}\.[12]", valor):
        raise ValueError("deve estar no formato AAAA.1 ou AAAA.2, como 2026.2")
    return valor


def sigla_valida(valor: str) -> str:
    if not re.fullmatch(r"[A-Z]{2}", valor):
        raise ValueError("deve ter 2 letras maiúsculas, como CC")
    return valor


MatriculaAluno = Annotated[str, AfterValidator(matricula_valida)]
CodigoDisciplina = Annotated[str, AfterValidator(codigo_valido)]
Semestre = Annotated[str, AfterValidator(semestre_valido)]
SiglaCurso = Annotated[str, AfterValidator(sigla_valida)]


class NotaEntrada(BaseModel):
    """Corpo do lançamento de nota."""

    model_config = ConfigDict(extra="forbid")

    nota: float = Field(ge=0, le=10)


class MatriculaEntrada(BaseModel):
    """Corpo da matrícula numa turma."""

    model_config = ConfigDict(extra="forbid")

    matricula: MatriculaAluno


# Saída: o JSON das respostas.
class AlunoSaida(BaseModel):
    matricula: str
    nome: str
    curso: str


class TurmaSaida(BaseModel):
    codigo: str
    disciplina: str
    semestre: str
    professor: str
    curso: str


class LinhaBoletim(BaseModel):
    semestre: str
    codigo: str
    disciplina: str
    nota: float | None
    situacao: Situacao


class BoletimSaida(BaseModel):
    aluno: AlunoSaida
    disciplinas: list[LinhaBoletim]
    media: float | None


class LinhaTurma(BaseModel):
    matricula: str
    nome: str
    nota: float | None
    situacao: Situacao


class RelatorioTurmaSaida(BaseModel):
    turma: TurmaSaida
    alunos: list[LinhaTurma]
    media: float | None
    contagem: dict[Situacao, int]


class MatriculaSaida(BaseModel):
    aluno: AlunoSaida
    turma: TurmaSaida
    nota: float | None
    situacao: Situacao


class PosicaoSaida(BaseModel):
    posicao: int
    matricula: str
    nome: str
    media: float


class RankingSaida(BaseModel):
    curso: str
    semestre: str
    posicoes: list[PosicaoSaida]


# Conversões: do domínio para o contrato.
def aluno_saida(aluno: Aluno) -> AlunoSaida:
    return AlunoSaida(matricula=aluno.matricula, nome=aluno.nome, curso=aluno.curso)


def turma_saida(turma: Turma) -> TurmaSaida:
    return TurmaSaida(
        codigo=turma.codigo,
        disciplina=turma.disciplina,
        semestre=turma.semestre,
        professor=turma.professor,
        curso=turma.curso,
    )


def boletim_saida(boletim: Boletim) -> BoletimSaida:
    disciplinas = []
    for linha in boletim.linhas:
        turma = linha.matricula.turma
        disciplinas.append(
            LinhaBoletim(
                semestre=turma.semestre,
                codigo=turma.codigo,
                disciplina=turma.disciplina,
                nota=linha.matricula.nota,
                situacao=linha.situacao,
            )
        )
    return BoletimSaida(
        aluno=aluno_saida(boletim.aluno), disciplinas=disciplinas, media=boletim.media
    )


def relatorio_saida(relatorio: RelatorioTurma) -> RelatorioTurmaSaida:
    alunos = []
    for linha in relatorio.linhas:
        aluno = linha.matricula.aluno
        alunos.append(
            LinhaTurma(
                matricula=aluno.matricula,
                nome=aluno.nome,
                nota=linha.matricula.nota,
                situacao=linha.situacao,
            )
        )
    return RelatorioTurmaSaida(
        turma=turma_saida(relatorio.turma),
        alunos=alunos,
        media=relatorio.media,
        contagem=relatorio.contagem,
    )


def matricula_saida(linha: Linha) -> MatriculaSaida:
    return MatriculaSaida(
        aluno=aluno_saida(linha.matricula.aluno),
        turma=turma_saida(linha.matricula.turma),
        nota=linha.matricula.nota,
        situacao=linha.situacao,
    )


def ranking_saida(
    curso: str, semestre: str, posicoes: list[PosicaoRanking]
) -> RankingSaida:
    lista = []
    for p in posicoes:
        lista.append(
            PosicaoSaida(
                posicao=p.posicao,
                matricula=p.aluno.matricula,
                nome=p.aluno.nome,
                media=p.media,
            )
        )
    return RankingSaida(curso=curso, semestre=semestre, posicoes=lista)
