# Etapa 1: modelo de dados e acesso a dados

Objetivo: guardar e ler imóveis no SQLite com o SQLAlchemy, numa camada que é a única a falar com o
banco. Ainda não há API.

## O que criar

| Arquivo | Conteúdo |
|---|---|
| `imobiliaria/__init__.py` | vazio (ou uma docstring) |
| `imobiliaria/config.py` | `url_banco()`: a variável `DATABASE_URL`, se existir; senão, `"sqlite:///imobiliaria.db"` |
| `imobiliaria/dominio.py` | `@dataclass Imovel` com `id`, `endereco`, `tipo`, `preco`, `vendido`, `valor_venda`, **nesta ordem** |
| `imobiliaria/modelos.py` | `Base` e o modelo `ImovelModelo` da tabela `imovel` |
| `imobiliaria/dados.py` | as funções da tabela do README principal |

## Passos

1. **O modelo.** Em `modelos.py`, uma classe `Base(DeclarativeBase)` e o modelo com
   `__tablename__ = "imovel"` e um `Mapped[...]` por campo. `vendido` começa em `False`
   (`mapped_column(default=False)`) e `valor_venda` aceita nulo (`Mapped[float | None]`).
2. **A conexão.** Em `dados.py`:
   - `criar_tabelas()` cria a tabela com `Base.metadata.create_all(engine)`;
   - `abrir()` é um `@contextmanager` que abre uma `Session` numa transação
     (`with Session(engine) as sessao, sessao.begin(): yield sessao`): commit no fim do bloco,
     rollback se houver erro. É o mesmo `abrir()` da `secretaria`.
   - Crie o engine com `create_engine(config.url_banco())`. Para não criar um engine novo a cada
     chamada, guarde-o numa função com `@cache` (de `functools`), como em
     `M9/secretaria/acesso_orm/conexao.py`.
3. **A conversão.** Os objetos do ORM não saem desta camada: escreva `para_dominio(registro)`, que
   monta um `Imovel` (do `dominio.py`) a partir do `ImovelModelo`.
4. **As funções.** Todas recebem a `sessao` aberta por quem chama:
   - `inserir_imovel`: `sessao.add(...)` e `sessao.flush()`, para o banco preencher o `id` antes de
     converter;
   - `buscar_imovel`: `sessao.get(ImovelModelo, id)`; devolve `None` se não existir;
   - `listar_imoveis`: `select(ImovelModelo).order_by(ImovelModelo.id)`;
   - `atualizar_imovel` e `marcar_vendido`: buscam com `sessao.get_one(...)` e mudam os atributos (o
     UPDATE sai no commit);
   - `apagar_imovel`: `sessao.delete(...)`.
   Todas, menos `apagar_imovel`, devolvem `Imovel` do domínio.

## Como conferir

```bash
python -m etapas.etapa1.conferir
```

O script usa um banco só dele (`conferencia.db`, apagado a cada execução). Saída esperada:

```text
1. inseridos: 1 2
2. busca do 1: Imovel(id=1, endereco='Rua das Flores, 10', tipo='casa', preco=350000.0, vendido=False, valor_venda=None)
3. busca do 99: None
4. lista depois da atualização e da venda:
   Imovel(id=1, endereco='Rua das Flores, 12', tipo='casa', preco=365000.0, vendido=False, valor_venda=None)
   Imovel(id=2, endereco='Av. Brasil, 200, ap 31', tipo='apartamento', preco=420000.0, vendido=True, valor_venda=410000.0)
5. restantes depois de apagar o 1: 1
```

## Se não bater

- `inseridos: None None`: faltou o `flush()` antes de converter.
- A linha 4 não mostra a atualização: as funções mudaram um objeto que não é o da sessão, ou o
  `abrir()` não faz commit (faltou o `sessao.begin()`).
- `DetachedInstanceError`: algum objeto do ORM saiu do `with`; converta para `Imovel` antes.
- Os campos aparecem em outra ordem: confira a ordem do dataclass.
