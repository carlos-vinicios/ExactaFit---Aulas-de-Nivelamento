# Aula 13, Prática 1: turma lotada

Individual. Uma regra que depende do estado do banco: a matrícula só passa se a turma ainda tem
vaga. Cada turma tem `config.VAGAS_POR_TURMA` vagas (15).

Os testes já estão prontos em `test_p1_vagas.py`; a prática é escrever o código.

## Passos

1. Rode a prática, de dentro da pasta `M9`:

   ```bash
   python -m pytest exercicios/aula13/p1_vagas
   ```

   Saída esperada antes de começar: `6 failed, 2 passed` (os dois que passam são os casos com
   vaga, que já passavam antes da regra existir).
2. **Acesso a dados.** Em `secretaria/acesso_orm/matriculas.py`, escreva `contar_matriculas`: um
   `select(func.count())` com `where` na `turma_id`, devolvido com `sessao.scalar(...)`.
3. **Serviço.** Leia `matricular` em `secretaria/servicos/matriculas.py`: ele já conta as vagas
   ocupadas e passa o número para o manager. Não há nada para mudar aqui.
4. **Manager.** Em `conferir_matricula` (`secretaria/managers/matriculas.py`), troque o `TODO` pela
   regra: se `ocupadas` chegou a `config.VAGAS_POR_TURMA`, levante
   `RegraDeNegocioError("turma_lotada", mensagem)`, com a mensagem
   `"CC201 (2026.2) está lotada: 15 de 15 vagas ocupadas"` (use o código e o semestre da turma).
5. Rode até todos passarem.

## Resultado esperado

```text
python -m pytest exercicios/aula13/p1_vagas
........                                                                 [100%]
8 passed
```

## Para pensar

- O manager recebe `ocupadas` pronto, em vez de contar sozinho. Por quê?
- Os testes do serviço trocam `config.VAGAS_POR_TURMA` por 14 com `monkeypatch`. Por que não usar
  o banco com 15 vagas e matricular alunos até lotar?
- O que acontece se dois alunos pedirem a última vaga ao mesmo tempo? (A Prática 3 trata de um
  caso parecido.)
