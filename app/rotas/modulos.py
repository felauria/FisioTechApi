
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.servicos import modulos as servico


router = APIRouter(prefix="/modulos", tags=["Módulos"])


# Estrutura dos dados recebidos pela API
class ModuloEntrada(BaseModel):
    numero: int = Field(gt=0, examples=[1])

    titulo: str = Field(
        min_length=2,
        max_length=120,
        examples=["Introdução ao TENS"]
    )

    modalidade: Literal["TENS", "NMES", "FES"]

    resumo: str | None = Field(
        default=None,
        max_length=500
    )


# Estrutura dos dados devolvidos pela API
class Modulo(ModuloEntrada):
    id: int


@router.get(
    "",
    response_model=list[Modulo],
    summary="Lista os módulos"
)
def listar():
    return servico.listar()


@router.get(
    "/{id}",
    response_model=Modulo,
    summary="Busca um módulo pelo ID"
)
def buscar(id: int):
    return servico.buscar(id)


@router.post(
    "",
    response_model=Modulo,
    status_code=201,
    summary="Cadastra um módulo"
)
def criar(dados: ModuloEntrada):
    return servico.criar(dados)


@router.put(
    "/{id}",
    response_model=Modulo,
    summary="Atualiza um módulo"
)
def atualizar(id: int, dados: ModuloEntrada):
    return servico.atualizar(id, dados)


@router.delete(
    "/{id}",
    status_code=204,
    summary="Remove um módulo"
)
def remover(id: int):
    servico.remover(id)
