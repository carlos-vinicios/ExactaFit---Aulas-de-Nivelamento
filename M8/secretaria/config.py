"""Configuração: onde está o banco e qual é o semestre em andamento."""

import os

SEMESTRE_ATUAL = "2026.2"


def url_banco() -> str:
    """DATABASE_URL, se estiver definida; senão, o escola.db da pasta atual.

    Os testes da Aula 12 usam essa variável para apontar para um banco de teste.
    """
    return os.environ.get("DATABASE_URL", "sqlite:///escola.db")
