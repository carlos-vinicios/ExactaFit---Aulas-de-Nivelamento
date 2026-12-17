# Etapa 4: a regra de negócio no manager

Objetivo: tirar a decisão do serviço e pôr numa camada própria, sem banco e sem HTTP. Até aqui, um
imóvel vendido pode ser vendido de novo e removido. As regras:

- imóvel vendido não pode ser removido;
- imóvel vendido não pode ser vendido de novo.

## O que criar

| Arquivo | Conteúdo |
|---|---|
| `imobiliaria/managers.py` | `conferir_venda(imovel)` e `conferir_remocao(imovel)` |
| `imobiliaria/servicos.py` | `registrar_venda` e `remover_imovel` chamam o manager antes de gravar |

## Passos

1. **O manager.** Cada função recebe um `Imovel` do domínio e, se `imovel.vendido`, levanta
   `RegraDeNegocioError` com o código `"imovel_vendido"` e a mensagem:
   - venda: `"o imóvel 1 já foi vendido"`;
   - remoção: `"o imóvel 1 foi vendido e não pode ser removido"`.
   O manager não abre banco nem importa nada do FastAPI: recebe o imóvel pronto e decide.
2. **O serviço.** Em `registrar_venda` e `remover_imovel`, guarde o imóvel que
   `imovel_existente` devolve e chame o manager antes de `marcar_vendido` ou `apagar_imovel`, dentro
   do mesmo `with`.
3. A API não muda: o tratador do `RegraDeNegocioError` (409) já existe desde a Etapa 3.

## Como conferir

O manager sozinho, sem banco:

```bash
python -m etapas.etapa4.conferir
```

```text
1. imóvel disponível: venda e remoção permitidas
2. conferir_venda do vendido: imovel_vendido | o imóvel 2 já foi vendido
2. conferir_remocao do vendido: imovel_vendido | o imóvel 2 foi vendido e não pode ser removido
```

A integração com o sistema: pare o servidor, apague o `imobiliaria.db`, suba de novo e envie, na
ordem, os pedidos de `etapas/etapa4/requisicoes.http`:

| Pedido | Status | Corpo |
|---|---|---|
| 1. cadastrar uma casa | 201 | o imóvel 1, com `"vendido":false` |
| 2. vender a casa | 200 | `{"id":1,"endereco":"Rua das Flores, 10","tipo":"casa","preco":350000.0,"vendido":true,"valor_venda":340000.0}` |
| 3. vender de novo | 409 | `{"erro":"imovel_vendido","mensagem":"o imóvel 1 já foi vendido"}` |
| 4. remover o vendido | 409 | `{"erro":"imovel_vendido","mensagem":"o imóvel 1 foi vendido e não pode ser removido"}` |
| 5. consultar o 1 | 200 | o mesmo do pedido 2: `valor_venda` continua 340000.0 |
| 6. cadastrar um terreno | 201 | o imóvel 2, com `"tipo":"terreno"` |
| 7. remover o terreno | 204 | vazio |

## Se não bater

- O pedido 3 responde 200 e o pedido 5 mostra 300000.0: `registrar_venda` não chama
  `conferir_venda`.
- O pedido 4 responde 204: `remover_imovel` não chama `conferir_remocao`.
- O pedido 4 responde 500: o manager levantou outra exceção (por exemplo, `ValueError`) no lugar
  de `RegraDeNegocioError`.
