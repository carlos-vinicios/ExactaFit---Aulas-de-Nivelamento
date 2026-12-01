# Aula 12, Prática 3: as rotas de turma com o TestClient

Individual. O código testado é `secretaria/api/rotas/turmas.py`, de fora para dentro: o teste faz
o pedido HTTP e confere o status, o JSON e os cabeçalhos. A fixture `cliente` (em `conftest.py`)
é um `TestClient` da API, que manda os pedidos sem servidor e usa o banco de teste.

```python
resposta = cliente.put(
    "/turmas/CC201/2026.2/matriculas/2025001/nota", json={"nota": 8.5}
)
resposta.status_code  # 200
resposta.json()["situacao"]  # "aprovado"
resposta.headers["Location"]  # nos POST com 201
```

## Passos

1. Rode a prática: `python -m pytest exercicios/aula12/p3_api`. Saída esperada: `7 failed`.
2. Escreva os testes, um por rota ou por código de status, como pedem as docstrings.
3. Rode até todos passarem.
4. Quebre de propósito: na rota `matricular`, troque `status_code=201` por `status_code=200` e rode.
   Desfaça depois.

## Resultado esperado

```text
python -m pytest exercicios/aula12/p3_api
.......                                                                  [100%]
7 passed
```

Com `status_code=200`, só `test_matricular_devolve_201_e_location` falha: o contrato mudou, e
nenhum teste de manager ou de serviço perceberia.

## Para pensar

- O teste da nota 11 confere o 422. Ele precisa conferir também o 10.5, o -1 e o "dez"? Onde esses
  casos já foram testados?
- O que a API garante que nenhuma outra camada garante?
- Por que `test_cancelar_devolve_204_sem_corpo` confere o GET seguinte, e não só o 204?
