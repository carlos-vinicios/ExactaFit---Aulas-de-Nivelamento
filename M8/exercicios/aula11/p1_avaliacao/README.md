# Aula 11, Prática 1: primeiros testes no manager de avaliação

Individual. O código testado é `secretaria/managers/avaliacao.py`: `media`, `preparar_nota` e
`classificar`. Os testes de `situacao` já estão prontos em `testes/test_avaliacao.py` e servem de
modelo.

## Passos

1. Rode a prática antes de escrever nada, de dentro da pasta `M8`:

   ```bash
   python -m pytest exercicios/aula11/p1_avaliacao
   ```

   Saída esperada: `5 failed, 1 skipped`. Cada `FAILED` mostra `TODO Aula 11, Prática 1`; o
   `SKIPPED` é o teste com a lista vazia.
2. Abra `test_p1_avaliacao.py`. Para cada teste, troque `pytest.fail(...)` pelo que a docstring
   pede, no formato preparar, agir e conferir.
3. Em `test_preparar_nota_arredonda`, preencha a lista com pelo menos 4 pares `(nota, esperada)`,
   um deles com 8.45. Descubra o resultado de `round(8.45, 1)` no terminal do Python antes de
   escrever o esperado.
4. Em `test_preparar_nota_em_semestre_encerrado`, use `pytest.raises` com `match`. A matrícula de
   2026.1 sai de `fabricas.matricula(semestre="2026.1")`.
5. Rode de novo até ver todos passarem.
6. Quebre o código de propósito, um defeito por vez, e rode a prática depois de cada um. Desfaça
   antes do seguinte.
   - Em `preparar_nota`, troque `round(nota, 1)` por `round(nota, 2)`.
   - Em `media`, troque o `return None` por `return 0.0`.

## Resultado esperado

```text
python -m pytest exercicios/aula11/p1_avaliacao
.........                                                                [100%]
9 passed
```

Com `round(nota, 2)`, falham os casos de arredondamento cuja nota tem duas casas (8.46 e 8.45).
Com `return 0.0`, falha `test_media_sem_nenhuma_nota`. Se algum defeito não derrubou nenhum
teste, falta um caso.

## Para pensar

- `round(8.45, 1)` dá 8.4, e não 8.5. Isso é um defeito do sistema ou do esperado? Quem decide?
- Por que conferir a mensagem com `match`, e não só o tipo da exceção?
- Qual dos seus testes você apagaria sem perder nada? Por quê?
