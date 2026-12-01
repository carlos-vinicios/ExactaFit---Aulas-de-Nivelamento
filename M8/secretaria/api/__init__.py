"""Camada de apresentação: a API da secretaria (M7).

Recebe o pedido HTTP, confere o formato com os schemas, chama um serviço por rota e devolve o
resultado como JSON. As exceções das camadas de baixo viram respostas de erro em erros.py.
"""
