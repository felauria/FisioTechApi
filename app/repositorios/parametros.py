
from app import banco

# Funções responsáveis pelas operações SQL.


def listar():
    return banco.consultar(
        "SELECT * FROM parametros ORDER BY nome"
    )


def buscar(id):
    return banco.consultar_um(
        "SELECT * FROM parametros WHERE id = ?",
        (id,),
    )


def criar(nome, simbolo, descricao, faixa_min, faixa_max):
    """Devolve o id do parâmetro criado."""
    return banco.executar(
        """
        INSERT INTO parametros
        (nome, simbolo, descricao, faixa_min, faixa_max)
        VALUES (?, ?, ?, ?, ?)
        """,
        (nome, simbolo, descricao, faixa_min, faixa_max),
    )


def atualizar(id, nome, simbolo, descricao, faixa_min, faixa_max):
    banco.executar(
        """
        UPDATE parametros
        SET nome = ?, simbolo = ?, descricao = ?,
            faixa_min = ?, faixa_max = ?
        WHERE id = ?
        """,
        (nome, simbolo, descricao, faixa_min, faixa_max, id),
    )


def remover(id):
    banco.executar(
        "DELETE FROM parametros WHERE id = ?",
        (id,),
    )
