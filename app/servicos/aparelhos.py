from app.erros import NaoEncontrado
from app.repositorios import aparelhos as repositorio


def listar():
    return repositorio.listar()


def buscar(id):
    aparelho = repositorio.buscar(id)
    if aparelho is None:
        raise NaoEncontrado("Aparelho não encontrado.")
    return aparelho


def listar_controles(aparelho_id):
    buscar(aparelho_id)
    return repositorio.listar_controles(aparelho_id)


def buscar_controle(aparelho_id, controle_id):
    buscar(aparelho_id)
    controle = repositorio.buscar_controle(aparelho_id, controle_id)
    if controle is None:
        raise NaoEncontrado("Controle não encontrado para este aparelho.")
    return controle
