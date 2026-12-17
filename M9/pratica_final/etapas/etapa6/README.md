# Etapa 6: logs das rotas e dos serviços em JSON

Objetivo: registrar, num arquivo, cada rota chamada e cada serviço consumido, com o resultado e a
duração. Cada evento vira uma linha de JSON no arquivo `registros.jsonl`.

Por que uma linha por evento, e não um único JSON com uma lista: o arquivo só cresce no fim, sem
reescrever o que já está lá, e cada linha pode ser lida sozinha (`json.loads(linha)`). Esse formato
se chama JSON Lines (extensão `.jsonl`) e é o mais comum para logs.

## O que criar

| Arquivo | Conteúdo |
|---|---|
| `imobiliaria/config.py` | `ARQUIVO_DE_LOG = "registros.jsonl"` |
| `imobiliaria/logs.py` | `log`, `FormatoJson`, `configurar(arquivo)` e o decorador `registrar_servico` |
| `imobiliaria/servicos.py` | `@registrar_servico` em cada um dos seis serviços |
| `imobiliaria/api.py` | `logs.configurar(config.ARQUIVO_DE_LOG)` e um middleware que registra cada rota |

## As linhas

Uma linha de rota e uma de serviço, com estas chaves:

```json
{"quando": "2026-12-17 14:05:48,465", "nivel": "INFO", "evento": "rota", "metodo": "POST", "caminho": "/imoveis", "status": 201, "duracao_ms": 7.6}
{"quando": "2026-12-17 14:05:48,503", "nivel": "WARNING", "evento": "servico", "servico": "registrar_venda", "resultado": "RegraDeNegocioError", "duracao_ms": 0.6}
```

- `evento`: `"rota"` ou `"servico"`.
- `resultado`: `"ok"` quando o serviço termina bem; senão, o nome da exceção, e o nível é WARNING.
- Nada de dados do corpo do pedido (Aula 14): o log diz o que aconteceu, não com quais valores.

## Passos

1. **O logger.** Em `logs.py`, `log = logging.getLogger("imobiliaria")`.
2. **O formato.** Uma classe `FormatoJson(logging.Formatter)` com o método
   `format(self, record)`, que monta um dicionário com `quando` (`self.formatTime(record)`),
   `nivel` (`record.levelname`) e `evento` (`record.getMessage()`), acrescenta os dados extras do
   evento e devolve `json.dumps(..., ensure_ascii=False)`. Os dados extras chegam pelo parâmetro
   `extra` do logging:

   ```python
   log.info("rota", extra={"dados": {"metodo": "POST", "caminho": "/imoveis"}})
   ```

   e, dentro do `format`, ficam em `getattr(record, "dados", {})`.
3. **O destino.** `configurar(arquivo)` cria um `logging.FileHandler(arquivo, encoding="utf-8")`,
   põe o `FormatoJson` nele, acrescenta ao `log` e ajusta o nível para INFO.
4. **Os serviços.** Um decorador (Aula 2) que envolve o serviço, mede o tempo com
   `time.perf_counter()` e registra um evento `"servico"` com o nome da função
   (`servico.__name__`), o resultado e a duração. Se o serviço levantar exceção, registra em
   WARNING e levanta de novo (`raise`), para a API responder como antes. Para o `mypy --strict`, a
   assinatura é:

   ```python
   def registrar_servico[**P, R](servico: Callable[P, R]) -> Callable[P, R]:
   ```

   Use `@functools.wraps(servico)` na função interna, para ela manter o nome do serviço.
5. **As rotas.** Em `api.py`, um middleware `@app.middleware("http")`, como o da Prática 3 da Aula
   14, que mede o tempo de `await chamar_proxima(request)` e registra um evento `"rota"` com
   método, caminho, status e duração.
6. **Ligar.** Em `api.py`, chame `logs.configurar(config.ARQUIVO_DE_LOG)` uma vez, ao subir.

## Como conferir

Pare o servidor, apague o `imobiliaria.db` e o `registros.jsonl`, suba de novo e envie os sete
pedidos de `etapas/etapa4/requisicoes.http`. Depois:

```bash
python -m etapas.etapa6.conferir
```

Saída esperada:

```text
1. linhas lidas como JSON: 14
2. rotas: 7 | serviços: 7
3. status das rotas: {200: 2, 201: 2, 204: 1, 409: 2}
4. serviços que não terminaram bem: ['registrar_venda', 'remover_imovel']
5. chaves de uma linha de rota: ['quando', 'nivel', 'evento', 'metodo', 'caminho', 'status', 'duracao_ms']
6. chaves de uma linha de serviço: ['quando', 'nivel', 'evento', 'servico', 'resultado', 'duracao_ms']
```

Abra o `registros.jsonl`: cada pedido aparece como uma linha de serviço seguida da linha da rota
que o chamou. Um pedido 422 (como o 7 da Etapa 3) só tem a linha da rota: o FastAPI recusa o corpo
antes de chamar o serviço.

## Se não bater

- O arquivo fica vazio: o `configurar` não foi chamado, ou o nível do `log` ficou em WARNING.
- `JSONDecodeError` na conferência: alguma linha não é JSON (por exemplo, o handler sem o
  `FormatoJson`).
- Todas as linhas de serviço trazem o mesmo nome, o da função interna do decorador: faltou o
  `@functools.wraps`.
- Os pedidos 3 e 4 passam a responder 200 ou 204: o decorador engoliu a exceção; depois de
  registrar, ela precisa ser levantada de novo.
- O arquivo cresce enquanto os testes da Etapa 5 rodam: `configurar` foi chamado em `logs.py` ou
  em `servicos.py`; o lugar dele é a `api.py`.
