# Aula 12, Prática 2: o serviço de matrículas com o banco de teste

Individual. O código testado é `secretaria/servicos/matriculas.py`, agora com o banco de verdade.
Cada teste pede a fixture `banco` (em `conftest.py`): ela copia o banco da escola para uma pasta
temporária e aponta a `DATABASE_URL` para a cópia. O que um teste grava não aparece no seguinte.

Dados úteis do banco da escola:

| Matrícula | Nome | Situação |
|---|---|---|
| 2026005 | Olívia Santos (CC) | não está em CC201 2026.2 |
| 2025001 | Ana Beatriz Souza (CC) | está em CC201 2026.2, sem nota; tirou 9.9 em CC101 2026.1 |

## Passos

1. Rode a prática: `python -m pytest exercicios/aula12/p2_servico`. Saída esperada: `6 failed`.
2. Escreva os testes. Para conferir o que ficou no banco, use outro serviço depois do que está sendo
   testado (por exemplo, `consultas.consultar_matricula` depois de `matricular`).
3. Rode até todos passarem. Depois, rode só o quarto teste e confira que ele passa sozinho
   também:

   ```bash
   python -m pytest exercicios/aula12/p2_servico -k anterior
   ```

4. Quebre de propósito: no fim de `cancelar_matricula`, antes do `return`, acrescente
   `raise RuntimeError("falha depois de apagar")` e rode. Desfaça depois.

## Resultado esperado

```text
python -m pytest exercicios/aula12/p2_servico
......                                                                   [100%]
6 passed
```

Com o `raise` no fim do serviço, `test_cancelamento_apaga` falha com `RuntimeError`. Antes de
desfazer, escreva um teste rápido que responda: depois desse erro, a matrícula de 2025001 em CC201
2026.2 ainda está no banco? (Chame o serviço dentro de `pytest.raises(RuntimeError)` e consulte a
matrícula em seguida.) Apague esse teste depois de desfazer o `raise`.

## Para pensar

- `test_cancelamento_do_teste_anterior_nao_vale_aqui` passa logo depois de um teste que cancelou a
  mesma matrícula. O que garante isso?
- `test_semestre_encerrado_nao_muda_o_banco` confere que a nota continua 9.9. Que parte do sistema
  garante que nada foi gravado: o manager, o serviço ou a sessão do banco?
- Que defeito estes testes encontram e os da Prática 3 da Aula 11 (com o `BancoFalso`) não
  encontram?
