"""Conferência da Etapa 1: o modelo e a camada de acesso a dados.

Rode de dentro da pasta pratica_final:   python -m etapas.etapa1.conferir
Usa um banco só para a conferência (conferencia.db), apagado a cada execução.
"""

import os
from pathlib import Path

from imobiliaria import dados

Path("conferencia.db").unlink(missing_ok=True)
os.environ["DATABASE_URL"] = "sqlite:///conferencia.db"
dados.criar_tabelas()

with dados.abrir() as sessao:
    casa = dados.inserir_imovel(sessao, "Rua das Flores, 10", "casa", 350000.0)
    apto = dados.inserir_imovel(
        sessao, "Av. Brasil, 200, ap 31", "apartamento", 420000.0
    )
    print("1. inseridos:", casa.id, apto.id)

with dados.abrir() as sessao:
    print("2. busca do 1:", dados.buscar_imovel(sessao, 1))
    print("3. busca do 99:", dados.buscar_imovel(sessao, 99))
    dados.atualizar_imovel(sessao, 1, "Rua das Flores, 12", "casa", 365000.0)
    dados.marcar_vendido(sessao, 2, 410000.0)

with dados.abrir() as sessao:
    print("4. lista depois da atualização e da venda:")
    for imovel in dados.listar_imoveis(sessao):
        print("  ", imovel)
    dados.apagar_imovel(sessao, 1)

with dados.abrir() as sessao:
    print("5. restantes depois de apagar o 1:", len(dados.listar_imoveis(sessao)))
