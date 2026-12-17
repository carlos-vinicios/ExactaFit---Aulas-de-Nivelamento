# Etapa 5: testes da camada de serviço

Objetivo: testes automatizados para os seis serviços, incluindo as regras da Etapa 4. Cada teste
roda sobre um banco novo e vazio, criado numa pasta temporária: o teste não depende do
`imobiliaria.db` nem dos outros testes.

## O que criar

| Arquivo | Conteúdo |
|---|---|
| `conftest.py` | a fixture `banco` |
| `testes/test_servicos.py` | os testes da lista abaixo |

O `pytest.ini` desta pasta já está pronto: `python -m pytest` roda os testes de `testes/`.

## Passos

1. **A fixture.** Como a fixture `banco` do `M9/conftest.py`, mas mais simples (a tabela é criada
   pelo SQLAlchemy, sem os arquivos SQL):

   ```python
   @pytest.fixture
   def banco(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
       monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'teste.db'}")
       dados.criar_tabelas()
   ```

   Funciona porque `config.url_banco()` lê a variável a cada chamada.
2. **Os testes.** Cada teste pede a fixture pelo nome (`def test_...(banco: None) -> None:`), chama
   os serviços e confere o resultado. Para os erros, `pytest.raises(...)` e o `codigo` da exceção.
   Uma função auxiliar `cadastrar_casa()`, que cadastra um imóvel e devolve o `id`, evita repetir o
   cadastro em quase todos os testes.

## Os testes necessários

Um teste por linha. O que importa é cobrir cada cenário; os nomes são sugestões.

| Serviço | Teste | Cenário | O que conferir |
|---|---|---|---|
| `cadastrar_imovel` | `test_cadastro_devolve_imovel_nao_vendido` | cadastro num banco vazio | `id` 1, `vendido` falso, `valor_venda` `None` |
| `cadastrar_imovel` | `test_cadastro_fica_gravado` | cadastrar e consultar pelo `id` | a consulta traz o mesmo endereço |
| `listar_imoveis` | `test_lista_vazia_e_depois_com_os_cadastrados` | listar antes e depois de dois cadastros | `[]`, depois os ids `[1, 2]` |
| `consultar_imovel` | `test_consultar_inexistente` | consultar o 99 | `NaoEncontradoError` com `imovel_nao_encontrado` |
| `atualizar_imovel` | `test_atualizar_muda_os_dados` | atualizar e consultar de novo | o endereço e o preço novos |
| `atualizar_imovel` | `test_atualizar_inexistente` | atualizar o 99 | `NaoEncontradoError` |
| `registrar_venda` | `test_venda_marca_o_imovel` | vender e consultar | `vendido` verdadeiro e o `valor_venda` |
| `registrar_venda` | `test_imovel_vendido_nao_e_vendido_de_novo` | vender duas vezes | `RegraDeNegocioError` com `imovel_vendido`, e o `valor_venda` da primeira venda continua |
| `registrar_venda` | `test_venda_de_inexistente` | vender o 99 | `NaoEncontradoError` |
| `remover_imovel` | `test_remover_imovel_nao_vendido` | remover e consultar | a consulta levanta `NaoEncontradoError` |
| `remover_imovel` | `test_imovel_vendido_nao_e_removido` | vender e tentar remover | `RegraDeNegocioError` com `imovel_vendido`, e o imóvel continua lá |
| `remover_imovel` | `test_remover_inexistente` | remover o 99 | `NaoEncontradoError` |

Repare que os testes de regra conferem duas coisas: a recusa e que nada mudou no banco depois dela.

## Como conferir

```bash
python -m pytest
```

```text
............                                                             [100%]
12 passed
```

Depois, quebre de propósito: apague a chamada de `managers.conferir_remocao` em `remover_imovel` e
rode de novo. Deve falhar exatamente `test_imovel_vendido_nao_e_removido`. Desfaça a mudança.

## Se não bater

- Os testes passam sozinhos e falham juntos: algum teste está usando o `imobiliaria.db`; confira se
  todos pedem a fixture `banco` e se `url_banco()` lê a variável a cada chamada (e não uma vez, ao
  importar o módulo).
- `no such table: imovel`: a fixture não chamou `criar_tabelas()` depois do `setenv`.
- Erro ao importar `imobiliaria`: rode o pytest de dentro de `M9/pratica_final`.
