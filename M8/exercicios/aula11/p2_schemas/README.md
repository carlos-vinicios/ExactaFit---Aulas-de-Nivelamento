# Aula 11, Prática 2: testes do formato da entrada

Individual. O código testado é `secretaria/api/schemas.py`: as funções `matricula_valida` e
`codigo_valido` e os schemas `NotaEntrada` e `MatriculaEntrada`. Nenhum desses testes precisa de
banco nem de servidor: o formato se confere só olhando o valor.

## Passos

1. Rode a prática: `python -m pytest exercicios/aula11/p2_schemas`. Saída esperada:
   `12 failed, 1 skipped`.
2. Escreva os testes de `matricula_valida`: o que ela aceita devolve o próprio valor; o que ela
   recusa levanta `ValueError` com "7 dígitos". Preencha a lista de recusados com pelo menos 4
   valores diferentes entre si (curto, longo, com letra, com espaço...).
3. Escreva os testes de `NotaEntrada`. Para conferir o tipo do erro do Pydantic:

   ```python
   with pytest.raises(ValidationError) as erro:
       NotaEntrada(nota=10.5)
   assert erro.value.errors()[0]["type"] == "less_than_equal"
   ```

4. Escreva `test_nota_como_texto_numerico` e `test_campo_fora_do_contrato`.
5. Rode até todos passarem.
6. Quebre de propósito: em `matricula_valida`, troque `r"\d{7}"` por `r"\d{6,7}"` (aceitar 6 ou 7
   dígitos) e rode a prática. Desfaça depois.

## Resultado esperado

```text
python -m pytest exercicios/aula11/p2_schemas
..................                                                       [100%]
18 passed
```

O número total depende de quantos valores você pôs na lista de recusados (18 com 6 valores).

## Para pensar

- Com `\d{6,7}`, algum teste falhou? Se nenhum falhou, que valor faltou na lista?
- `NotaEntrada(nota="8.5")` aceita o texto e guarda 8.5. Isso é bom para quem chama a API? Em que
  caso seria ruim?
- Os testes desta prática não abrem o banco. O que isso diz sobre onde fica a conferência de
  formato?
