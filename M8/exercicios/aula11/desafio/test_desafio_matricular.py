"""Desafio da Aula 11: o serviço matricular, só com dublês (secretaria/servicos/matriculas.py).

Rode:  python -m pytest exercicios/aula11/desafio
Escreva os testes do zero. Os casos mínimos estão no enunciado (README.md desta pasta).
"""

import pytest  # noqa: F401 (para os seus testes)

from secretaria.dominio import Situacao  # noqa: F401 (para os seus testes)
from secretaria.erros import NaoEncontradoError, RegraDeNegocioError  # noqa: F401 (para os seus testes)
from secretaria.servicos import matriculas  # noqa: F401 (para os seus testes)
from testes import fabricas  # noqa: F401 (para os seus testes)
from testes.dubles import BancoFalso  # noqa: F401 (para os seus testes)

# TODO Desafio da Aula 11: escreva os testes aqui.
