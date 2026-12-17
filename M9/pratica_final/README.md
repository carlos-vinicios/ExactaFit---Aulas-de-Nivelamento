# Prática final: API de uma imobiliária

Individual, cerca de 1h30. Você vai criar do zero uma API em FastAPI para uma imobiliária, com os
dados num banco SQLite. O sistema é pequeno de propósito: o objetivo é usar, num projeto só, o que
o curso apresentou.

| Assunto | Onde foi visto |
|---|---|
| Modelos com SQLAlchemy, sessão e `select` | Aulas 5 e 7 |
| Camadas: API, serviço, manager e acesso a dados | Aula 6 |
| Schemas, rotas e respostas de erro com FastAPI | Aulas 8, 9 e 10 |
| Testes com pytest e banco de teste | Aulas 11 e 12 |
| Regras que dependem do estado e códigos de erro | Aula 13 |
| Logs | Aula 14 |

## O que o sistema faz

- Cadastra um imóvel novo.
- Atualiza as informações de um imóvel.
- Registra a venda de um imóvel.
- Remove um imóvel, só se ele não tiver sido vendido.
- Lista os imóveis e consulta um imóvel pelo id (para conferir as outras operações).

## Requisitos

### O imóvel

| Campo | Tipo | Regra |
|---|---|---|
| `id` | inteiro | gerado pelo banco |
| `endereco` | texto | pelo menos 5 caracteres |
| `tipo` | texto | `"casa"`, `"apartamento"` ou `"terreno"` |
| `preco` | número | maior que zero |
| `vendido` | booleano | começa `false` |
| `valor_venda` | número ou `null` | `null` até a venda; na venda, o valor pago |

### As rotas

| Método e caminho | Corpo | Resposta |
|---|---|---|
| `POST /imoveis` | `{"endereco", "tipo", "preco"}` | 201 com o imóvel |
| `GET /imoveis` | | 200 com a lista, em ordem de id |
| `GET /imoveis/{id}` | | 200 com o imóvel |
| `PUT /imoveis/{id}` | `{"endereco", "tipo", "preco"}` | 200 com o imóvel atualizado |
| `POST /imoveis/{id}/venda` | `{"valor"}` | 200 com o imóvel vendido |
| `DELETE /imoveis/{id}` | | 204, sem corpo |

O imóvel volta sempre no mesmo formato:

```json
{"id": 1, "endereco": "Rua das Flores, 10", "tipo": "casa", "preco": 350000.0, "vendido": false, "valor_venda": null}
```

### Erros

| Situação | Status | Corpo |
|---|---|---|
| o imóvel do caminho não existe | 404 | `{"erro": "imovel_nao_encontrado", "mensagem": "imóvel 99 não encontrado"}` |
| vender um imóvel já vendido | 409 | `{"erro": "imovel_vendido", "mensagem": "o imóvel 1 já foi vendido"}` |
| remover um imóvel vendido | 409 | `{"erro": "imovel_vendido", "mensagem": "o imóvel 1 foi vendido e não pode ser removido"}` |
| corpo fora do formato | 422 | a resposta padrão do FastAPI (`{"detail": [...]}`) |

## A estrutura

Crie tudo dentro desta pasta (`M9/pratica_final`). **Use estes nomes**: os arquivos de conferência
das etapas importam o seu código por eles.

```text
pratica_final/
├── imobiliaria/
│   ├── __init__.py
│   ├── config.py      Etapa 1   url_banco() e ARQUIVO_DE_LOG
│   ├── dominio.py     Etapa 1   dataclass Imovel
│   ├── modelos.py     Etapa 1   modelo da tabela imovel (SQLAlchemy)
│   ├── dados.py       Etapa 1   acesso a dados
│   ├── erros.py       Etapa 2   NaoEncontradoError e RegraDeNegocioError
│   ├── servicos.py    Etapa 2   um caso de uso por função
│   ├── schemas.py     Etapa 3   formato da entrada e da saída
│   ├── api.py         Etapa 3   app, rotas e respostas de erro
│   ├── managers.py    Etapa 4   regras de negócio
│   └── logs.py        Etapa 6   logs em JSON
├── conftest.py        Etapa 5   fixture banco
├── testes/
│   └── test_servicos.py   Etapa 5
├── etapas/            os guias de cada etapa e os arquivos de conferência (já prontos)
└── pytest.ini         (já pronto)
```

