# Desafio da Aula 13: limite de disciplinas por semestre

Individual. Um aluno pode cursar no máximo `config.LIMITE_DE_DISCIPLINAS` disciplinas (6) no mesmo
semestre. Escreva o código e os testes, em `test_desafio_limite.py`.

## Requisitos

- `config.LIMITE_DE_DISCIPLINAS = 6`.
- `acesso_orm`: `contar_matriculas_do_aluno(con, aluno_id, semestre)`, exportada no `__init__.py` e
  trocada também no `BancoFalso` e na fixture `banco_falso`, se você usar dublês.
- Manager: `conferir_matricula` ganha o parâmetro `disciplinas_no_semestre` (com valor padrão 0,
  para os testes que já existem continuarem passando) e recusa com o código
  `limite_de_disciplinas` e a mensagem `"2025001 já cursa 6 disciplinas em 2026.2; o limite é 6"`.
  A regra vem depois da turma lotada.
- Serviço: `matricular` conta e passa o número ao manager.

## Casos mínimos

1. Manager: 5 disciplinas passa; 6 recusa, com o código e a mensagem.
2. Manager: turma lotada e limite ao mesmo tempo: vale `turma_lotada`.
3. Acesso a dados: 2025001 tem 2 matrículas em 2026.2; 2026005 tem 0.
4. Serviço, com `LIMITE_DE_DISCIPLINAS` trocado por 1: 2026005 entra em CC102 e é recusada em
   CC201.
5. API: 409 com `"erro": "limite_de_disciplinas"`.

## Critérios de entrega

- `python -m pytest exercicios/aula13` sem falhas.
- `python -m pytest` (os testes do M8) sem falhas.
- `ruff check .` e `mypy --strict secretaria` sem erros.
