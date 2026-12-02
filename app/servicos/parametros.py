
from app.erros import NaoEncontrado, RegraInvalida
from app.repositorios import parametros as repositorio


# O GET de listar chama esta função.
def listar():
    return repositorio.listar()


# O GET de buscar chama esta função.
def buscar(id):
    parametro = repositorio.buscar(id)

    if parametro is None:
        raise NaoEncontrado("Parâmetro não encontrado.")

    return parametro


# Validação das regras de negócio.
def validar_faixa(dados):
    if dados.faixa_min > dados.faixa_max:
        raise RegraInvalida(
            "A faixa mínima não pode ser maior que a faixa máxima."
        )


# O POST de criar chama esta função.
def criar(dados):
    validar_faixa(dados)

    id = repositorio.criar(
        dados.nome,
        dados.simbolo,
        dados.unidade_nome,
        dados.descricao,
        dados.faixa_min,
        dados.faixa_max,
    )

    return repositorio.buscar(id)


# O PUT de atualizar chama esta função.
def atualizar(id, dados):
    buscar(id)
    validar_faixa(dados)

    repositorio.atualizar(
        id,
        dados.nome,
        dados.simbolo,
        dados.unidade_nome,
        dados.descricao,
        dados.faixa_min,
        dados.faixa_max,
    )

    return repositorio.buscar(id)


# O DELETE de remover chama esta função.
def remover(id):
    buscar(id)

    # um parâmetro usado por um aparelho não pode sumir
    if repositorio.em_uso(id):
        raise RegraInvalida(
            "Este parâmetro é usado por um aparelho e não pode ser removido."
        )

    repositorio.remover(id)
