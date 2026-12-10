# Aula 14, Prática 3: uma linha por pedido

Individual. Um log de acesso diz, para cada pedido, o que foi pedido, o que foi respondido e
quanto tempo levou. Com um identificador por pedido, quem recebeu um erro pode informar o
identificador, e a linha certa do log é encontrada com uma busca. A função `registrar_acesso`
(`secretaria/api/acesso.py`) já está ligada à aplicação como middleware: ela recebe cada pedido,
chama o resto da aplicação com `await chamar_proxima(request)` e devolve a resposta.

## Passos

1. Rode a prática: `python -m pytest exercicios/aula14/p3_acesso`. Saída esperada: `3 failed`.
2. Em `registrar_acesso`:
   - pegue o identificador do cabeçalho `X-Request-ID`, ou crie um com `uuid.uuid4().hex[:8]`;
   - meça o tempo com `time.perf_counter()` antes e depois de `chamar_proxima`;
   - registre em INFO: `pedido=8a5671b5 GET /alunos/2025001/boletim status=200 duracao_ms=30.8`
     (duração com uma casa: `%.1f`);
   - ponha o identificador no cabeçalho `X-Request-ID` da resposta.
3. Rode até todos passarem. Depois, suba a API com `--no-access-log` e faça alguns pedidos pelo
   REST Client: cada um vira uma linha no terminal, e a resposta traz o `x-request-id`.

## Resultado esperado

```text
python -m pytest exercicios/aula14/p3_acesso
...                                                                      [100%]
3 passed
```

## Para pensar

- Por que esta função é `async def`, se as rotas são `def`?
- Um pedido que termina em 500 aparece no log de acesso? Onde ele aparece?
- Com o log de acesso, como descobrir as cinco rotas mais lentas do dia? E quantos 409 de
  `turma_lotada` aconteceram?
