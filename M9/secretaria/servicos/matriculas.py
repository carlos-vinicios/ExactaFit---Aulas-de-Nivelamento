"""Serviços de matrícula e de cancelamento."""

import logging

from secretaria import acesso_orm as dados
from secretaria.dominio import Linha, Matricula, Situacao
from secretaria.managers import matriculas as regras

from .buscas import aluno_existente, matricula_existente, turma_existente

log = logging.getLogger(__name__)


def matricular(matricula: str, codigo: str, semestre: str) -> Linha:
    """Busca aluno e turma, o estado da turma, pede ao manager que confira as regras e insere."""
    with dados.abrir() as con:
        aluno = aluno_existente(con, matricula)
        turma = turma_existente(con, codigo, semestre)
        # o estado atual: quem já está na turma e quantas vagas estão ocupadas
        ja_matriculado = dados.buscar_matricula(con, aluno.id, turma.id) is not None
        ocupadas = dados.contar_matriculas(con, turma.id)
        regras.conferir_matricula(aluno, turma, ja_matriculado, ocupadas)
        dados.inserir_matricula(con, aluno.id, turma.id)
    # Fora do with: só registra depois do commit, quando a matrícula existe de verdade.
    log.info(
        "matrícula criada: aluno=%s turma=%s semestre=%s", matricula, codigo, semestre
    )
    return Linha(Matricula(aluno, turma, None), Situacao.CURSANDO)


def cancelar_matricula(matricula: str, codigo: str, semestre: str) -> Matricula:
    """Confere as regras do cancelamento e apaga a matrícula."""
    with dados.abrir() as con:
        aluno = aluno_existente(con, matricula)
        turma = turma_existente(con, codigo, semestre)
        atual = matricula_existente(con, aluno, turma)
        regras.conferir_cancelamento(atual)
        dados.apagar_matricula(con, aluno.id, turma.id)
    # TODO Aula 14, Prática 1: registrar "matrícula cancelada", como em matricular
    return atual
