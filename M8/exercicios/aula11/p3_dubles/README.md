# Aula 11, Prática 3: dublês no serviço de cancelamento

Individual. O código testado é `cancelar_matricula`, em `secretaria/servicos/matriculas.py`. O
serviço abre o banco; aqui, o acesso a dados é trocado por dublês:

- a fixture `banco_falso` (em `conftest.py`) troca as funções de `secretaria.acesso_orm` pelas do
  `BancoFalso` (em `testes/dubles.py`) durante o teste, e desfaz no fim;
- `banco_falso.guardar(m)` põe uma matrícula, com o aluno e a turma dela, no banco falso;
- `banco_falso.apagadas` é a espiã: a lista do que o serviço pediu para apagar.

Os exemplos de `testes/test_notas.py` fazem o mesmo com o lançamento de nota.

## Passos

1. Rode a prática: `python -m pytest exercicios/aula11/p3_dubles`. Saída esperada: `5 failed`.
2. Escreva os quatro primeiros testes com o `banco_falso`. Em cada um, confira o resultado do
   serviço (ou a exceção) e a espiã `apagadas`.
3. Escreva `test_turma_inexistente_com_stub` sem o `banco_falso`: três `monkeypatch.setattr` em
   `dados` (o módulo `secretaria.acesso_orm`), para `abrir`, `buscar_aluno` e `buscar_turma`. Use
   `BancoFalso().abrir` para o `abrir` e uma `lambda` para cada busca.
4. Rode até todos passarem.
5. Quebre de propósito: em `cancelar_matricula`, apague a linha `regras.conferir_cancelamento(atual)`
   e rode. Desfaça depois.

## Resultado esperado

```text
python -m pytest exercicios/aula11/p3_dubles
.....                                                                    [100%]
5 passed
```

Sem a conferência das regras, falham os dois testes que esperam a recusa
(`test_matricula_com_nota_nao_e_apagada` e `test_semestre_encerrado_nao_e_apagado`): o serviço
apagou o que não devia, e a espiã mostra isso.

## Para pensar

- Nenhum desses testes abriu o `escola.db`. Que tipo de defeito eles não conseguem encontrar?
- O `BancoFalso.apagar_matricula` só anota o pedido. Se a função de verdade tivesse um defeito,
  algum teste desta prática perceberia?
- Quando vale um stub de uma linha, e quando vale o fake inteiro?
