"""Rotas do recurso aluno: /alunos."""

from fastapi import APIRouter

from secretaria.servicos import consultas

from ..schemas import BoletimSaida, MatriculaAluno, boletim_saida

rotas = APIRouter(prefix="/alunos", tags=["alunos"])


@rotas.get("/{matricula}/boletim")
def boletim(matricula: MatriculaAluno) -> BoletimSaida:
    """Boletim do aluno: disciplinas cursadas, notas, situação e média."""
    return boletim_saida(consultas.consultar_boletim(matricula))
