# criar as funções listar, buscar, criar, atualizar e remover

from app import banco


def listar():
    return banco.consultar("SELECT * FROM pacientes ORDER BY nome")


def buscar(id):
    return banco.consultar_um("SELECT * FROM pacientes WHERE id = ?", (id,))


def buscar_por_cpf(cpf):
    return banco.consultar_um("SELECT * FROM pacientes WHERE cpf = ?", (cpf,))


def criar(nome, cpf, data_nascimento, telefone):
    return banco.executar(
        "INSERT INTO pacientes (nome, cpf, data_nascimento, telefone) VALUES (?, ?, ?, ?)",
        (nome, cpf, data_nascimento, telefone),
    )


def atualizar(id, nome, cpf, data_nascimento, telefone):
    banco.executar(
        "UPDATE pacientes SET nome = ?, cpf = ?, data_nascimento = ?, telefone = ? WHERE id = ?",
        (nome, cpf, data_nascimento, telefone, id),
    )


def remover(id):
    banco.executar("DELETE FROM pacientes WHERE id = ?", (id,))

