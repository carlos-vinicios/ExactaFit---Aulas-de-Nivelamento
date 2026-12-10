"""Log de acesso: uma linha por pedido, com o tempo de resposta e um identificador (Aula 14).

O identificador vem do cabeçalho X-Request-ID, se quem chamou mandou um; senão, é criado aqui. Ele
volta na resposta, no mesmo cabeçalho: quem recebeu um erro pode informar o identificador, e a
linha certa do log é encontrada com uma busca.
"""

import logging
import time  # noqa: F401 (usado nas práticas)
import uuid  # noqa: F401 (usado nas práticas)
from collections.abc import Awaitable, Callable

from fastapi import Request, Response

log = logging.getLogger(__name__)

ProximaEtapa = Callable[[Request], Awaitable[Response]]


async def registrar_acesso(request: Request, chamar_proxima: ProximaEtapa) -> Response:
    # TODO Aula 14, Prática 3: medir o tempo, registrar uma linha de INFO por pedido
    # (identificador, método, caminho, status e duração em ms) e devolver o X-Request-ID
    return await chamar_proxima(request)
