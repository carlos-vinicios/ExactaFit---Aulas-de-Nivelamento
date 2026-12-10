# Aula 14, Prática 2: a causa no log, não na resposta

Individual. Desde a Aula 10, o 503 e o 500 respondem com uma mensagem genérica, sem a causa, para
não mostrar o endereço do banco nem detalhes internos a quem chamou. O problema: a causa também não
fica em lugar nenhum. Agora ela vai para o log.

## Passos

1. Rode a prática: `python -m pytest exercicios/aula14/p2_erros`. Saída esperada: `3 failed`.
2. Em `api/erros.py`, nos tratadores `banco_indisponivel` e `erro_inesperado`, registre em ERROR
   com `exc_info=erro`, que põe o traceback inteiro no log:

   ```python
   log.error("banco indisponível: %s %s", request.method, request.url.path, exc_info=erro)
   ```

   (para o 500, a mensagem é `erro inesperado: GET /caminho`).
3. No tratador `regra_de_negocio`, registre a recusa em WARNING:
   `pedido recusado: POST /turmas/CC201/2026.2/matriculas erro=ja_matriculado`.
4. Rode até todos passarem. Depois, suba a API com um banco que não existe e peça um boletim:

   ```bash
   DATABASE_URL=sqlite:////pasta/que/nao/existe.db uvicorn secretaria.api.app:app --no-access-log
   ```

   A resposta continua genérica; o terminal mostra o traceback com
   `sqlite3.OperationalError: unable to open database file`.

## Resultado esperado

```text
python -m pytest exercicios/aula14/p2_erros
...                                                                      [100%]
3 passed
```

## Para pensar

- Uma regra recusada (409) é um problema do servidor? Por que WARNING, e não ERROR?
- E o 404 e o 422: valem uma linha própria? (Dica: a Prática 3 registra todo pedido.)
- O traceback tem o caminho dos arquivos do servidor. Isso pode ir para o log? E para a resposta?
