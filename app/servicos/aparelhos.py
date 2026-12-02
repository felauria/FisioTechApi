from app.erros import NaoEncontrado, RegraInvalida
from app.repositorios import aparelhos as repositorio
from app.repositorios import parametros as repositorio_parametros


# ---------- aparelhos ----------

def listar():
    return repositorio.listar()


def buscar(id):
    aparelho = repositorio.buscar(id)
    if aparelho is None:
        raise NaoEncontrado("Aparelho não encontrado.")
    return aparelho


def criar(dados):
    if repositorio.buscar_por_nome(dados.nome):
        raise RegraInvalida("Já existe um aparelho com este nome.")

    id = repositorio.criar(dados.nome, dados.modalidade, dados.manual_url)
    return repositorio.buscar(id)


def atualizar(id, dados):
    buscar(id)

    outro = repositorio.buscar_por_nome(dados.nome)
    if outro and outro["id"] != id:
        raise RegraInvalida("Já existe um aparelho com este nome.")

    repositorio.atualizar(id, dados.nome, dados.modalidade, dados.manual_url)
    return repositorio.buscar(id)


def remover(id):
    buscar(id)
    # os controles pertencem ao aparelho, então saem junto com ele
    repositorio.remover_controles_do_aparelho(id)
    repositorio.remover(id)


# ---------- controles de um aparelho ----------

def listar_controles(aparelho_id):
    buscar(aparelho_id)
    return repositorio.listar_controles(aparelho_id)


def buscar_controle(aparelho_id, controle_id):
    buscar(aparelho_id)
    controle = repositorio.buscar_controle(aparelho_id, controle_id)
    if controle is None:
        raise NaoEncontrado("Controle não encontrado para este aparelho.")
    return controle


def criar_controle(aparelho_id, dados):
    buscar(aparelho_id)

    # todo controle regula um parâmetro que precisa estar cadastrado
    if repositorio_parametros.buscar(dados.parametro_id) is None:
        raise RegraInvalida("Não existe parâmetro com este parametro_id.")

    controle_id = repositorio.criar_controle(
        aparelho_id,
        dados.parametro_id,
        dados.funcao,
        dados.valor,
        dados.descricao,
        dados.ordem,
    )
    return repositorio.buscar_controle(aparelho_id, controle_id)


def remover_controle(aparelho_id, controle_id):
    buscar_controle(aparelho_id, controle_id)
    repositorio.remover_controle(controle_id)
