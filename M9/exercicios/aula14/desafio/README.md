# Desafio da Aula 14: logs em JSON e nenhum nome de aluno

Individual. Escreva o código e os testes, em `test_desafio_json.py`.

## Requisitos

- Em `secretaria/logs.py`, uma classe `FormatoJson(logging.Formatter)` que escreve cada evento como
  uma linha de JSON com as chaves `quando`, `nivel`, `origem` e `mensagem`, mais `erro` (o
  traceback) quando o evento tem `exc_info`. Use `json.dumps(..., ensure_ascii=False)`.
- Uma função `configurar_json()`, que faz o mesmo que `configurar()` com esse formato.
- Um teste que faz uma sequência de pedidos (boletim, relatório, nota, matrícula, matrícula
  repetida, cancelamento e um 404) e confere que nenhum nome de aluno do banco aparece no log.

## Casos mínimos

1. Uma linha só, que `json.loads` lê, com as quatro chaves e os valores certos.
2. Um evento com exceção traz a chave `erro` com o tipo e a mensagem da exceção.
3. Nenhum nome de aluno nos logs depois da sequência de pedidos.

Dica: para testar o formato, monte o evento com `logging.makeLogRecord({...})` e chame
`FormatoJson().format(evento)`. Não chame `configurar_json()` dentro dos testes: ela troca os
destinos do log, inclusive o do `caplog`.

## Critérios de entrega

- `python -m pytest exercicios/aula14` sem falhas.
- `ruff check .` e `mypy --strict secretaria` sem erros.
