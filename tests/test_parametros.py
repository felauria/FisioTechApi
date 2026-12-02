
"""Testes das rotas de /parametros.

Rodar: pytest
"""

from app.repositorios import parametros as repositorio

URL = "/api/parametros"

PARAMETRO = {
    "nome": "Frequência",
    "simbolo": "Hz",
    "unidade_nome": "hertz",
    "descricao": "Frequência dos pulsos elétricos",
    "faixa_min": 1.0,
    "faixa_max": 100.0,
}


def test_post_cria_e_devolve_201(client):
    resposta = client.post(URL, json=PARAMETRO)

    assert resposta.status_code == 201
    assert resposta.json() == {"id": 1, **PARAMETRO}


def test_get_lista_devolve_200(client):
    client.post(URL, json=PARAMETRO)

    resposta = client.get(URL)

    assert resposta.status_code == 200
    assert resposta.json() == [{"id": 1, **PARAMETRO}]


def test_get_por_id_devolve_200(client):
    criado = client.post(URL, json=PARAMETRO).json()

    resposta = client.get(f"{URL}/{criado['id']}")

    assert resposta.status_code == 200
    assert resposta.json() == criado


def test_put_atualiza_e_devolve_200(client):
    criado = client.post(URL, json=PARAMETRO).json()

    dados = {**PARAMETRO, "faixa_max": 150.0}

    resposta = client.put(
        f"{URL}/{criado['id']}", json=dados
    )

    assert resposta.status_code == 200
    assert resposta.json() == {"id": criado["id"], **dados}

    consulta = client.get(f"{URL}/{criado['id']}")
    assert consulta.json()["faixa_max"] == 150.0


def test_delete_remove_e_devolve_204(client):
    criado = client.post(URL, json=PARAMETRO).json()

    resposta = client.delete(f"{URL}/{criado['id']}")

    assert resposta.status_code == 204
    assert resposta.content == b""
    assert client.get(f"{URL}/{criado['id']}").status_code == 404


def test_id_que_nao_existe_devolve_404(client):
    for resposta in (
        client.get(f"{URL}/999"),
        client.put(f"{URL}/999", json=PARAMETRO),
        client.delete(f"{URL}/999"),
    ):
        assert resposta.status_code == 404
        assert resposta.json() == {
            "mensagem": "Parâmetro não encontrado."
        }


def test_dados_invalidos_devolvem_400(client):
    dados = PARAMETRO.copy()
    del dados["descricao"]

    resposta = client.post(URL, json=dados)

    assert resposta.status_code == 400
    assert "descricao" in resposta.json()["mensagem"]


def test_faixa_invalida_no_post_devolve_400(client):
    dados = {
        **PARAMETRO,
        "faixa_min": 100.0,
        "faixa_max": 10.0,
    }

    resposta = client.post(URL, json=dados)

    assert resposta.status_code == 400
    assert resposta.json() == {
        "mensagem": "A faixa mínima não pode ser maior que a faixa máxima."
    }
    assert client.get(URL).json() == []


def test_faixa_invalida_no_put_devolve_400(client):
    criado = client.post(URL, json=PARAMETRO).json()

    dados = {
        **PARAMETRO,
        "faixa_min": 100.0,
        "faixa_max": 10.0,
    }

    resposta = client.put(
        f"{URL}/{criado['id']}", json=dados
    )

    assert resposta.status_code == 400

    consulta = client.get(f"{URL}/{criado['id']}")
    assert consulta.json() == criado


def test_erro_inesperado_devolve_500_sem_vazar_detalhes(
    client, monkeypatch
):
    def quebrar():
        raise RuntimeError("Informação interna: 1234")

    monkeypatch.setattr(repositorio, "listar", quebrar)

    resposta = client.get(URL)

    assert resposta.status_code == 500
    assert "1234" not in resposta.text
