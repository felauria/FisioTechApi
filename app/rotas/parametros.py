# criar as classes ParametroEntrada e Parametro e as 5 rotas abaixo
# GET     /parametros         lista      responde 200
# GET     /parametros/{id}    busca um   responde 200 (ou 404)
# POST    /parametros         cadastra   responde 201 (ou 400)
# PUT     /parametros/{id}    atualiza   responde 200 (ou 400, 404)
# DELETE  /parametros/{id}    remove     responde 204 (ou 404)

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.servicos import parametros as servico

router = APIRouter(prefix="/parametros", tags=["Parâmetros"])
