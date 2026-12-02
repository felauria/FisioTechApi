from app import banco


def listar():
    return banco.consultar(
        """
        SELECT id, nome, modalidade
        FROM aparelhos
        ORDER BY nome
        """
    )


def buscar(id):
    return banco.consultar_um(
        "SELECT id, nome, modalidade FROM aparelhos WHERE id = ?",
        (id,),
    )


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
