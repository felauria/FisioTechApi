from app import banco


# ---------- aparelhos ----------

def listar():
    return banco.consultar("SELECT * FROM aparelhos ORDER BY nome")


def buscar(id):
    return banco.consultar_um("SELECT * FROM aparelhos WHERE id = ?", (id,))


def buscar_por_nome(nome):
    return banco.consultar_um("SELECT * FROM aparelhos WHERE nome = ?", (nome,))


def criar(nome, modalidade, manual_url):
    """Devolve o id do aparelho criado."""
    return banco.executar(
        "INSERT INTO aparelhos (nome, modalidade, manual_url) VALUES (?, ?, ?)",
        (nome, modalidade, manual_url),
    )


def atualizar(id, nome, modalidade, manual_url):
    banco.executar(
        "UPDATE aparelhos SET nome = ?, modalidade = ?, manual_url = ? WHERE id = ?",
        (nome, modalidade, manual_url, id),
    )


def remover(id):
    banco.executar("DELETE FROM aparelhos WHERE id = ?", (id,))


# ---------- controles de um aparelho ----------

def listar_controles(aparelho_id):
    return banco.consultar(
        """
        SELECT controles_aparelho.id,
               parametros.nome AS controle,
               controles_aparelho.funcao,
               controles_aparelho.valor_padrao AS valor,
               parametros.unidade_nome AS unidade
        FROM controles_aparelho
        JOIN parametros
          ON parametros.id = controles_aparelho.parametro_id
        WHERE controles_aparelho.aparelho_id = ?
        ORDER BY controles_aparelho.ordem, controles_aparelho.id
        """,
        (aparelho_id,),
    )


def buscar_controle(aparelho_id, controle_id):
    return banco.consultar_um(
        """
        SELECT controles_aparelho.id,
               parametros.nome AS controle,
               controles_aparelho.valor_padrao AS valor,
               parametros.unidade_nome AS unidade,
               controles_aparelho.descricao_texto AS descricao,
               aparelhos.manual_url AS fonte
        FROM controles_aparelho
        JOIN parametros
          ON parametros.id = controles_aparelho.parametro_id
        JOIN aparelhos
          ON aparelhos.id = controles_aparelho.aparelho_id
        WHERE controles_aparelho.aparelho_id = ?
          AND controles_aparelho.id = ?
        """,
        (aparelho_id, controle_id),
    )


def criar_controle(aparelho_id, parametro_id, funcao, valor, descricao, ordem):
    """Devolve o id do controle criado."""
    return banco.executar(
        """
        INSERT INTO controles_aparelho
        (aparelho_id, parametro_id, funcao, valor_padrao, descricao_texto, ordem)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (aparelho_id, parametro_id, funcao, valor, descricao, ordem),
    )


def remover_controle(controle_id):
    banco.executar("DELETE FROM controles_aparelho WHERE id = ?", (controle_id,))


def remover_controles_do_aparelho(aparelho_id):
    banco.executar(
        "DELETE FROM controles_aparelho WHERE aparelho_id = ?",
        (aparelho_id,),
    )
