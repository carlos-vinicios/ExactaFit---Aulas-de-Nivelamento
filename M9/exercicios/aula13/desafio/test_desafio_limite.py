"""Desafio da Aula 13: limite de disciplinas por semestre.

Rode:  python -m pytest exercicios/aula13/desafio
Escreva os testes e o código. Os casos mínimos estão no enunciado (README.md desta pasta).
"""

from pathlib import Path  # noqa: F401 (usado nas práticas)

import pytest  # noqa: F401 (usado nas práticas)
from fastapi.testclient import TestClient  # noqa: F401 (usado nas práticas)

from secretaria import acesso_orm as dados  # noqa: F401 (usado nas práticas)
from secretaria import config  # noqa: F401 (usado nas práticas)
from secretaria.erros import RegraDeNegocioError  # noqa: F401 (usado nas práticas)
from secretaria.managers import matriculas as regras  # noqa: F401 (usado nas práticas)
from secretaria.servicos import matriculas  # noqa: F401 (usado nas práticas)
from testes import fabricas  # noqa: F401 (usado nas práticas)

# TODO Desafio da Aula 13: escreva os testes aqui.
