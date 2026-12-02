"""Testes das rotas de /pacientes.

Rodar: pytest
"""

from datetime import date, timedelta

from app.repositorios import pacientes as repositorio

URL = "/api/pacientes"
JOAO = {
    "nome": "João da Silva",
    "cpf": "123.456.789-00",
    "data_nascimento": "2000-01-15",
    "telefone": "31999999999",
}
MARIA = {"nome": "Maria Souza", "cpf": "987.654.321-00", "data_nascimento": "1990-05-01"}


def test_post_cria_e_devolve_201(client):
    resposta = client.post(URL, json=JOAO)

    assert resposta.status_code == 201
    assert resposta.json() == {"id": 1, **JOAO}


def test_post_sem_telefone_devolve_201(client):
    resposta = client.post(URL, json=MARIA)

    assert resposta.status_code == 201
    assert resposta.json() == {"id": 1, **MARIA, "telefone": None}


def test_get_lista_devolve_200_em_ordem_de_nome(client):
    client.post(URL, json=MARIA)
    client.post(URL, json=JOAO)

    resposta = client.get(URL)

    assert resposta.status_code == 200
    assert [p["nome"] for p in resposta.json()] == ["João da Silva", "Maria Souza"]


def test_get_por_id_devolve_200(client):
    criado = client.post(URL, json=JOAO).json()

    resposta = client.get(f"{URL}/{criado['id']}")

    assert resposta.status_code == 200
    assert resposta.json() == criado


def test_put_atualiza_e_devolve_200(client):
    criado = client.post(URL, json=JOAO).json()
    dados = {**JOAO, "telefone": "31888888888"}

    resposta = client.put(f"{URL}/{criado['id']}", json=dados)

    assert resposta.status_code == 200
    assert resposta.json() == {"id": criado["id"], **dados}
    assert client.get(f"{URL}/{criado['id']}").json()["telefone"] == "31888888888"


def test_delete_remove_e_devolve_204(client):
    criado = client.post(URL, json=JOAO).json()

    assert client.delete(f"{URL}/{criado['id']}").status_code == 204
    assert client.get(f"{URL}/{criado['id']}").status_code == 404


def test_id_que_nao_existe_devolve_404(client):
    for resposta in (
        client.get(f"{URL}/999"),
        client.put(f"{URL}/999", json=JOAO),
        client.delete(f"{URL}/999"),
    ):
        assert resposta.status_code == 404
        assert resposta.json() == {"mensagem": "Paciente não encontrado."}


def test_dados_invalidos_devolvem_400(client):
    resposta = client.post(URL, json={"nome": "João da Silva"})

    assert resposta.status_code == 400
    assert "cpf" in resposta.json()["mensagem"]


def test_data_de_nascimento_futura_devolve_400(client):
    amanha = (date.today() + timedelta(days=1)).isoformat()
    criado = client.post(URL, json=JOAO).json()

    no_post = client.post(URL, json={**MARIA, "data_nascimento": amanha})
    no_put = client.put(f"{URL}/{criado['id']}", json={**JOAO, "data_nascimento": amanha})

    for resposta in (no_post, no_put):
        assert resposta.status_code == 400
        assert resposta.json() == {
            "mensagem": "A data de nascimento não pode ser uma data futura."
        }


def test_cpf_repetido_devolve_400(client):
    client.post(URL, json=JOAO)
    maria = client.post(URL, json=MARIA).json()

    no_post = client.post(URL, json={**MARIA, "cpf": JOAO["cpf"]})
    no_put = client.put(f"{URL}/{maria['id']}", json={**MARIA, "cpf": JOAO["cpf"]})

    for resposta in (no_post, no_put):
        assert resposta.status_code == 400
        assert resposta.json() == {"mensagem": "Já existe um paciente com este CPF."}


def test_put_pode_manter_o_proprio_cpf(client):
    criado = client.post(URL, json=JOAO).json()

    resposta = client.put(f"{URL}/{criado['id']}", json={**JOAO, "nome": "João Silva"})

    assert resposta.status_code == 200


def test_erro_inesperado_devolve_500_sem_vazar_detalhes(client, monkeypatch):
    def quebrar():
        raise RuntimeError("senha do banco: 1234")

    monkeypatch.setattr(repositorio, "listar", quebrar)

    resposta = client.get(URL)

    assert resposta.status_code == 500
    assert "1234" not in resposta.text
