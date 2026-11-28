
"""Testes das rotas de /modulos.

Rodar: pytest
"""

from app.repositorios import modulos as repositorio

URL = "/api/modulos"

MODULO = {
    "numero": 1,
    "titulo": "Introdução ao TENS",
    "modalidade": "TENS",
    "resumo": "Primeiro módulo de estudo sobre eletroterapia.",
}


def test_post_cria_e_devolve_201(client):
    resposta = client.post(URL, json=MODULO)

    assert resposta.status_code == 201
    assert resposta.json() == {"id": 1, **MODULO}


def test_get_lista_devolve_200(client):
    client.post(URL, json=MODULO)

    resposta = client.get(URL)

    assert resposta.status_code == 200
    assert resposta.json() == [{"id": 1, **MODULO}]


def test_get_por_id_devolve_200(client):
    criado = client.post(URL, json=MODULO).json()

    resposta = client.get(f"{URL}/{criado['id']}")

    assert resposta.status_code == 200
    assert resposta.json() == criado


def test_put_atualiza_e_devolve_200(client):
    criado = client.post(URL, json=MODULO).json()

    dados = {
        **MODULO,
        "titulo": "Introdução ao TENS e eletroterapia",
        "resumo": "Módulo atualizado para estudos.",
    }

    resposta = client.put(
        f"{URL}/{criado['id']}", json=dados
    )

    assert resposta.status_code == 200
    assert resposta.json() == {"id": criado["id"], **dados}

    consulta = client.get(f"{URL}/{criado['id']}")
    assert consulta.json() == {"id": criado["id"], **dados}


def test_delete_remove_e_devolve_204(client):
    criado = client.post(URL, json=MODULO).json()

    resposta = client.delete(f"{URL}/{criado['id']}")

    assert resposta.status_code == 204
    assert resposta.content == b""
    assert client.get(f"{URL}/{criado['id']}").status_code == 404


def test_id_que_nao_existe_devolve_404(client):
    for resposta in (
        client.get(f"{URL}/999"),
        client.put(f"{URL}/999", json=MODULO),
        client.delete(f"{URL}/999"),
    ):
        assert resposta.status_code == 404
        assert resposta.json() == {
            "mensagem": "Módulo não encontrado."
        }


def test_dados_invalidos_devolvem_400(client):
    dados = MODULO.copy()
    del dados["titulo"]

    resposta = client.post(URL, json=dados)

    assert resposta.status_code == 400
    assert "titulo" in resposta.json()["mensagem"]


def test_modalidade_invalida_devolve_400(client):
    dados = {
        **MODULO,
        "modalidade": "ABC",
    }

    resposta = client.post(URL, json=dados)

    assert resposta.status_code == 400
    assert "modalidade" in resposta.json()["mensagem"]
    assert client.get(URL).json() == []


def test_numero_duplicado_devolve_400(client):
    client.post(URL, json=MODULO)

    dados = {
        **MODULO,
        "titulo": "Outro módulo",
    }

    resposta = client.post(URL, json=dados)

    assert resposta.status_code == 400
    assert resposta.json() == {
        "mensagem": "Já existe um módulo com este número."
    }


def test_numero_duplicado_no_put_devolve_400(client):
    primeiro = client.post(URL, json=MODULO).json()

    segundo_dados = {
        **MODULO,
        "numero": 2,
        "titulo": "Estudo de NMES",
        "modalidade": "NMES",
    }

    segundo = client.post(URL, json=segundo_dados).json()

    dados = {
        **segundo_dados,
        "numero": 1,
    }

    resposta = client.put(
        f"{URL}/{segundo['id']}", json=dados
    )

    assert resposta.status_code == 400
    assert resposta.json() == {
        "mensagem": "Já existe um módulo com este número."
    }

    consulta = client.get(f"{URL}/{segundo['id']}")
    assert consulta.json() == segundo


def test_erro_inesperado_devolve_500(client, monkeypatch):
    def quebrar():
        raise RuntimeError("Erro interno de teste")

    monkeypatch.setattr(repositorio, "listar", quebrar)

    resposta = client.get(URL)

    assert resposta.status_code == 500
    assert resposta.json() == {
        "mensagem": "Erro interno do servidor. Tente novamente mais tarde."
    }
