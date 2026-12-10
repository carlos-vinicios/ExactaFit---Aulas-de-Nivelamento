"""Serviço de lançamento de nota."""

import logging

from secretaria import acesso_orm as dados
from secretaria.dominio import Linha, Matricula
from secretaria.managers import avaliacao

from .buscas import aluno_existente, matricula_existente, turma_existente

log = logging.getLogger(__name__)


def lancar_nota(matricula: str, codigo: str, semestre: str, nota: float) -> Linha:
    """Lança (ou corrige) a nota de uma matrícula. A API já conferiu o formato."""
    with dados.abrir() as con:
        aluno = aluno_existente(con, matricula)
        turma = turma_existente(con, codigo, semestre)
        atual = matricula_existente(con, aluno, turma)
        nota_final = avaliacao.preparar_nota(atual, nota)
        dados.gravar_nota(con, aluno.id, turma.id, nota_final)
    # TODO Aula 14, Prática 1: registrar "nota lançada" (sem o valor da nota)
    gravada = Matricula(aluno, turma, nota_final)
    return Linha(gravada, avaliacao.situacao(nota_final))
