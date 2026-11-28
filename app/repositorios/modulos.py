
from app import banco


# Lista todos os módulos cadastrados
def listar():
    return banco.consultar(
        "SELECT * FROM modulos ORDER BY numero"
    )


# Busca um módulo pelo seu ID
def buscar(id):
    return banco.consultar_um(
        "SELECT * FROM modulos WHERE id = ?",
        (id,)
    )


# Busca um módulo pelo seu número
def buscar_por_numero(numero):
    return banco.consultar_um(
        "SELECT * FROM modulos WHERE numero = ?",
        (numero,)
    )


# Cadastra um novo módulo e devolve seu ID
def criar(numero, titulo, modalidade, resumo):
    return banco.executar(
        """
        INSERT INTO modulos (numero, titulo, modalidade, resumo)
        VALUES (?, ?, ?, ?)
        """,
        (numero, titulo, modalidade, resumo)
    )


# Atualiza os dados de um módulo
def atualizar(id, numero, titulo, modalidade, resumo):
    banco.executar(
        """
        UPDATE modulos
        SET numero = ?, titulo = ?, modalidade = ?, resumo = ?
        WHERE id = ?
        """,
        (numero, titulo, modalidade, resumo, id)
    )


# Remove um módulo pelo ID
def remover(id):
    banco.executar(
        "DELETE FROM modulos WHERE id = ?",
        (id,)
    )
