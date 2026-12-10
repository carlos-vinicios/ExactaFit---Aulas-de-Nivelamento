# Aula 13, Prática 2: um código de erro para cada situação

Individual. Até o M8, toda regra recusada respondia `409` com `"erro": "regra_de_negocio"`, e todo
recurso inexistente respondia `404` com `"erro": "nao_encontrado"`. Para saber o que aconteceu,
quem chamava a API tinha de ler a mensagem, que é texto para pessoas e pode mudar. Agora cada
situação ganha um código estável. A tabela de códigos está no README do M9.

Faça a Prática 1 antes: os pedidos de matrícula desta prática passam pela regra das vagas.

## Passos

1. Rode a prática: `python -m pytest exercicios/aula13/p2_codigos`. Saída esperada: `9 failed`.
2. **As exceções.** As exceções de `secretaria/erros.py` já recebem o código:
   `RegraDeNegocioError("turma_lotada", mensagem)`. Procure os `TODO Aula 13, Prática 2` e troque
   os códigos genéricos pelos da tabela:
   - `servicos/buscas.py`: `aluno_nao_encontrado`, `turma_nao_encontrada`,
     `matricula_nao_encontrada`;
   - `managers/matriculas.py`: `semestre_encerrado`, `outro_curso`, `ja_matriculado`,
     `semestre_encerrado` (cancelamento) e `nota_lancada`;
   - `managers/avaliacao.py`: `semestre_encerrado`.
3. **A API.** Em `api/erros.py`, os tratadores `nao_encontrado` e `regra_de_negocio` ainda
   respondem com o texto fixo. Troque pelo código da exceção: `erro.codigo`.
4. Rode até todos passarem.

## Resultado esperado

```text
python -m pytest exercicios/aula13/p2_codigos
.........                                                                [100%]
9 passed
```

Um exemplo de resposta:

```json
{"erro": "ja_matriculado", "mensagem": "2025001 já está matriculado em CC201 (2026.2)", "detalhes": []}
```

## Para pensar

- O status continua 409 para todas as regras. Por que não um status diferente para cada uma?
- A mensagem mudou de texto numa versão nova da API. O que quebra num cliente que comparava a
  mensagem? E num que comparava o código?
- `semestre_encerrado` aparece em três regras diferentes. Isso é um problema?
