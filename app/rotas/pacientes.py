# criar as classes PacienteEntrada e Paciente e as 5 rotas abaixo,
# GET     /pacientes         lista      responde 200
# GET     /pacientes/{id}    busca um   responde 200 (ou 404)
# POST    /pacientes         cadastra   responde 201 (ou 400)
# PUT     /pacientes/{id}    atualiza   responde 200 (ou 400, 404)
# DELETE  /pacientes/{id}    remove     responde 204 (ou 404)

from datetime import date

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.servicos import pacientes as servico

router = APIRouter(prefix="/pacientes", tags=["Pacientes"])


class PacienteEntrada(BaseModel):
    nome: str = Field(min_length=2, max_length=120, examples=["João da Silva"])
    cpf: str = Field(min_length=11, max_length=14, examples=["123.456.789-00"])
    data_nascimento: date = Field(examples=["2000-01-15"])
    telefone: str | None = Field(default=None, max_length=20, examples=["31999999999"])


class Paciente(PacienteEntrada):
    id: int


@router.get("", response_model=list[Paciente], summary="Lista os pacientes")
def listar():
    return servico.listar()


@router.get("/{id}", response_model=Paciente, summary="Busca um paciente pelo id")
def buscar(id: int):
    return servico.buscar(id)


@router.post("", response_model=Paciente, status_code=201, summary="Cadastra um paciente")
def criar(dados: PacienteEntrada):
    return servico.criar(dados)


@router.put("/{id}", response_model=Paciente, summary="Atualiza um paciente")
def atualizar(id: int, dados: PacienteEntrada):
    return servico.atualizar(id, dados)


@router.delete("/{id}", status_code=204, summary="Remove um paciente")
def remover(id: int):
    servico.remover(id)
