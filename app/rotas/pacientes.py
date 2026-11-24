# criar as classes PacienteEntrada e Paciente e as 5 rotas abaixo,
# GET     /pacientes         lista      responde 200
# GET     /pacientes/{id}    busca um   responde 200 (ou 404)
# POST    /pacientes         cadastra   responde 201 (ou 400)
# PUT     /pacientes/{id}    atualiza   responde 200 (ou 400, 404)
# DELETE  /pacientes/{id}    remove     responde 204 (ou 404)

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.servicos import pacientes as servico

router = APIRouter(prefix="/pacientes", tags=["Pacientes"])
