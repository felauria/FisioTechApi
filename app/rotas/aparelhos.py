from fastapi import APIRouter
from pydantic import BaseModel

from app.servicos import aparelhos as servico

router = APIRouter(prefix="/aparelhos", tags=["Aparelhos"])


class Aparelho(BaseModel):
    id: int
    nome: str
    modalidade: str


class ControleAparelho(BaseModel):
    id: int
    controle: str
    funcao: str
    valor: float | None
    unidade: str | None


class DetalheControleAparelho(BaseModel):
    id: int
    controle: str
    valor: float | None
    unidade: str | None
    descricao: str
    fonte: str | None


@router.get(
    "",
    response_model=list[Aparelho],
    summary="Lista os aparelhos",
)
def listar():
    return servico.listar()


@router.get(
    "/{aparelho_id}/controles",
    response_model=list[ControleAparelho],
    summary="Lista os controles de um aparelho",
)
def listar_controles(aparelho_id: int):
    return servico.listar_controles(aparelho_id)


@router.get(
    "/{aparelho_id}/controles/{controle_id}",
    response_model=DetalheControleAparelho,
    summary="Consulta um controle do aparelho",
)
def buscar_controle(aparelho_id: int, controle_id: int):
    return servico.buscar_controle(aparelho_id, controle_id)
