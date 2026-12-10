"""Buscas que todo serviço faz: o registro existe ou o pedido para aqui."""

from secretaria import acesso_orm as dados
from secretaria.dominio import Aluno, Matricula, Turma
from secretaria.erros import NaoEncontradoError


def aluno_existente(con: dados.Conexao, matricula: str) -> Aluno:
    aluno = dados.buscar_aluno(con, matricula)
    if aluno is None:
        mensagem = f"aluno {matricula} não encontrado"
        # TODO Aula 13, Prática 2: um código próprio para cada busca
        raise NaoEncontradoError("nao_encontrado", mensagem)
    return aluno


def turma_existente(con: dados.Conexao, codigo: str, semestre: str) -> Turma:
    turma = dados.buscar_turma(con, codigo, semestre)
    if turma is None:
        mensagem = f"turma {codigo} ({semestre}) não encontrada"
        raise NaoEncontradoError("nao_encontrado", mensagem)
    return turma


def matricula_existente(con: dados.Conexao, aluno: Aluno, turma: Turma) -> Matricula:
    matricula = dados.buscar_matricula(con, aluno.id, turma.id)
    if matricula is None:
        mensagem = f"{aluno.matricula} não está matriculado em {turma.codigo} ({turma.semestre})"
        raise NaoEncontradoError("nao_encontrado", mensagem)
    return matricula
