"""Exceções do sistema. Nascem nas camadas de baixo; a API decide o código HTTP de cada uma.

NaoEncontradoError e RegraDeNegocioError levam um código estável, como "turma_lotada", além da
mensagem: o código é para o programa que chama a API decidir o que fazer; a mensagem é para a
pessoa ler (Aula 13).
"""


class SecretariaError(Exception):
    """Base de todos os erros do sistema."""


class NaoEncontradoError(SecretariaError):
    """Aluno, turma ou matrícula que não existe no banco."""

    def __init__(self, codigo: str, mensagem: str) -> None:
        super().__init__(mensagem)
        self.codigo = codigo


class RegraDeNegocioError(SecretariaError):
    """O pedido está no formato certo, mas uma regra da escola não permite atendê-lo."""

    def __init__(self, codigo: str, mensagem: str) -> None:
        super().__init__(mensagem)
        self.codigo = codigo


class BancoIndisponivelError(SecretariaError):
    """Não foi possível abrir ou usar o banco de dados."""
