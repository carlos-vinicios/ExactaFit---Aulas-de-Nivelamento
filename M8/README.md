# M8: Testes (Aulas 11 e 12)

Testes automatizados para a secretaria da escola. O sistema é o mesmo do M7 (a API com as camadas
de serviço, manager e acesso a dados), numa versão mais enxuta para ficar fácil de ler e de testar.

```text
M8/
├── secretaria/            o sistema que vamos testar
│   ├── api/               a apresentação HTTP: app.py, schemas.py, erros.py e rotas/
│   ├── servicos/          os casos de uso: abrem o banco e chamam os managers
│   ├── managers/          as regras da escola: avaliação, matrículas e relatórios
│   ├── acesso_orm/        o acesso a dados com o SQLAlchemy
│   └── dominio.py, erros.py, config.py
├── testes/                os testes de exemplo das aulas (rodam com python -m pytest)
│   ├── fabricas.py        objetos do domínio prontos para os testes (Aula 12)
│   └── dubles.py          o BancoFalso, dublê do acesso a dados (Aula 11)
├── ferramentas/
│   └── carga.py           o teste de carga com o Locust (Aula 12)
├── conftest.py            as fixtures: banco_falso, banco e cliente
├── pytest.ini             a configuração do pytest
└── exercicios/            as práticas e os desafios
```

## O que mudou em relação ao M7

Para que o código caiba numa leitura só, a `secretaria` do M8 ficou menor. As camadas e as regras
são as mesmas; saiu o que não é assunto destas aulas:

- não há mais as telas do terminal (`apresentacao/`): a API é a apresentação;
- saíram o exemplo de upload (documentos), a lista paginada de alunos, o `exemplos.py` e o
  `dependencias.py`: o código e o semestre da turma vêm direto como parâmetros das rotas;
- os serviços recebem valores simples, como `lancar_nota("2025001", "CC201", "2026.2", 8.5)`, e
  não mais um schema; a API confere o formato antes de chamar o serviço;
- os tipos de formato (matrícula, código, semestre, sigla) passaram para `api/schemas.py`;
- as respostas de erro são montadas como dicionários em `api/erros.py`, no mesmo formato
  `{"erro", "mensagem", "detalhes"}` da Aula 10;
- os tipos de `dominio.py` são dataclasses simples.

O contrato da API é o mesmo do M7, com uma diferença: o código da disciplina vai em maiúsculas
(`CC201`); `cc201` agora é recusado com 422.

## Preparação

O ambiente virtual é o mesmo dos outros módulos, na raiz do repositório:

```bash
cd ExactaFit---Aulas-de-Nivelamento       # raiz do repositório
git pull
source .venv/bin/activate                 # Windows (PowerShell): .venv\Scripts\Activate.ps1
cd M8
pip install -r requirements-dev.txt
python -m pytest
```

O último comando deve terminar com `19 passed`. Os testes não precisam do `escola.db`: cada teste
que usa banco recebe uma cópia nova, criada a partir de `M4/dados` (veja `conftest.py`).

Para subir a API e conversar com ela, como no M7:

```bash
python ../M4/ferramentas/criar_banco.py escola.db
uvicorn secretaria.api.app:app --reload
```

## Rodando os testes

Sempre de dentro da pasta `M8`:

| Comando | O que faz |
|---|---|
| `python -m pytest` | roda os testes de `testes/` |
| `python -m pytest -v` | um teste por linha, com o nome |
| `python -m pytest testes/test_avaliacao.py` | só um arquivo |
| `python -m pytest testes/test_avaliacao.py::test_nota_seis_aprova` | só um teste |
| `python -m pytest -k fronteiras` | só os testes com "fronteiras" no nome |
| `python -m pytest -x` | para no primeiro que falhar |
| `python -m pytest exercicios/aula11/p1_avaliacao` | uma prática |
| `python -m pytest --cov=secretaria --cov-report=term-missing` | cobertura (Aula 12) |

