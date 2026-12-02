"""Testes das rotas de /aparelhos e dos controles de cada aparelho.

Rodar: pytest
"""

from app.repositorios import aparelhos as repositorio

URL = "/api/aparelhos"
URL_PARAMETROS = "/api/parametros"

NEURODYN = {
    "nome": "Neurodyn Portable TENS",
    "modalidade": "TENS",
    "manual_url": "https://exemplo.com/manual.pdf",
}
FREQUENCIA = {
    "nome": "Frequência",
    "simbolo": "Hz",
    "unidade_nome": "hertz",
    "descricao": "Frequência dos pulsos elétricos",
    "faixa_min": 1.0,
    "faixa_max": 100.0,
}


def controle_de(parametro_id):
    return {
        "parametro_id": parametro_id,
        "funcao": "Ajusta a frequência dos pulsos",
        "valor": 80.0,
        "descricao": "Botão giratório à esquerda do painel",
        "ordem": 1,
    }


# ---------- aparelhos ----------

def test_post_cria_e_devolve_201(client):
    resposta = client.post(URL, json=NEURODYN)

    assert resposta.status_code == 201
    assert resposta.json() == {"id": 1, **NEURODYN}


def test_get_lista_devolve_200(client):
    client.post(URL, json=NEURODYN)
    client.post(URL, json={"nome": "Dualpex 071", "modalidade": "FES"})

    resposta = client.get(URL)

    assert resposta.status_code == 200
    assert [a["nome"] for a in resposta.json()] == ["Dualpex 071", NEURODYN["nome"]]


def test_get_por_id_devolve_200(client):
    criado = client.post(URL, json=NEURODYN).json()

    resposta = client.get(f"{URL}/{criado['id']}")

    assert resposta.status_code == 200
    assert resposta.json() == criado


def test_put_atualiza_e_devolve_200(client):
    criado = client.post(URL, json=NEURODYN).json()
    dados = {"nome": "Neurodyn II", "modalidade": "NMES", "manual_url": None}

    resposta = client.put(f"{URL}/{criado['id']}", json=dados)

    assert resposta.status_code == 200
    assert resposta.json() == {"id": criado["id"], **dados}
    assert client.get(f"{URL}/{criado['id']}").json()["modalidade"] == "NMES"


def test_delete_remove_e_devolve_204(client):
    criado = client.post(URL, json=NEURODYN).json()

    assert client.delete(f"{URL}/{criado['id']}").status_code == 204
    assert client.get(f"{URL}/{criado['id']}").status_code == 404


def test_id_que_nao_existe_devolve_404(client):
    for resposta in (
        client.get(f"{URL}/999"),
        client.put(f"{URL}/999", json=NEURODYN),
        client.delete(f"{URL}/999"),
        client.get(f"{URL}/999/controles"),
    ):
        assert resposta.status_code == 404
        assert resposta.json() == {"mensagem": "Aparelho não encontrado."}


def test_modalidade_invalida_devolve_400(client):
    resposta = client.post(URL, json={**NEURODYN, "modalidade": "LASER"})

    assert resposta.status_code == 400
    assert "modalidade" in resposta.json()["mensagem"]


def test_nome_repetido_devolve_400(client):
    client.post(URL, json=NEURODYN)
    outro = client.post(URL, json={"nome": "Dualpex 071", "modalidade": "FES"}).json()

    no_post = client.post(URL, json=NEURODYN)
    no_put = client.put(f"{URL}/{outro['id']}", json=NEURODYN)

    for resposta in (no_post, no_put):
        assert resposta.status_code == 400
        assert resposta.json() == {"mensagem": "Já existe um aparelho com este nome."}


def test_put_pode_manter_o_proprio_nome(client):
    criado = client.post(URL, json=NEURODYN).json()

    resposta = client.put(f"{URL}/{criado['id']}", json={**NEURODYN, "modalidade": "FES"})

    assert resposta.status_code == 200


def test_erro_inesperado_devolve_500_sem_vazar_detalhes(client, monkeypatch):
    def quebrar():
        raise RuntimeError("senha do banco: 1234")

    monkeypatch.setattr(repositorio, "listar", quebrar)

    resposta = client.get(URL)

    assert resposta.status_code == 500
    assert "1234" not in resposta.text


# ---------- controles de um aparelho ----------

def test_controle_e_criado_listado_e_consultado(client):
    aparelho = client.post(URL, json=NEURODYN).json()
    parametro = client.post(URL_PARAMETROS, json=FREQUENCIA).json()
    controles = f"{URL}/{aparelho['id']}/controles"

    criado = client.post(controles, json=controle_de(parametro["id"]))

    assert criado.status_code == 201
    assert criado.json() == {
        "id": 1,
        "controle": "Frequência",
        "valor": 80.0,
        "unidade": "hertz",
        "descricao": "Botão giratório à esquerda do painel",
        "fonte": NEURODYN["manual_url"],
    }
    assert client.get(controles).json() == [
        {
            "id": 1,
            "controle": "Frequência",
            "funcao": "Ajusta a frequência dos pulsos",
            "valor": 80.0,
            "unidade": "hertz",
        }
    ]
    assert client.get(f"{controles}/1").json() == criado.json()


def test_controle_com_parametro_que_nao_existe_devolve_400(client):
    aparelho = client.post(URL, json=NEURODYN).json()

    resposta = client.post(f"{URL}/{aparelho['id']}/controles", json=controle_de(999))

    assert resposta.status_code == 400
    assert resposta.json() == {"mensagem": "Não existe parâmetro com este parametro_id."}


def test_controle_que_nao_existe_devolve_404(client):
    aparelho = client.post(URL, json=NEURODYN).json()
    controle = f"{URL}/{aparelho['id']}/controles/999"

    for resposta in (client.get(controle), client.delete(controle)):
        assert resposta.status_code == 404
        assert resposta.json() == {
            "mensagem": "Controle não encontrado para este aparelho."
        }


def test_delete_do_controle_devolve_204(client):
    aparelho = client.post(URL, json=NEURODYN).json()
    parametro = client.post(URL_PARAMETROS, json=FREQUENCIA).json()
    controles = f"{URL}/{aparelho['id']}/controles"
    client.post(controles, json=controle_de(parametro["id"]))

    assert client.delete(f"{controles}/1").status_code == 204
    assert client.get(controles).json() == []


def test_parametro_usado_por_um_controle_nao_pode_ser_removido(client):
    aparelho = client.post(URL, json=NEURODYN).json()
    parametro = client.post(URL_PARAMETROS, json=FREQUENCIA).json()
    client.post(f"{URL}/{aparelho['id']}/controles", json=controle_de(parametro["id"]))

    resposta = client.delete(f"{URL_PARAMETROS}/{parametro['id']}")

    assert resposta.status_code == 400
    assert resposta.json() == {
        "mensagem": "Este parâmetro é usado por um aparelho e não pode ser removido."
    }
    assert client.get(f"{URL_PARAMETROS}/{parametro['id']}").status_code == 200


def test_remover_o_aparelho_remove_os_controles_e_libera_o_parametro(client):
    aparelho = client.post(URL, json=NEURODYN).json()
    parametro = client.post(URL_PARAMETROS, json=FREQUENCIA).json()
    client.post(f"{URL}/{aparelho['id']}/controles", json=controle_de(parametro["id"]))

    assert client.delete(f"{URL}/{aparelho['id']}").status_code == 204
    assert client.delete(f"{URL_PARAMETROS}/{parametro['id']}").status_code == 204