As funções que as conferências usam:

| Arquivo | Funções |
|---|---|
| `dados.py` | `criar_tabelas()`, `abrir()`, `inserir_imovel(sessao, endereco, tipo, preco)`, `buscar_imovel(sessao, id)`, `listar_imoveis(sessao)`, `atualizar_imovel(sessao, id, endereco, tipo, preco)`, `marcar_vendido(sessao, id, valor)`, `apagar_imovel(sessao, id)` |
| `servicos.py` | `cadastrar_imovel(endereco, tipo, preco)`, `listar_imoveis()`, `consultar_imovel(id)`, `atualizar_imovel(id, endereco, tipo, preco)`, `registrar_venda(id, valor)`, `remover_imovel(id)` |
| `managers.py` | `conferir_venda(imovel)`, `conferir_remocao(imovel)` |

## Preparação

O ambiente virtual é o da raiz do repositório, e os pacotes são os do M9 (FastAPI, SQLAlchemy,
uvicorn, pytest e httpx2):

```bash
cd ExactaFit---Aulas-de-Nivelamento        # raiz do repositório
git pull
source .venv/bin/activate                  # Windows (PowerShell): .venv\Scripts\Activate.ps1
pip install -r M9/requirements-dev.txt
cd M9/pratica_final
```

Todos os comandos da prática rodam de dentro de `M9/pratica_final`. O banco (`imobiliaria.db`) é
criado na primeira vez que a API sobe; não há migrações.

## As etapas

Faça na ordem: cada etapa usa o que a anterior criou. Cada guia diz o que criar, dá dicas e mostra
como conferir.

| Etapa | Guia | Tempo | Como conferir |
|---|---|---|---|
| 1. Modelo e acesso a dados | [etapas/etapa1](etapas/etapa1/README.md) | 20 min | `python -m etapas.etapa1.conferir` |
| 2. Serviços | [etapas/etapa2](etapas/etapa2/README.md) | 15 min | `python -m etapas.etapa2.conferir` |
| 3. Schemas e rotas | [etapas/etapa3](etapas/etapa3/README.md) | 20 min | `etapas/etapa3/requisicoes.http` |
| 4. Regras no manager | [etapas/etapa4](etapas/etapa4/README.md) | 10 min | `python -m etapas.etapa4.conferir` e `etapas/etapa4/requisicoes.http` |
| 5. Testes da camada de serviço | [etapas/etapa5](etapas/etapa5/README.md) | 20 min | `python -m pytest` |
| 6. Logs em JSON | [etapas/etapa6](etapas/etapa6/README.md) | 15 min | `python -m etapas.etapa6.conferir` |

## Critérios de entrega

- As conferências das Etapas 1, 2, 4 e 6 mostram a saída esperada de cada guia.
- Os pedidos das Etapas 3 e 4 recebem as respostas esperadas.
- `python -m pytest` passa, com os testes da lista da Etapa 5.
- `ruff check .` e `mypy --strict imobiliaria` sem erros.

## Onde buscar exemplos

O projeto `secretaria` do M9 tem a mesma organização: `M9/secretaria/acesso_orm/conexao.py`
(`abrir()`), `M9/secretaria/api/erros.py` (respostas de erro), `M9/conftest.py` (banco de teste) e o
middleware que você escreveu na Prática 3 da Aula 14 (`M9/secretaria/api/acesso.py`). Os modelos
com SQLAlchemy estão em `M4/modelo_de_dados`.
