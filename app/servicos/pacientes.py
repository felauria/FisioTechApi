
from app.erros import NaoEncontrado, RegraInvalida
from app.repositorios import pacientes as repositorio


def listar():
    return repositorio.listar()


def buscar(id):
    paciente = repositorio.buscar(id)
    if paciente is None:
        raise NaoEncontrado("Paciente não encontrado.")
    return paciente


def criar(dados):
    if repositorio.buscar_por_cpf(dados.cpf):
        raise RegraInvalida("Já existe um paciente com este CPF.")

    id = repositorio.criar(
        dados.nome,
        dados.cpf,
        dados.data_nascimento,
        dados.telefone
    )
    return repositorio.buscar(id)


def atualizar(id, dados):
    buscar(id)

    outro = repositorio.buscar_por_cpf(dados.cpf)
    if outro and outro["id"] != id:
        raise RegraInvalida("Já existe um paciente com este CPF.")

    repositorio.atualizar(
        id,
        dados.nome,
        dados.cpf,
        dados.data_nascimento,
        dados.telefone
    )
    return repositorio.buscar(id)


def remover(id):
    buscar(id)
    repositorio.remover(id)
