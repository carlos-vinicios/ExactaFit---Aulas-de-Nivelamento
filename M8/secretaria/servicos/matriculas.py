"""Serviços de matrícula e de cancelamento."""

from secretaria import acesso_orm as dados
from secretaria.dominio import Linha, Matricula, Situacao
from secretaria.managers import matriculas as regras

from .buscas import aluno_existente, matricula_existente, turma_existente


def matricular(matricula: str, codigo: str, semestre: str) -> Linha:
    """Busca aluno e turma, pede ao manager que confira as regras e insere a matrícula."""
    with dados.abrir() as con:
        aluno = aluno_existente(con, matricula)
        turma = turma_existente(con, codigo, semestre)
        ja_matriculado = dados.buscar_matricula(con, aluno.id, turma.id) is not None
        regras.conferir_matricula(aluno, turma, ja_matriculado)
        dados.inserir_matricula(con, aluno.id, turma.id)
        return Linha(Matricula(aluno, turma, None), Situacao.CURSANDO)


def cancelar_matricula(matricula: str, codigo: str, semestre: str) -> Matricula:
    """Confere as regras do cancelamento e apaga a matrícula."""
    with dados.abrir() as con:
        aluno = aluno_existente(con, matricula)
        turma = turma_existente(con, codigo, semestre)
        atual = matricula_existente(con, aluno, turma)
        regras.conferir_cancelamento(atual)
        dados.apagar_matricula(con, aluno.id, turma.id)
        return atual
