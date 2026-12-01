# Aula 12, Prática 1: testes do manager de matrículas

Individual. O código testado é `secretaria/managers/matriculas.py`: `conferir_matricula` e
`conferir_cancelamento`. Um manager recebe objetos do domínio e devolve uma decisão: o teste não
precisa de banco nem de dublê. Os objetos saem de `testes/fabricas.py`:

```python
fabricas.aluno(curso="SI")  # um aluno de SI
fabricas.turma(semestre="2026.1")  # uma turma de semestre encerrado
fabricas.matricula(nota=0.0)  # uma matrícula com nota zero
```

## Passos

1. Rode a prática: `python -m pytest exercicios/aula12/p1_manager`. Saída esperada:
   `6 failed, 1 skipped`.
2. Escreva os testes de `conferir_matricula`. Nos dois testes que pedem o texto inteiro, compare
   `str(erro.value)` com a mensagem completa.
3. Escreva os testes de `conferir_cancelamento` e preencha a lista de casos recusados (nota 7.0,
   nota 0.0 e semestre encerrado).
4. Rode até todos passarem.
5. Quebre de propósito: em `conferir_cancelamento`, troque `if matricula.nota is not None:` por
   `if matricula.nota:` e rode. Desfaça depois.

## Resultado esperado

```text
python -m pytest exercicios/aula12/p1_manager
.........                                                                [100%]
9 passed
```

Com `if matricula.nota:`, só o caso da nota 0.0 falha: zero é falso em Python, e a matrícula
com nota zero passaria a ser cancelada.

## Para pensar

- Por que a nota 0.0 é o caso que pegou o defeito? Que outros valores ficam na mesma fronteira?
- `test_ordem_das_regras` depende da ordem dos `if` no manager. Isso é regra da escola ou detalhe
  de implementação? Vale a pena testar?
- Quantos destes testes você também escreveria na API? Por quê?
