"""Fixtures que todos os testes do M9 podem pedir pelo nome (as mesmas do M8).

O pytest lê este arquivo sozinho: não é preciso importá-lo. Um teste que tem um parâmetro
chamado banco_falso, banco ou cliente recebe o que a fixture de mesmo nome devolve.
"""

import shutil
import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from secretaria import acesso_orm as dados
from secretaria.api.app import app
from testes.dubles import BancoFalso

# Os arquivos SQL do banco da escola, na pasta M4 do repositório.
DADOS_M4 = Path(__file__).parent.parent / "M4" / "dados"


# Aula 11: o acesso a dados trocado por um dublê.
@pytest.fixture
def banco_falso(monkeypatch: pytest.MonkeyPatch) -> BancoFalso:
    """Troca as funções do acesso a dados pelas do BancoFalso, só durante o teste."""
    falso = BancoFalso()
    monkeypatch.setattr(dados, "abrir", falso.abrir)
    monkeypatch.setattr(dados, "buscar_aluno", falso.buscar_aluno)
    monkeypatch.setattr(dados, "buscar_turma", falso.buscar_turma)
    monkeypatch.setattr(dados, "buscar_matricula", falso.buscar_matricula)
    monkeypatch.setattr(dados, "contar_matriculas", falso.contar_matriculas)
    monkeypatch.setattr(dados, "gravar_nota", falso.gravar_nota)
    monkeypatch.setattr(dados, "inserir_matricula", falso.inserir_matricula)
    monkeypatch.setattr(dados, "apagar_matricula", falso.apagar_matricula)
    return falso


# Aula 12: um banco de verdade, novo em cada teste.
@pytest.fixture(scope="session")
def banco_modelo(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Cria o escola.db uma vez por execução, a partir dos arquivos SQL do M4."""
    caminho = tmp_path_factory.mktemp("modelo") / "escola.db"
    esquema = (DADOS_M4 / "escola_esquema.sql").read_text(encoding="utf-8")
    carga = (DADOS_M4 / "escola_dados.sql").read_text(encoding="utf-8")
    con = sqlite3.connect(caminho)
    con.executescript(esquema)
    con.executescript(carga)
    con.close()
    return caminho


@pytest.fixture
def banco(banco_modelo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Uma cópia do banco modelo só para este teste; DATABASE_URL aponta para ela."""
    caminho = tmp_path / "escola.db"
    shutil.copy(banco_modelo, caminho)
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{caminho}")
    return caminho


@pytest.fixture
def cliente(banco: Path) -> TestClient:
    """Um cliente HTTP que fala com a API sem servidor, usando o banco de teste."""
    return TestClient(app)
