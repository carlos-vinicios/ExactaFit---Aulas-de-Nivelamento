"""Rotas do recurso turma: /turmas/{codigo}/{semestre} e as matrículas dentro dela."""

from fastapi import APIRouter, Response

from secretaria.servicos import consultas, matriculas, notas

from ..schemas import (
    CodigoDisciplina,
    MatriculaAluno,
    MatriculaEntrada,
    MatriculaSaida,
    NotaEntrada,
    RelatorioTurmaSaida,
    Semestre,
    matricula_saida,
    relatorio_saida,
)

rotas = APIRouter(prefix="/turmas", tags=["turmas"])


@rotas.get("/{codigo}/{semestre}")
def relatorio(codigo: CodigoDisciplina, semestre: Semestre) -> RelatorioTurmaSaida:
    """Relatório da turma: alunos, notas, situação, média e contagem por situação."""
    return relatorio_saida(consultas.relatorio_turma(codigo, semestre))


@rotas.get("/{codigo}/{semestre}/matriculas/{matricula}")
def matricula(
    codigo: CodigoDisciplina, semestre: Semestre, matricula: MatriculaAluno
) -> MatriculaSaida:
    """Uma matrícula da turma, com a nota e a situação."""
    linha = consultas.consultar_matricula(matricula, codigo, semestre)
    return matricula_saida(linha)


@rotas.put("/{codigo}/{semestre}/matriculas/{matricula}/nota")
def lancar_nota(
    codigo: CodigoDisciplina,
    semestre: Semestre,
    matricula: MatriculaAluno,
    corpo: NotaEntrada,
) -> MatriculaSaida:
    """Lança (ou corrige) a nota do aluno na turma."""
    linha = notas.lancar_nota(matricula, codigo, semestre, corpo.nota)
    return matricula_saida(linha)


@rotas.post("/{codigo}/{semestre}/matriculas", status_code=201)
def matricular(
    codigo: CodigoDisciplina,
    semestre: Semestre,
    corpo: MatriculaEntrada,
    resposta: Response,
) -> MatriculaSaida:
    """Matricula o aluno na turma. O cabeçalho Location aponta para a matrícula nova."""
    linha = matriculas.matricular(corpo.matricula, codigo, semestre)
    endereco = f"/turmas/{codigo}/{semestre}/matriculas/{corpo.matricula}"
    resposta.headers["Location"] = endereco
    return matricula_saida(linha)


@rotas.delete("/{codigo}/{semestre}/matriculas/{matricula}", status_code=204)
def cancelar_matricula(
    codigo: CodigoDisciplina, semestre: Semestre, matricula: MatriculaAluno
) -> None:
    """Cancela a matrícula (só no semestre em andamento e sem nota)."""
    matriculas.cancelar_matricula(matricula, codigo, semestre)
