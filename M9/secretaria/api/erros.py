"""Respostas de erro da API (Aulas 10, 13 e 14).

Toda resposta de erro tem o mesmo formato:
    {"erro": "aluno_nao_encontrado", "mensagem": "aluno 1999999 não encontrado", "detalhes": []}
Os serviços levantam as exceções de secretaria/erros.py, sem saber de HTTP; é aqui que cada
uma ganha o seu código de status. O campo "erro" traz o código da exceção (Aula 13), e os erros
do servidor deixam a causa no log, sem mostrá-la a quem chamou (Aula 14).
"""

import logging
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from secretaria.erros import (
    BancoIndisponivelError,
    NaoEncontradoError,
    RegraDeNegocioError,
)

log = logging.getLogger(__name__)

# Mensagens em português para os tipos de erro de validação mais comuns.
TRADUCOES = {
    "missing": "é obrigatório",
    "extra_forbidden": "não faz parte do contrato",
    "json_invalid": "o corpo não é um JSON válido",
    "float_parsing": "deve ser um número, como 8.5",
    "int_parsing": "deve ser um número inteiro",
    "greater_than_equal": "deve ser no mínimo {ge:g}",
    "less_than_equal": "deve ser no máximo {le:g}",
}


def resposta(
    codigo: int, erro: str, mensagem: str, detalhes: list[dict[str, str]] | None = None
) -> JSONResponse:
    corpo = {"erro": erro, "mensagem": mensagem, "detalhes": detalhes or []}
    return JSONResponse(status_code=codigo, content=corpo)


def detalhe(item: dict[str, Any]) -> dict[str, str]:
    """Um problema de entrada: onde está (body, path ou query), o campo e a mensagem."""
    local = str(item["loc"][0])
    textos = [parte for parte in item["loc"] if isinstance(parte, str)]
    campo = textos[-1]
    if item["type"] in TRADUCOES:
        mensagem = TRADUCOES[item["type"]].format(**item.get("ctx", {}))
    else:
        mensagem = item["msg"].removeprefix("Value error, ")
    return {"local": local, "campo": campo, "mensagem": mensagem}


def nao_encontrado(request: Request, erro: Exception) -> JSONResponse:
    assert isinstance(erro, NaoEncontradoError)
    # TODO Aula 13, Prática 2: usar o código da exceção (erro.codigo) no lugar do texto fixo
    return resposta(404, "nao_encontrado", str(erro))


def entrada_invalida(request: Request, erro: Exception) -> JSONResponse:
    assert isinstance(erro, RequestValidationError)
    detalhes = [detalhe(item) for item in erro.errors()]
    palavra = "problema" if len(detalhes) == 1 else "problemas"
    mensagem = f"a requisição tem {len(detalhes)} {palavra} de formato"
    return resposta(422, "entrada_invalida", mensagem, detalhes)


def regra_de_negocio(request: Request, erro: Exception) -> JSONResponse:
    assert isinstance(erro, RegraDeNegocioError)
    # TODO Aula 13, Prática 2: usar o código da exceção (erro.codigo) no lugar do texto fixo
    # TODO Aula 14, Prática 2: registrar a recusa como WARNING, com o método, o caminho e o código
    return resposta(409, "regra_de_negocio", str(erro))


def banco_indisponivel(request: Request, erro: Exception) -> JSONResponse:
    # TODO Aula 14, Prática 2: registrar como ERROR, com a causa (exc_info=erro)
    # Quem chamou recebe uma mensagem genérica, sem a causa.
    mensagem = "o banco de dados está indisponível; tente de novo mais tarde"
    return resposta(503, "banco_indisponivel", mensagem)


def erro_inesperado(request: Request, erro: Exception) -> JSONResponse:
    # TODO Aula 14, Prática 2: registrar como ERROR, com a causa (exc_info=erro)
    mensagem = "erro inesperado no servidor; tente de novo mais tarde"
    return resposta(500, "erro_interno", mensagem)


def registrar(app: FastAPI) -> None:
    """Liga cada exceção ao seu tratador. app.py chama esta função uma vez."""
    app.add_exception_handler(NaoEncontradoError, nao_encontrado)
    app.add_exception_handler(RequestValidationError, entrada_invalida)
    app.add_exception_handler(RegraDeNegocioError, regra_de_negocio)
    app.add_exception_handler(BancoIndisponivelError, banco_indisponivel)
    app.add_exception_handler(Exception, erro_inesperado)
