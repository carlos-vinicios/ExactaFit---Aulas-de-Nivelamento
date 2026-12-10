"""Desafio da Aula 14: logs em JSON e nenhum nome de aluno nos logs.

Rode:  python -m pytest exercicios/aula14/desafio
Escreva os testes e o código. Os casos mínimos estão no enunciado (README.md desta pasta).
"""

import json  # noqa: F401 (usado nas práticas)
import logging  # noqa: F401 (usado nas práticas)
import sqlite3  # noqa: F401 (usado nas práticas)
from pathlib import Path  # noqa: F401 (usado nas práticas)

import pytest  # noqa: F401 (usado nas práticas)
from fastapi.testclient import TestClient  # noqa: F401 (usado nas práticas)

from secretaria import logs  # noqa: F401 (usado nas práticas)

# TODO Desafio da Aula 14: escreva os testes aqui.
