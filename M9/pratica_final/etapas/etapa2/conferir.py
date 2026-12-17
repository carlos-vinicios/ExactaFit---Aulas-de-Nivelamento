"""Conferência da Etapa 2: a camada de serviço.

Rode de dentro da pasta pratica_final:   python -m etapas.etapa2.conferir
Usa um banco só para a conferência (conferencia.db), apagado a cada execução.
"""

import os
from pathlib import Path

from imobiliaria import dados, servicos
from imobiliaria.erros import NaoEncontradoError

Path("conferencia.db").unlink(missing_ok=True)
os.environ["DATABASE_URL"] = "sqlite:///conferencia.db"
dados.criar_tabelas()

casa = servicos.cadastrar_imovel("Rua das Flores, 10", "casa", 350000.0)
terreno = servicos.cadastrar_imovel("Estrada do Sol, km 3", "terreno", 120000.0)
print("1. cadastrados:", casa.id, terreno.id)

print(
    "2. atualizado:",
    servicos.atualizar_imovel(1, "Rua das Flores, 12", "casa", 365000.0),
)
print("3. vendido:", servicos.registrar_venda(1, 360000.0))

try:
    servicos.consultar_imovel(99)
except NaoEncontradoError as erro:
    print("4. consulta do 99:", erro.codigo, "|", erro)

servicos.remover_imovel(2)
print("5. depois de remover o 2:")
for imovel in servicos.listar_imoveis():
    print("  ", imovel)
