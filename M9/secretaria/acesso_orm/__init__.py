"""Camada de acesso a dados com o SQLAlchemy ORM.

Os serviços usam só as funções listadas aqui, sempre pelo nome do módulo:
`dados.buscar_aluno(con, "2025001")`. Por isso um teste pode trocar uma delas por um dublê
(Aula 11) sem mexer nos serviços.
"""

from .alunos import buscar_aluno
from .conexao import Conexao, abrir
from .matriculas import (
    apagar_matricula,
    buscar_matricula,
    contar_matriculas,
    gravar_nota,
    inserir_matricula,
    matriculas_da_turma,
    matriculas_do_aluno,
    matriculas_do_curso,
)
from .turmas import buscar_turma

__all__ = [
    "Conexao",
    "abrir",
    "apagar_matricula",
    "buscar_aluno",
    "buscar_matricula",
    "buscar_turma",
    "contar_matriculas",
    "gravar_nota",
    "inserir_matricula",
    "matriculas_da_turma",
    "matriculas_do_aluno",
    "matriculas_do_curso",
]
