"""Fábricas de dados de teste: objetos do domínio prontos, com valores padrão.

Cada teste muda só o que importa para ele:
    turma(semestre="2026.1")      uma turma de semestre encerrado
    matricula(nota=5.9)           uma matrícula com nota abaixo de 6
"""

from secretaria.config import SEMESTRE_ATUAL
from secretaria.dominio import Aluno, Matricula, Turma


def aluno(
    matricula: str = "2025001", nome: str = "Ana Beatriz Souza", curso: str = "CC"
) -> Aluno:
    return Aluno(id=int(matricula), matricula=matricula, nome=nome, curso=curso)


def turma(
    codigo: str = "CC201", semestre: str = SEMESTRE_ATUAL, curso: str = "CC"
) -> Turma:
    return Turma(
        id=1,
        codigo=codigo,
        disciplina="Banco de Dados",
        semestre=semestre,
        professor="Juliana Teixeira",
        curso=curso,
    )


def matricula(
    nota: float | None = None, semestre: str = SEMESTRE_ATUAL, quem: Aluno | None = None
) -> Matricula:
    return Matricula(quem or aluno(), turma(semestre=semestre), nota)
