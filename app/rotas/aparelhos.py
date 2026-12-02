from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.servicos import aparelhos as servico

router = APIRouter(prefix="/aparelhos", tags=["Aparelhos"])


# Estrutura dos dados que a API recebe para cadastrar ou atualizar um aparelho
class AparelhoEntrada(BaseModel):
    nome: str = Field(min_length=2, max_length=120, examples=["Neurodyn Portable TENS"])
    modalidade: Literal["TENS", "NMES", "FES"] = Field(examples=["TENS"])
    manual_url: str | None = Field(  # opcional
        default=None,
        max_length=300,
        examples=["https://exemplo.com/manual.pdf"],
    )


# O JSON que a API devolve: os mesmos campos da classe de cima mais o id
class Aparelho(AparelhoEntrada):
    id: int


# Estrutura dos dados que a API recebe para cadastrar um controle do aparelho
class ControleEntrada(BaseModel):
    parametro_id: int = Field(examples=[1])  # qual parâmetro o controle regula
    funcao: str = Field(min_length=2, max_length=200, examples=["Ajusta a frequência dos pulsos"])
    valor: float | None = Field(default=None, allow_inf_nan=False, examples=[80.0])  # opcional
    descricao: str = Field(min_length=2, max_length=500, examples=["Botão giratório à esquerda do painel"])
    ordem: int = Field(ge=1, examples=[1])  # posição do controle na lista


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


# ---------- aparelhos ----------

@router.get("", response_model=list[Aparelho], summary="Lista os aparelhos")
def listar():
    return servico.listar()


@router.get("/{id}", response_model=Aparelho, summary="Busca um aparelho pelo id")
def buscar(id: int):
    return servico.buscar(id)


@router.post("", response_model=Aparelho, status_code=201, summary="Cadastra um aparelho")
def criar(dados: AparelhoEntrada):
    return servico.criar(dados)


@router.put("/{id}", response_model=Aparelho, summary="Atualiza um aparelho")
def atualizar(id: int, dados: AparelhoEntrada):
    return servico.atualizar(id, dados)


@router.delete("/{id}", status_code=204, summary="Remove um aparelho e os controles dele")
def remover(id: int):
    servico.remover(id)


# ---------- controles de um aparelho ----------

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


@router.post(
    "/{aparelho_id}/controles",
    response_model=DetalheControleAparelho,
    status_code=201,
    summary="Cadastra um controle no aparelho",
)
def criar_controle(aparelho_id: int, dados: ControleEntrada):
    return servico.criar_controle(aparelho_id, dados)


@router.delete(
    "/{aparelho_id}/controles/{controle_id}",
    status_code=204,
    summary="Remove um controle do aparelho",
)
def remover_controle(aparelho_id: int, controle_id: int):
    servico.remover_controle(aparelho_id, controle_id)
