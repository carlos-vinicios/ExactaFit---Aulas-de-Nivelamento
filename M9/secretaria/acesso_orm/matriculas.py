"""Acesso a dados pelo ORM: matrículas e notas."""

from sqlalchemy import Select, func, select  # noqa: F401 (usado nas práticas)
from sqlalchemy.exc import IntegrityError  # noqa: F401 (usado nas práticas)

from secretaria.dominio import Matricula
from secretaria.erros import RegraDeNegocioError  # noqa: F401 (usado nas práticas)

from . import modelos
from .alunos import aluno_do_modelo
from .conexao import Conexao
from .turmas import turma_do_modelo


def matricula_do_modelo(registro: modelos.Matricula) -> Matricula:
    aluno = aluno_do_modelo(registro.aluno)
    turma = turma_do_modelo(registro.turma)
    return Matricula(aluno, turma, registro.nota)


def consulta_matriculas() -> Select[modelos.Matricula]:
    """SELECT de matrícula com as junções até aluno, turma e disciplina."""
    return (
        select(modelos.Matricula)
        .join(modelos.Matricula.aluno)
        .join(modelos.Matricula.turma)
        .join(modelos.Turma.disciplina)
    )


def matriculas_do_aluno(sessao: Conexao, aluno_id: int) -> list[Matricula]:
    consulta = (
        consulta_matriculas()
        .where(modelos.Matricula.aluno_id == aluno_id)
        .order_by(modelos.Turma.semestre, modelos.Disciplina.codigo)
    )
    return [matricula_do_modelo(r) for r in sessao.scalars(consulta)]


def matriculas_da_turma(sessao: Conexao, turma_id: int) -> list[Matricula]:
    """Matrículas da turma, em ordem de nome do aluno."""
    consulta = (
        consulta_matriculas()
        .where(modelos.Matricula.turma_id == turma_id)
        .order_by(modelos.Aluno.nome)
    )
    return [matricula_do_modelo(r) for r in sessao.scalars(consulta)]


def matriculas_do_curso(sessao: Conexao, curso: str, semestre: str) -> list[Matricula]:
    """Matrículas dos alunos de um curso num semestre (para o ranking)."""
    consulta = (
        consulta_matriculas()
        .join(modelos.Aluno.curso)
        .where(modelos.Curso.sigla == curso, modelos.Turma.semestre == semestre)
        .order_by(modelos.Aluno.nome)
    )
    return [matricula_do_modelo(r) for r in sessao.scalars(consulta)]


def buscar_matricula(sessao: Conexao, aluno_id: int, turma_id: int) -> Matricula | None:
    registro = sessao.get(modelos.Matricula, (aluno_id, turma_id))
    if registro is None:
        return None
    return matricula_do_modelo(registro)


def gravar_nota(sessao: Conexao, aluno_id: int, turma_id: int, nota: float) -> None:
    """Muda a nota; a sessão faz o UPDATE no commit do serviço."""
    registro = sessao.get_one(modelos.Matricula, (aluno_id, turma_id))
    registro.nota = nota


def contar_matriculas(sessao: Conexao, turma_id: int) -> int:
    """Quantos alunos estão matriculados na turma (Aula 13)."""
    raise NotImplementedError("TODO Aula 13, Prática 1")


def inserir_matricula(sessao: Conexao, aluno_id: int, turma_id: int) -> None:
    """Acrescenta uma matrícula sem nota."""
    sessao.add(modelos.Matricula(aluno_id=aluno_id, turma_id=turma_id))
    # TODO Aula 13, Prática 3: se outro pedido gravou a mesma matrícula antes deste, o flush
    # levanta IntegrityError; transforme em RegraDeNegocioError com o código "ja_matriculado"
    sessao.flush()  # o INSERT sai agora: um erro de integridade aparece aqui


def apagar_matricula(sessao: Conexao, aluno_id: int, turma_id: int) -> None:
    sessao.delete(sessao.get_one(modelos.Matricula, (aluno_id, turma_id)))
