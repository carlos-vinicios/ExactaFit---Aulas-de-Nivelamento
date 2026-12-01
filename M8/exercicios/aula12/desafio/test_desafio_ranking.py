"""Desafio da Aula 12: o ranking testado nas três camadas.

Rode:  python -m pytest exercicios/aula12/desafio --cov=secretaria.managers.relatorios --cov-report=term-missing
Escreva os testes do zero: manager (com fábricas), serviço (com banco) e API (com cliente).
Os casos mínimos estão no enunciado (README.md desta pasta).
"""

from pathlib import Path  # noqa: F401 (para os seus testes)

import pytest  # noqa: F401 (para os seus testes)
from fastapi.testclient import TestClient  # noqa: F401 (para os seus testes)

from secretaria import acesso_orm as dados  # noqa: F401 (para os seus testes)
from secretaria.erros import BancoIndisponivelError  # noqa: F401 (para os seus testes)
from secretaria.managers import relatorios  # noqa: F401 (para os seus testes)
from secretaria.servicos import consultas  # noqa: F401 (para os seus testes)
from testes import fabricas  # noqa: F401 (para os seus testes)

# TODO Desafio da Aula 12: escreva os testes aqui.
