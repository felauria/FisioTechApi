# criar as classes ModuloEntrada e Modulo e as 5 rotas abaixo,
# GET     /modulos         lista      responde 200
# GET     /modulos/{id}    busca um   responde 200 (ou 404)
# POST    /modulos         cadastra   responde 201 (ou 400)
# PUT     /modulos/{id}    atualiza   responde 200 (ou 400, 404)
# DELETE  /modulos/{id}    remove     responde 204 (ou 404)

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.servicos import modulos as servico

router = APIRouter(prefix="/modulos", tags=["Módulos"])
