"""Configuração dos testes: cada teste roda com um banco vazio, em um arquivo temporário."""

import pytest
from fastapi.testclient import TestClient

from app import banco
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(banco, "ARQUIVO", str(tmp_path / "teste.db"))
    banco.criar_tabelas()
    # raise_server_exceptions=False: deixa a API responder 500, como faria de verdade.
    return TestClient(app, raise_server_exceptions=False)
