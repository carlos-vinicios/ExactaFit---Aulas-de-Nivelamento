# M9: Qualidade e operação (Aulas 13 e 14)

A mesma `secretaria` enxuta do M8, agora com regras que dependem do estado do banco, códigos de
erro que o cliente consegue distinguir (Aula 13) e logs (Aula 14).

```text
M9/
├── secretaria/
│   ├── api/               app.py, schemas.py, erros.py, rotas/ e acesso.py (log de acesso)
│   ├── servicos/          os casos de uso
│   ├── managers/          as regras da escola
│   ├── acesso_orm/        o acesso a dados com o SQLAlchemy
│   ├── logs.py            a configuração dos logs (Aula 14)
│   └── dominio.py, erros.py, config.py
├── testes/                os testes do M8 (fabricas.py, dubles.py e 19 testes)
├── conftest.py            as fixtures banco_falso, banco e cliente
├── pytest.ini
└── exercicios/            as práticas e os desafios das Aulas 13 e 14
```

## O que mudou em relação ao M8

- `secretaria/erros.py`: `NaoEncontradoError` e `RegraDeNegocioError` levam um **código** além da
  mensagem, como `RegraDeNegocioError("turma_lotada", "CC201 (2026.2) está lotada: ...")`.
- `config.py`: `VAGAS_POR_TURMA = 15`.
- `acesso_orm`: `contar_matriculas(con, turma_id)` (Aula 13, Prática 1).
- `servicos/matriculas.py`: `matricular` conta as vagas ocupadas antes de pedir a decisão ao
  manager; `conferir_matricula` ganhou o parâmetro `ocupadas`.
- `logs.py`, `api/acesso.py` e os loggers dos serviços e de `api/erros.py` (Aula 14).

## Preparação

O ambiente virtual é o mesmo dos outros módulos, na raiz do repositório:

```bash
cd ExactaFit---Aulas-de-Nivelamento       # raiz do repositório
git pull
source .venv/bin/activate                 # Windows (PowerShell): .venv\Scripts\Activate.ps1
cd M9
pip install -r requirements-dev.txt
python -m pytest
```

O último comando deve terminar com `19 passed` (os testes do M8). Para subir a API:

```bash
python ../M4/ferramentas/criar_banco.py escola.db
uvicorn secretaria.api.app:app --reload --no-access-log
```

O `--no-access-log` desliga o log de acesso do uvicorn: a partir da Aula 14, a secretaria escreve o
seu, com mais informação.

## Como as práticas funcionam

Nas Aulas 13 e 14, **os testes já estão prontos** em `exercicios/`: a prática é escrever o código
(procure os `TODO` em `secretaria/`) até todos passarem. Antes de começar, os testes da prática
aparecem como `FAILED`.

```bash
python -m pytest exercicios/aula13/p1_vagas      # uma prática
python -m pytest exercicios/aula13               # a aula inteira
```

Faça as práticas na ordem: os pedidos de matrícula da Prática 2 passam pela regra das vagas da
Prática 1, e a Aula 14 parte do código do fim da Aula 13.

| Aula | Pasta | O que fazer |
|---|---|---|
| 13 | `exercicios/aula13/p1_vagas` | turma lotada: contar as matrículas e recusar quando não há vaga |
| 13 | `exercicios/aula13/p2_codigos` | um código de erro para cada situação, no 404 e no 409 |
| 13 | `exercicios/aula13/p3_corrida` | a matrícula repetida que passa pela conferência vira 409, e não 500 |
| 13 | `exercicios/aula13/desafio` | limite de disciplinas por semestre, com os testes |
| 14 | `exercicios/aula14/p1_eventos` | registrar a nota lançada e a matrícula cancelada |
| 14 | `exercicios/aula14/p2_erros` | 503 e 500 com a causa no log; recusas como WARNING |
| 14 | `exercicios/aula14/p3_acesso` | uma linha por pedido, com duração e identificador |
| 14 | `exercicios/aula14/desafio` | logs em JSON e nenhum nome de aluno nos logs |

## Os códigos de erro (a partir da Aula 13)

| Status | `erro` | Quando |
|---|---|---|
| 404 | `aluno_nao_encontrado`, `turma_nao_encontrada`, `matricula_nao_encontrada` | o recurso do caminho não existe |
| 409 | `semestre_encerrado` | nota, matrícula ou cancelamento fora do semestre em andamento |
| 409 | `outro_curso` | disciplina de outro curso |
| 409 | `ja_matriculado` | o aluno já está na turma |
| 409 | `turma_lotada` | todas as vagas ocupadas |
| 409 | `nota_lancada` | cancelar matrícula que já tem nota |
| 422 | `entrada_invalida` | o pedido está fora do formato |
| 503 | `banco_indisponivel` | o banco não respondeu |
| 500 | `erro_interno` | qualquer outro erro |

Para conferir estilo e tipos: `ruff check .` e `mypy --strict secretaria`.

## Referências

- Python, logging (tutorial básico): https://docs.python.org/pt-br/3/howto/logging.html
- pytest, caplog: https://docs.pytest.org/en/stable/how-to/logging.html
- MDN, 409 Conflict: https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Reference/Status/409
- SQLAlchemy, IntegrityError: https://docs.sqlalchemy.org/en/21/errors.html#integrityerror
- FastAPI, middleware: https://fastapi.tiangolo.com/pt/tutorial/middleware/
