"""Testes das rotas de /instituicoes.

Rodar: pytest
"""

from app.repositorios import instituicoes as repositorio

URL = "/api/instituicoes"
UFMG = {"nome": "Universidade Federal de Minas Gerais", "sigla": "UFMG"}


def test_post_cria_e_devolve_201(client):
    resposta = client.post(URL, json=UFMG)

    assert resposta.status_code == 201
    assert resposta.json() == {"id": 1, **UFMG}


def test_get_lista_devolve_200(client):
    client.post(URL, json=UFMG)
    client.post(URL, json={"nome": "PUC Minas"})

    resposta = client.get(URL)

    assert resposta.status_code == 200
    assert [i["nome"] for i in resposta.json()] == ["PUC Minas", UFMG["nome"]]


def test_get_por_id_devolve_200(client):
    criada = client.post(URL, json=UFMG).json()

    resposta = client.get(f"{URL}/{criada['id']}")

    assert resposta.status_code == 200
    assert resposta.json()["sigla"] == "UFMG"


def test_put_atualiza_e_devolve_200(client):
    criada = client.post(URL, json=UFMG).json()

    resposta = client.put(f"{URL}/{criada['id']}", json={"nome": "UFMG"})

    assert resposta.status_code == 200
    assert resposta.json() == {"id": criada["id"], "nome": "UFMG", "sigla": None}
    assert client.get(f"{URL}/{criada['id']}").json()["nome"] == "UFMG"


def test_put_pode_manter_o_proprio_nome(client):
    criada = client.post(URL, json=UFMG).json()

    resposta = client.put(f"{URL}/{criada['id']}", json={**UFMG, "sigla": "UFMG-BH"})

    assert resposta.status_code == 200


def test_delete_remove_e_devolve_200_com_mensagem(client):
    criada = client.post(URL, json=UFMG).json()

    resposta = client.delete(f"{URL}/{criada['id']}")

    assert resposta.status_code == 200
    assert resposta.json() == {"mensagem": "Instituição deletada com sucesso."}
    assert client.get(f"{URL}/{criada['id']}").status_code == 404


def test_id_que_nao_existe_devolve_404(client):
    for resposta in (
        client.get(f"{URL}/999"),
        client.put(f"{URL}/999", json=UFMG),
        client.delete(f"{URL}/999"),
    ):
        assert resposta.status_code == 404
        assert resposta.json() == {"mensagem": "Instituição não encontrada."}


def test_dados_invalidos_devolvem_400(client):
    resposta = client.post(URL, json={"nome": ""})

    assert resposta.status_code == 400
    assert "nome" in resposta.json()["mensagem"]


def test_id_grande_demais_devolve_400(client):
    resposta = client.get(f"{URL}/99999999999999999999999")

    assert resposta.status_code == 400
    assert resposta.json() == {"mensagem": "Dados inválidos. Número grande demais."}


def test_nome_repetido_devolve_400(client):
    client.post(URL, json=UFMG)
    outra = client.post(URL, json={"nome": "PUC Minas"}).json()

    assert client.post(URL, json=UFMG).status_code == 400
    assert client.put(f"{URL}/{outra['id']}", json=UFMG).status_code == 400


def test_erro_inesperado_devolve_500_sem_vazar_detalhes(client, monkeypatch):
    def quebrar():
        raise RuntimeError("senha do banco: 1234")

    monkeypatch.setattr(repositorio, "listar", quebrar)

    resposta = client.get(URL)

    assert resposta.status_code == 500
    assert "1234" not in resposta.text
