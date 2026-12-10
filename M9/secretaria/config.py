"""Configuração: onde está o banco, qual é o semestre em andamento e os limites da escola."""

import os

SEMESTRE_ATUAL = "2026.2"

# Aula 13: quantos alunos cabem numa turma.
VAGAS_POR_TURMA = 15


def url_banco() -> str:
    """DATABASE_URL, se estiver definida; senão, o escola.db da pasta atual.

    Os testes usam essa variável para apontar para um banco de teste.
    """
    return os.environ.get("DATABASE_URL", "sqlite:///escola.db")
