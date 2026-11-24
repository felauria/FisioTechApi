from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.servicos import instituicoes as servico

# criar o router para as rotas de `/instituicoes`
router = APIRouter(prefix="/instituicoes", tags=["Instituições"])


# Classe da estrutura de dados que a API recebe: nome e sigla da instituição
class InstituicaoEntrada(BaseModel):
    nome: str = Field(min_length=2, max_length=120, examples=["Universidade Federal de Minas Gerais"])
    sigla: str | None = Field(default=None, max_length=20, examples=["UFMG"])  # opcional


# O JSON que a API devolve: os mesmos campos da classe de cima mais o id
class Instituicao(InstituicaoEntrada):
    id: int


# aqui embaixo estão as rotas da API
# o fluxo é: rota -> serviço -> repositório -> banco

# rota GET para listar todas as instituições
@router.get("", response_model=list[Instituicao], summary="Lista as instituições")
def listar():
    return servico.listar()

# rota GET para buscar uma instituição pelo id
@router.get("/{id}", response_model=Instituicao, summary="Busca uma instituição pelo id")
def buscar(id: int):
    return servico.buscar(id)

# rota POST para criar uma instituição
@router.post("", response_model=Instituicao, status_code=201, summary="Cadastra uma instituição")
def criar(dados: InstituicaoEntrada):
    return servico.criar(dados)

# rota PUT para atualizar uma instituição
@router.put("/{id}", response_model=Instituicao, summary="Atualiza uma instituição")
def atualizar(id: int, dados: InstituicaoEntrada):
    return servico.atualizar(id, dados)

# rota DELETE para remover uma instituição
@router.delete("/{id}", status_code=204, summary="Remove uma instituição")
def remover(id: int):
    servico.remover(id)
