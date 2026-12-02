import logging

from fastapi import FastAPI #estamos usando esse framework para criar a API
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse

# neste arquivo usamos o FastAPI para documentar os erros da API
# e para transformar exceções(erros) em respostas HTTP.


class NaoEncontrado(Exception):
    """O registro pedido não existe. Vira 404."""


class RegraInvalida(Exception):
    """Os dados quebram uma regra do sistema. Vira 400."""


def _resposta(status, mensagem):
    return JSONResponse(status_code=status, content={"mensagem": mensagem})


def configurar_erros(app: FastAPI):
    @app.exception_handler(NaoEncontrado)
    async def nao_encontrado(_, erro):
        return _resposta(404, str(erro))

    @app.exception_handler(RegraInvalida)
    async def regra_invalida(_, erro):
        return _resposta(400, str(erro))

    @app.exception_handler(RequestValidationError)
    async def dados_invalidos(_, erro):
        # Validação automática: campo faltando, tipo errado, texto curto demais...
        detalhes = "; ".join(f"{e['loc'][-1]}: {e['msg']}" for e in erro.errors())
        return _resposta(400, f"Dados inválidos. {detalhes}")

    @app.exception_handler(OverflowError)
    async def numero_grande_demais(_, erro):
        # O banco não guarda números inteiros com mais de 19 dígitos.
        return _resposta(400, "Dados inválidos. Número grande demais.")

    @app.exception_handler(Exception)
    async def erro_interno(_, erro):
        # O detalhe vai para o log do servidor, nunca para o cliente.
        logging.getLogger("fisiotech").exception("Erro inesperado", exc_info=erro)
        return _resposta(500, "Erro interno do servidor. Tente novamente mais tarde.")

    app.openapi = lambda: _swagger(app)

# esse swagger é o que aparece na tela de documentação da API
# ele é gerado automaticamente pelo FastAPI mas podemos personalizar
def _swagger(app: FastAPI):
    """Documenta os erros de cada rota no Swagger, sem ninguém precisar escrever."""
    if app.openapi_schema:
        return app.openapi_schema

    schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )
    schema["components"]["schemas"] = {
        nome: definicao
        for nome, definicao in schema["components"]["schemas"].items()
        if nome not in ("HTTPValidationError", "ValidationError")
    }
    schema["components"]["schemas"]["Erro"] = {
        "type": "object",
        "properties": {"mensagem": {"type": "string"}},
        "required": ["mensagem"],
    }

    def erro(descricao):
        return {
            "description": descricao,
            "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Erro"}}},
        }

    for caminho, operacoes in schema["paths"].items():
        for operacao in operacoes.values():
            respostas = operacao["responses"]
            respostas.pop("422", None)  # o FastAPI promete 422, mas esta API responde 400
            tem_id = "{" in caminho
            if tem_id or "requestBody" in operacao:
                respostas["400"] = erro("Dados inválidos ou regra do sistema violada")
            if tem_id:
                respostas["404"] = erro("Registro não encontrado")
            respostas["500"] = erro("Erro interno do servidor")

    app.openapi_schema = schema
    return schema
