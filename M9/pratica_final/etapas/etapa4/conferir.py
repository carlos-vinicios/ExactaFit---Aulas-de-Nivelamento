"""Conferência da Etapa 4: as regras no manager, sem banco.

Rode de dentro da pasta pratica_final:   python -m etapas.etapa4.conferir
"""

from imobiliaria import managers
from imobiliaria.dominio import Imovel
from imobiliaria.erros import RegraDeNegocioError

disponivel = Imovel(1, "Rua das Flores, 10", "casa", 350000.0, False, None)
vendido = Imovel(2, "Av. Brasil, 200, ap 31", "apartamento", 420000.0, True, 410000.0)

managers.conferir_venda(disponivel)
managers.conferir_remocao(disponivel)
print("1. imóvel disponível: venda e remoção permitidas")

for conferir in [managers.conferir_venda, managers.conferir_remocao]:
    try:
        conferir(vendido)
    except RegraDeNegocioError as erro:
        print(f"2. {conferir.__name__} do vendido:", erro.codigo, "|", erro)
