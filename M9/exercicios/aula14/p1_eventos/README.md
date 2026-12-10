# Aula 14, Prática 1: registrar os eventos de negócio

Individual. A Aula 14 parte do código do fim da Aula 13. Cada módulo de serviço já tem o seu
logger:

```python
log = logging.getLogger(__name__)  # o nome é o do módulo: secretaria.servicos.notas
```

e `matricular` já registra a matrícula criada, como exemplo:

```python
log.info("matrícula criada: aluno=%s turma=%s semestre=%s", matricula, codigo, semestre)
```

Os testes usam a fixture `caplog` do pytest, que guarda tudo o que foi registrado durante o teste.

## Passos

1. Rode a prática: `python -m pytest exercicios/aula14/p1_eventos`. Saída esperada:
   `2 failed, 2 passed`.
2. Em `cancelar_matricula` (`secretaria/servicos/matriculas.py`), registre
   `matrícula cancelada: aluno=... turma=... semestre=...` em INFO, depois do `with` (só quando a
   matrícula foi apagada de verdade).
3. Em `lancar_nota` (`secretaria/servicos/notas.py`), registre
   `nota lançada: aluno=... turma=... semestre=...`, sem o valor da nota.
4. Rode até todos passarem. Depois, suba a API e faça um PUT de nota pelo REST Client: a linha
   aparece no terminal do servidor.

## Resultado esperado

```text
python -m pytest exercicios/aula14/p1_eventos
....                                                                     [100%]
4 passed
```

## Para pensar

- Por que registrar depois do `with dados.abrir()`, e não antes do `gravar_nota`?
- O log usa a matrícula do aluno, e não o nome. Por quê? E por que a nota fica de fora?
- Por que `log.info("... %s", matricula)` e não `log.info(f"... {matricula}")`?
