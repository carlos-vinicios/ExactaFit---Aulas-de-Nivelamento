"""Regras de avaliação: situação, média e lançamento de nota."""

from secretaria.config import SEMESTRE_ATUAL
from secretaria.dominio import Linha, Matricula, Situacao
from secretaria.erros import RegraDeNegocioError

NOTA_APROVACAO = 6.0


def situacao(nota: float | None) -> Situacao:
    """Sem nota: cursando. Nota a partir de 6: aprovado. Abaixo de 6: reprovado."""
    if nota is None:
        return Situacao.CURSANDO
    if nota >= NOTA_APROVACAO:
        return Situacao.APROVADO
    return Situacao.REPROVADO


def media(notas: list[float | None]) -> float | None:
    """Média das notas lançadas, com duas casas. None se nenhuma nota foi lançada."""
    lancadas = [nota for nota in notas if nota is not None]
    if not lancadas:
        return None
    return round(sum(lancadas) / len(lancadas), 2)


def classificar(matriculas: list[Matricula]) -> list[Linha]:
    """Uma Linha para cada matrícula, com a situação calculada."""
    return [Linha(m, situacao(m.nota)) for m in matriculas]


def preparar_nota(matricula: Matricula, nota: float) -> float:
    """Só se lança nota no semestre em andamento; a nota fica com uma casa decimal."""
    if matricula.turma.semestre != SEMESTRE_ATUAL:
        mensagem = (
            f"o semestre {matricula.turma.semestre} está encerrado; "
            f"notas só podem ser lançadas em {SEMESTRE_ATUAL}"
        )
        # TODO Aula 13, Prática 2: o código semestre_encerrado
        raise RegraDeNegocioError("regra_de_negocio", mensagem)
    return round(nota, 1)
