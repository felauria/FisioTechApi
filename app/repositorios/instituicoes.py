from app import banco

# nos aqruivos de repositório, a gente escreve funções em SQL

def listar():
    return banco.consultar("SELECT * FROM instituicoes ORDER BY nome")


def buscar(id):
    return banco.consultar_um("SELECT * FROM instituicoes WHERE id = ?", (id,))


def buscar_por_nome(nome):
    return banco.consultar_um("SELECT * FROM instituicoes WHERE nome = ?", (nome,))


def criar(nome, sigla):
    """Devolve o id da instituição criada."""
    return banco.executar(
        "INSERT INTO instituicoes (nome, sigla) VALUES (?, ?)",
        (nome, sigla),
    )


def atualizar(id, nome, sigla):
    banco.executar(
        "UPDATE instituicoes SET nome = ?, sigla = ? WHERE id = ?",
        (nome, sigla, id),
    )


def remover(id):
    banco.executar("DELETE FROM instituicoes WHERE id = ?", (id,))
