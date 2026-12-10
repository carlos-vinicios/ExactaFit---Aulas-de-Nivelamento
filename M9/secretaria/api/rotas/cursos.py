"""Rotas do recurso curso: /cursos/{sigla}."""

from typing import Annotated

from fastapi import APIRouter, Query

from secretaria.servicos import consultas

from ..schemas import RankingSaida, Semestre, SiglaCurso, ranking_saida

rotas = APIRouter(prefix="/cursos", tags=["cursos"])


@rotas.get("/{sigla}/ranking")
def ranking(
    sigla: SiglaCurso,
    semestre: Annotated[Semestre, Query()],
    top: Annotated[int, Query(ge=1, le=10)] = 3,
) -> RankingSaida:
    """As maiores médias do curso no semestre."""
    posicoes = consultas.ranking(sigla, semestre, top)
    return ranking_saida(sigla, semestre, posicoes)