## O que já vem pronto para os testes

- **`conftest.py`**: o pytest lê este arquivo sozinho. Um teste que tem um parâmetro com o nome de
  uma fixture recebe o que ela devolve:
  - `banco_falso`: troca o acesso a dados pelo `BancoFalso` durante o teste (Aula 11);
  - `banco`: uma cópia nova do banco da escola numa pasta temporária, com a `DATABASE_URL`
    apontando para ela (Aula 12);
  - `cliente`: um `TestClient` da API que usa o banco de teste (Aula 12).
- **`testes/fabricas.py`**: `aluno()`, `turma()` e `matricula()` com valores padrão; cada teste
  muda só o que importa, como `matricula(nota=5.9)` ou `turma(semestre="2026.1")`.
- **`testes/dubles.py`**: o `BancoFalso`, com as listas espiãs `notas_gravadas`, `inseridas` e
  `apagadas`.

## Teste de carga (Aula 12)

O `ferramentas/carga.py` simula usuários consultando boletins e relatórios ao mesmo tempo, com o
Locust. O pacote não está no `requirements-dev.txt`; instale só para esta demonstração:

```bash
pip install locust
python ../M4/ferramentas/criar_banco.py escola.db     # se ainda não tiver o banco
uvicorn secretaria.api.app:app                        # terminal 1
locust -f ferramentas/carga.py --headless -u 50 -r 10 -t 30s --host http://127.0.0.1:8000   # terminal 2
```

`-u` é o número de usuários, `-r` quantos entram por segundo e `-t` a duração. Sem `--headless`, o
Locust abre uma página em http://localhost:8089 com gráficos. Os usuários só fazem leituras: o
banco não muda. O resultado mostra, para cada rota, os pedidos, as falhas, o tempo de resposta
(mediana e percentis, como o p95) e os pedidos por segundo.

## Práticas

Cada arquivo de prática traz os testes já com nome e docstring, e o corpo `pytest.fail("TODO ...")`.
O trabalho é trocar essa linha pelo teste. Antes de escrever, os testes aparecem como `FAILED`; os
que dependem de uma lista para preencher aparecem como `SKIPPED`. A prática termina quando todos
passam e, depois de quebrar o código de propósito, algum deles falha.

| Aula | Pasta | O que testar |
|---|---|---|
| 11 | `exercicios/aula11/p1_avaliacao` | média, arredondamento e semestre encerrado (manager de avaliação) |
| 11 | `exercicios/aula11/p2_schemas` | o formato da entrada: matrícula, código, nota e campo a mais |
| 11 | `exercicios/aula11/p3_dubles` | o serviço de cancelamento com o `BancoFalso` e com stubs |
| 11 | `exercicios/aula11/desafio` | o serviço de matrícula, só com dublês |
| 12 | `exercicios/aula12/p1_manager` | as regras de matrícula e de cancelamento (manager) |
| 12 | `exercicios/aula12/p2_servico` | matricular e cancelar com o banco de teste |
| 12 | `exercicios/aula12/p3_api` | as rotas de turma com o `TestClient` |
| 12 | `exercicios/aula12/desafio` | o ranking nas três camadas, com cobertura |

Para conferir estilo e tipos: `ruff check .` e `mypy --strict secretaria`.

## Referências

- pytest, primeiros passos: https://docs.pytest.org/en/stable/getting-started.html
- pytest, fixtures: https://docs.pytest.org/en/stable/how-to/fixtures.html
- pytest, monkeypatch: https://docs.pytest.org/en/stable/how-to/monkeypatch.html
- FastAPI, testes: https://fastapi.tiangolo.com/pt/tutorial/testing/
- unittest.mock: https://docs.python.org/pt-br/3/library/unittest.mock.html
- Locust, primeiro teste: https://docs.locust.io/en/stable/quickstart.html
