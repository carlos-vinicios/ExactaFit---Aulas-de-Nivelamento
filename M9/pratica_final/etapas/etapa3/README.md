# Etapa 3: schemas e rotas com FastAPI

Objetivo: a API, como apresentação do sistema. Ela confere o formato do pedido, chama um serviço
por rota e transforma as exceções em respostas de erro.

## O que criar

| Arquivo | Conteúdo |
|---|---|
| `imobiliaria/schemas.py` | `ImovelEntrada`, `VendaEntrada`, `ImovelSaida` e a função `imovel_saida(imovel)` |
| `imobiliaria/api.py` | `app = FastAPI(...)`, os tratadores de erro e as seis rotas do README principal |

## Passos

1. **Schemas de entrada.** Com `extra="forbid"` (`model_config = ConfigDict(extra="forbid")`):
   - `ImovelEntrada`: `endereco` com `Field(min_length=5)`, `tipo` com
     `Literal["casa", "apartamento", "terreno"]` e `preco` com `Field(gt=0)`. Serve ao cadastro e à
     atualização (o `PUT` manda o imóvel inteiro);
   - `VendaEntrada`: `valor` com `Field(gt=0)`.
2. **Schema de saída.** `ImovelSaida` com os seis campos do imóvel, e `imovel_saida(imovel)`, que
   converte o `Imovel` do domínio: `ImovelSaida(**asdict(imovel))` (`asdict` vem de `dataclasses`).
3. **A aplicação.** Em `api.py`, chame `dados.criar_tabelas()` antes de criar o `app`: a tabela é
   criada na primeira vez que a API sobe.
4. **Erros.** Dois tratadores com `@app.exception_handler(...)`, que respondem com
   `JSONResponse(status_code=..., content={"erro": erro.codigo, "mensagem": str(erro)})`:
   `NaoEncontradoError` com 404 e `RegraDeNegocioError` com 409. O 422 fica com a resposta padrão
   do FastAPI.
5. **As rotas.** Cada rota chama um serviço e converte o resultado com `imovel_saida`. O `id` vem do
   caminho (`/imoveis/{id}`); o cadastro responde 201 (`status_code=201`) e a remoção 204.
6. Suba a API:

   ```bash
   uvicorn imobiliaria.api:app --reload
   ```

   e abra `http://127.0.0.1:8000/docs` para ver as rotas.

## Como conferir

Pare o servidor, apague o `imobiliaria.db`, suba de novo e envie, na ordem, os pedidos de
`etapas/etapa3/requisicoes.http` (REST Client). Respostas esperadas:

| Pedido | Status | Corpo |
|---|---|---|
| 1. `POST /imoveis` (casa) | 201 | `{"id":1,"endereco":"Rua das Flores, 10","tipo":"casa","preco":350000.0,"vendido":false,"valor_venda":null}` |
| 2. `POST /imoveis` (apartamento) | 201 | `{"id":2,"endereco":"Av. Brasil, 200, ap 31","tipo":"apartamento","preco":420000.0,"vendido":false,"valor_venda":null}` |
| 3. `GET /imoveis` | 200 | a lista com os dois imóveis acima, nessa ordem |
| 4. `GET /imoveis/1` | 200 | o imóvel 1, igual ao do pedido 1 |
| 5. `GET /imoveis/99` | 404 | `{"erro":"imovel_nao_encontrado","mensagem":"imóvel 99 não encontrado"}` |
| 6. `PUT /imoveis/1` | 200 | `{"id":1,"endereco":"Rua das Flores, 12","tipo":"casa","preco":365000.0,"vendido":false,"valor_venda":null}` |
| 7. `POST /imoveis` fora do formato | 422 | `{"detail":[...]}` com três problemas: `string_too_short` em `endereco`, `literal_error` em `tipo` e `greater_than` em `preco` |
| 8. `POST /imoveis/2/venda` | 200 | `{"id":2,"endereco":"Av. Brasil, 200, ap 31","tipo":"apartamento","preco":420000.0,"vendido":true,"valor_venda":410000.0}` |
| 9. `DELETE /imoveis/1` | 204 | vazio |
| 10. `GET /imoveis/1` | 404 | `{"erro":"imovel_nao_encontrado","mensagem":"imóvel 1 não encontrado"}` |

## Se não bater

- O pedido 5 responde 500: faltou o tratador do `NaoEncontradoError`.
- O pedido 7 responde 201: faltaram as restrições nos `Field` ou o `Literal` do tipo.
- O pedido 9 responde 200 com `null`: faltou `status_code=204` na rota de remoção.
- `Internal Server Error` com `no such table: imovel`: o `criar_tabelas()` não foi chamado, ou o
  banco foi apagado com o servidor no ar (pare, apague e suba de novo).
