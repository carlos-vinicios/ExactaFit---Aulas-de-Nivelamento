# Desafio da Aula 12: o ranking testado nas três camadas

Individual. Escreva do zero, em `test_desafio_ranking.py`, os testes do ranking de um curso
(`GET /cursos/{sigla}/ranking?semestre=&top=`), cada caso na camada em que ele é decidido.

## Casos mínimos

Manager (`relatorios.ranking`, com `testes/fabricas.py`):

1. ordem pela média, com as posições começando em 1;
2. empate na média: vence a ordem do nome;
3. a média de um aluno com várias disciplinas, e o `top` limitando o tamanho da lista;
4. quem não tem nota lançada fica de fora.

Serviço (`consultas.ranking`, com a fixture `banco`):

5. CC em 2026.1, top 3: 2025003 (8.53), 2025002 (8.1) e 2026004 (8.0);
6. CC em 2026.2: lista vazia (ninguém tem nota ainda).

API (com a fixture `cliente`):

7. 200 com o JSON completo para `semestre=2026.1` e `top=2`;
8. `top=0`: 422, detalhe na query, campo top, "deve ser no mínimo 1";
9. sem `semestre`: 422, "é obrigatório";
10. banco fora do ar: 503 `banco_indisponivel`. Use um stub de `dados.abrir` que levanta
    `BancoIndisponivelError`.

## Critérios de entrega

```bash
python -m pytest exercicios/aula12/desafio --cov=secretaria.managers.relatorios --cov-report=term-missing
```

- Todos os testes passam.
- Nenhuma linha da função `ranking` aparece na coluna Missing do relatório de cobertura.
- Sem o `par[1].nome` na chave de ordenação do manager, algum teste falha (desfaça depois).
- `ruff check .` sem erros.
