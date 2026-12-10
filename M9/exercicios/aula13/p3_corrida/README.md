# Aula 13, Prática 3: quando o estado muda no meio do caminho

Individual. O serviço `matricular` confere se o aluno já está na turma e, se não está, insere a
matrícula. Entre a conferência e o `INSERT`, outro pedido igual pode ter gravado a mesma
matrícula (dois cliques seguidos no botão, por exemplo). O banco recusa a segunda gravação, porque
a chave primária de `matricula` é o par aluno e turma, e o SQLAlchemy levanta `IntegrityError`.
Hoje, isso chega à API como `500 erro_interno`.

Os testes simulam a corrida com um stub: `buscar_matricula` diz que a matrícula não existe, como
se o outro pedido ainda não tivesse gravado.

## Passos

1. Rode a prática: `python -m pytest exercicios/aula13/p3_corrida`. Saída esperada, com a Prática 1
   feita: `3 failed`, com `IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed`.
2. Em `inserir_matricula` (`secretaria/acesso_orm/matriculas.py`), envolva o `sessao.flush()` num
   `try` e, no `except IntegrityError as erro`, levante
   `RegraDeNegocioError("ja_matriculado", "o aluno já está matriculado nesta turma") from erro`.
3. Rode até todos passarem.

## Resultado esperado

```text
python -m pytest exercicios/aula13/p3_corrida
...                                                                      [100%]
3 passed
```

## Para pensar

- Se o banco já garante que não há matrícula repetida, a conferência do manager ainda é útil?
- Por que o `except` fica no acesso a dados, e não no serviço ou na API?
- A regra das vagas (Prática 1) também tem uma corrida: dois pedidos podem ver 14 ocupadas e os
  dois gravarem. O banco não impede essa. Como se poderia impedir?
