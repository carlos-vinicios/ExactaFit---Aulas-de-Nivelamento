"""Aula 11: dublês de teste no serviço de lançamento de nota.

O serviço abre o banco; aqui, o acesso a dados é trocado por dublês (monkeypatch).
"""

from unittest.mock import ANY, Mock

import pytest

from secretaria import acesso_orm as dados
from secretaria.erros import NaoEncontradoError, RegraDeNegocioError
from secretaria.servicos import notas
from testes import fabricas
from testes.dubles import BancoFalso


def test_aluno_inexistente_com_stub(monkeypatch: pytest.MonkeyPatch) -> None:
    """Stub: uma função que só devolve uma resposta pronta."""
    monkeypatch.setattr(dados, "abrir", BancoFalso().abrir)
    monkeypatch.setattr(dados, "buscar_aluno", lambda con, matricula: None)

    with pytest.raises(NaoEncontradoError, match="aluno 1999999 não encontrado"):
        notas.lancar_nota("1999999", "CC201", "2026.2", 8.0)


def test_grava_a_nota_arredondada(banco_falso: BancoFalso) -> None:
    """Fake e espião: o BancoFalso responde às buscas e anota o que foi gravado."""
    m = fabricas.matricula()
    banco_falso.guardar(m)

    linha = notas.lancar_nota("2025001", "CC201", "2026.2", 8.46)

    assert banco_falso.notas_gravadas == [(2025001, 1, 8.5)]
    assert linha.matricula.nota == 8.5


def test_semestre_encerrado_nao_grava(banco_falso: BancoFalso) -> None:
    m = fabricas.matricula(semestre="2026.1")
    banco_falso.guardar(m)

    with pytest.raises(RegraDeNegocioError, match="encerrado"):
        notas.lancar_nota("2025001", "CC201", "2026.1", 8.0)

    assert banco_falso.notas_gravadas == []


def test_grava_com_mock(
    banco_falso: BancoFalso, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Mock: o unittest.mock anota as chamadas sem precisar de uma classe nossa."""
    m = fabricas.matricula()
    banco_falso.guardar(m)
    gravar = Mock()
    monkeypatch.setattr(dados, "gravar_nota", gravar)

    notas.lancar_nota("2025001", "CC201", "2026.2", 7.0)

    gravar.assert_called_once_with(ANY, 2025001, 1, 7.0)
