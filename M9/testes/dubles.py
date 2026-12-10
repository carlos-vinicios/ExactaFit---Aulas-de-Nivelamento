"""Dublês de teste da Aula 11 (com as contagens da Aula 13).

BancoFalso é um fake: faz o papel do acesso a dados guardando tudo em listas, na memória.
As listas notas_gravadas, inseridas e apagadas são espiãs: anotam o que o serviço pediu
para gravar, e o teste confere depois.
"""

from collections.abc import Iterator
from contextlib import contextmanager

from secretaria.dominio import Aluno, Matricula, Turma


class BancoFalso:
    def __init__(self) -> None:
        self.alunos: list[Aluno] = []
        self.turmas: list[Turma] = []
        self.matriculas: list[Matricula] = []
        # espiãs: (aluno_id, turma_id, nota) e (aluno_id, turma_id)
        self.notas_gravadas: list[tuple[int, int, float]] = []
        self.inseridas: list[tuple[int, int]] = []
        self.apagadas: list[tuple[int, int]] = []

    def guardar(self, matricula: Matricula) -> None:
        """Preparo dos testes: guarda a matrícula, o aluno e a turma dela."""
        self.alunos.append(matricula.aluno)
        self.turmas.append(matricula.turma)
        self.matriculas.append(matricula)

    @contextmanager
    def abrir(self) -> Iterator[None]:
        """No lugar da sessão do banco: não há nada para abrir nem confirmar."""
        yield None

    def buscar_aluno(self, con: None, matricula: str) -> Aluno | None:
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                return aluno
        return None

    def buscar_turma(self, con: None, codigo: str, semestre: str) -> Turma | None:
        for turma in self.turmas:
            if turma.codigo == codigo and turma.semestre == semestre:
                return turma
        return None

    def buscar_matricula(
        self, con: None, aluno_id: int, turma_id: int
    ) -> Matricula | None:
        for m in self.matriculas:
            if m.aluno.id == aluno_id and m.turma.id == turma_id:
                return m
        return None

    def contar_matriculas(self, con: None, turma_id: int) -> int:
        return len([m for m in self.matriculas if m.turma.id == turma_id])

    def gravar_nota(self, con: None, aluno_id: int, turma_id: int, nota: float) -> None:
        self.notas_gravadas.append((aluno_id, turma_id, nota))

    def inserir_matricula(self, con: None, aluno_id: int, turma_id: int) -> None:
        self.inseridas.append((aluno_id, turma_id))

    def apagar_matricula(self, con: None, aluno_id: int, turma_id: int) -> None:
        self.apagadas.append((aluno_id, turma_id))
