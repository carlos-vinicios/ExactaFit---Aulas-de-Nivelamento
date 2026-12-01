# Desafio da Aula 11: o serviço de matrícula só com dublês

Individual. Escreva do zero os testes de `matricular` (`secretaria/servicos/matriculas.py`) em
`test_desafio_matricular.py`, usando a fixture `banco_falso` e a espiã `banco_falso.inseridas`.

## Casos mínimos

1. Matrícula nova: aluna e turma existem, sem matrícula entre elas. O serviço devolve uma `Linha`
   cursando, sem nota, e `inseridas` tem um par `(aluno_id, turma_id)`.
2. Aluno inexistente: `NaoEncontradoError`, e nada inserido.
3. Turma inexistente: `NaoEncontradoError`, e nada inserido.
4. Turma de semestre encerrado: `RegraDeNegocioError`, e nada inserido.
5. Turma de outro curso: `RegraDeNegocioError`, e nada inserido.
6. Aluno já matriculado: `RegraDeNegocioError`, e nada inserido.

Dica: `banco_falso.alunos.append(...)` e `banco_falso.turmas.append(...)` põem aluno e turma sem
matrícula; `banco_falso.guardar(m)` põe os três. Os casos 4 e 5 cabem num teste com
`parametrize`.

## Critérios de entrega

- `python -m pytest exercicios/aula11/desafio` sem falhas, com os seis casos.
- Com a linha `regras.conferir_matricula(aluno, turma, ja_matriculado)` apagada do serviço, pelo
  menos três testes falham (desfaça depois).
- `ruff check .` sem erros.
