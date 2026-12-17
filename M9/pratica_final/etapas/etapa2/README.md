# Etapa 2: a camada de serviço

Objetivo: um caso de uso por função, cada um com a sua transação. O serviço é quem abre o banco,
busca o que precisa e grava; quem chama (a API, na Etapa 3) só passa valores simples.

## O que criar

| Arquivo | Conteúdo |
|---|---|
| `imobiliaria/erros.py` | `NaoEncontradoError` e `RegraDeNegocioError`, as duas com `__init__(self, codigo, mensagem)` guardando `self.codigo` |
| `imobiliaria/servicos.py` | `cadastrar_imovel`, `listar_imoveis`, `consultar_imovel`, `atualizar_imovel`, `registrar_venda`, `remover_imovel` |

## Passos

1. **As exceções.** As mesmas da `secretaria` do M9: a mensagem vai para `super().__init__` e o
   código fica em `self.codigo`. `RegraDeNegocioError` só é usada na Etapa 4.
2. **Uma busca que falha.** Escreva `imovel_existente(sessao, id)`: chama `dados.buscar_imovel` e,
   se vier `None`, levanta `NaoEncontradoError("imovel_nao_encontrado", f"imóvel {id} não
   encontrado")`. Os serviços de consulta, atualização, venda e remoção começam por ela.
3. **Os serviços.** Cada função abre a transação com `with dados.abrir() as sessao:` e devolve um
   `Imovel` do domínio (`remover_imovel` não devolve nada). Exemplo:

   ```python
   def cadastrar_imovel(endereco: str, tipo: str, preco: float) -> Imovel:
       with dados.abrir() as sessao:
           return dados.inserir_imovel(sessao, endereco, tipo, preco)
   ```

4. Por enquanto, `registrar_venda` e `remover_imovel` não conferem nada além de o imóvel existir.
   As regras entram na Etapa 4.

## Como conferir

```bash
python -m etapas.etapa2.conferir
```

Saída esperada:

```text
1. cadastrados: 1 2
2. atualizado: Imovel(id=1, endereco='Rua das Flores, 12', tipo='casa', preco=365000.0, vendido=False, valor_venda=None)
3. vendido: Imovel(id=1, endereco='Rua das Flores, 12', tipo='casa', preco=365000.0, vendido=True, valor_venda=360000.0)
4. consulta do 99: imovel_nao_encontrado | imóvel 99 não encontrado
5. depois de remover o 2:
   Imovel(id=1, endereco='Rua das Flores, 12', tipo='casa', preco=365000.0, vendido=True, valor_venda=360000.0)
```

## Se não bater

- A linha 4 mostra um traceback com `NoResultFound`: `consultar_imovel` chamou `get_one` sem passar
  por `imovel_existente`.
- A linha 4 mostra `None`: a consulta devolveu o resultado de `buscar_imovel` direto, sem conferir.
- O serviço importa `sqlalchemy` para fazer consultas: elas ficam em `dados.py`. O serviço só usa a
  sessão que `dados.abrir()` entrega.
