"""Regras de matrícula e de cancelamento.

Algumas regras dependem só do pedido (o semestre da turma, o curso do aluno). Outras dependem do
estado atual do banco (Aula 13): se o aluno já está na turma, quantas vagas já estão ocupadas. O
serviço busca esse estado e passa para cá; o manager só decide.
"""

from secretaria import config
from secretaria.dominio import Aluno, Matricula, Turma
from secretaria.erros import RegraDeNegocioError


def conferir_matricula(
    aluno: Aluno,
    turma: Turma,
    ja_matriculado: bool,
    ocupadas: int,
) -> None:
    """Regras da matrícula, nesta ordem: semestre em andamento, mesmo curso, sem repetir,
    vaga na turma."""
    if turma.semestre != config.SEMESTRE_ATUAL:
        mensagem = f"matrículas só no semestre em andamento ({config.SEMESTRE_ATUAL})"
        # TODO Aula 13, Prática 2: um código próprio para cada regra
        raise RegraDeNegocioError("regra_de_negocio", mensagem)
    if turma.curso != aluno.curso:
        mensagem = f"{turma.codigo} é uma disciplina de {turma.curso}, e o aluno é de {aluno.curso}"
        raise RegraDeNegocioError("regra_de_negocio", mensagem)
    if ja_matriculado:
        mensagem = f"{aluno.matricula} já está matriculado em {turma.codigo} ({turma.semestre})"
        raise RegraDeNegocioError("regra_de_negocio", mensagem)
    # TODO Aula 13, Prática 1: recusar quando ocupadas chega a config.VAGAS_POR_TURMA,
    # com o código "turma_lotada"


def conferir_cancelamento(matricula: Matricula) -> None:
    """Só se cancela matrícula do semestre em andamento e sem nota."""
    if matricula.turma.semestre != config.SEMESTRE_ATUAL:
        mensagem = (
            f"o semestre {matricula.turma.semestre} está encerrado; "
            "a matrícula não pode ser cancelada"
        )
        raise RegraDeNegocioError("regra_de_negocio", mensagem)
    if matricula.nota is not None:
        mensagem = "a matrícula já tem nota e não pode ser cancelada"
        raise RegraDeNegocioError("regra_de_negocio", mensagem)
