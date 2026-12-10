"""Configuração dos logs da secretaria (Aula 14).

Cada módulo cria o seu logger com logging.getLogger(__name__); esta função decide, uma vez só,
para onde as mensagens vão (o terminal) e em que formato.
"""

import logging

FORMATO = "%(asctime)s %(levelname)s %(name)s: %(message)s"


def configurar(nivel: int = logging.INFO) -> None:
    """Manda os logs para o terminal, a partir do nível escolhido."""
    logging.basicConfig(level=nivel, format=FORMATO)
