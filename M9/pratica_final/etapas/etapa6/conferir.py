"""Conferência da Etapa 6: lê o registros.jsonl e resume o que foi registrado.

Rode de dentro da pasta pratica_final:   python -m etapas.etapa6.conferir
"""

import json
from collections import Counter

with open("registros.jsonl", encoding="utf-8") as arquivo:
    eventos = [json.loads(linha) for linha in arquivo]

rotas = [e for e in eventos if e["evento"] == "rota"]
servicos = [e for e in eventos if e["evento"] == "servico"]
status = Counter(e["status"] for e in rotas)
recusados = [e["servico"] for e in servicos if e["resultado"] != "ok"]

print("1. linhas lidas como JSON:", len(eventos))
print("2. rotas:", len(rotas), "| serviços:", len(servicos))
print("3. status das rotas:", dict(sorted(status.items())))
print("4. serviços que não terminaram bem:", recusados)
print("5. chaves de uma linha de rota:", list(rotas[0]))
print("6. chaves de uma linha de serviço:", list(servicos[0]))
