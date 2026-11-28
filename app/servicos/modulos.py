
from app.erros import NaoEncontrado, RegraInvalida
from app.repositorios import modulos as repositorio


# Lista todos os módulos
def listar():
    return repositorio.listar()


# Busca um módulo pelo ID
def buscar(id):
    modulo = repositorio.buscar(id)

    if modulo is None:
        raise NaoEncontrado("Módulo não encontrado.")

    return modulo


# Cadastra um novo módulo
def criar(dados):
    if repositorio.buscar_por_numero(dados.numero):
        raise RegraInvalida("Já existe um módulo com este número.")

    id = repositorio.criar(
        dados.numero,
        dados.titulo,
        dados.modalidade,
        dados.resumo
    )

    return repositorio.buscar(id)


# Atualiza um módulo existente
def atualizar(id, dados):
    buscar(id)

    outro = repositorio.buscar_por_numero(dados.numero)

    if outro and outro["id"] != id:
        raise RegraInvalida("Já existe um módulo com este número.")

    repositorio.atualizar(
        id,
        dados.numero,
        dados.titulo,
        dados.modalidade,
        dados.resumo
    )

    return repositorio.buscar(id)


# Remove um módulo
def remover(id):
    buscar(id)
    repositorio.remover(id)
