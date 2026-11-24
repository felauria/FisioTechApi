# criar as classes AparelhoEntrada e Aparelho e as 5 rotas abaixo
# GET     /aparelhos         lista      responde 200
# GET     /aparelhos/{id}    busca um   responde 200 (ou 404)
# POST    /aparelhos         cadastra   responde 201 (ou 400)
# PUT     /aparelhos/{id}    atualiza   responde 200 (ou 400, 404)
# DELETE  /aparelhos/{id}    remove     responde 204 (ou 404)

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.servicos import aparelhos as servico

router = APIRouter(prefix="/aparelhos", tags=["Aparelhos"])
