from app.erros import NaoEncontrado, RegraInvalida
from app.repositorios import instituicoes as repositorio

# o GET de listar chama esta funcao
def listar():
    return repositorio.listar()

# o GET de buscar chama esta funcao
def buscar(id):
    instituicao = repositorio.buscar(id)
    if instituicao is None:
        raise NaoEncontrado("Instituição não encontrada.")
    return instituicao

# o POST de criar chama esta funcao
def criar(dados):
    if repositorio.buscar_por_nome(dados.nome):
        raise RegraInvalida("Já existe uma instituição com este nome.")

    id = repositorio.criar(dados.nome, dados.sigla)
    return repositorio.buscar(id)

# o PUT de atualizar chama esta funcao
def atualizar(id, dados):
    buscar(id)

    outra = repositorio.buscar_por_nome(dados.nome)
    if outra and outra["id"] != id:
        raise RegraInvalida("Já existe uma instituição com este nome.")

    repositorio.atualizar(id, dados.nome, dados.sigla)
    return repositorio.buscar(id)

# o DELETE de remover chama esta funcao
def remover(id):
    buscar(id)
    repositorio.remover(id)
