# criar as classes ParametroEntrada e Parametro e as 5 rotas abaixo
# GET     /parametros         lista      responde 200
# GET     /parametros/{id}    busca um   responde 200 (ou 404)
# POST    /parametros         cadastra   responde 201 (ou 400)
# PUT     /parametros/{id}    atualiza   responde 200 (ou 400, 404)
# DELETE  /parametros/{id}    remove     responde 204 (ou 404)


from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.servicos import parametros as servico


# Router responsável pelas rotas de parâmetros.
router = APIRouter(prefix="/parametros", tags=["Parâmetros"])


# Estrutura dos dados recebidos pela API.
class ParametroEntrada(BaseModel):
    nome: str = Field(
        min_length=2,
        max_length=120,
        examples=["Frequência"]
    )

    simbolo: str = Field(
        min_length=1,
        max_length=20,
        examples=["Hz"]
    )

    # nome da unidade por extenso (opcional), mostrado nos controles dos aparelhos
    unidade_nome: str | None = Field(
        default=None,
        max_length=40,
        examples=["hertz"]
    )

    descricao: str = Field(
        min_length=2,
        max_length=500,
        examples=["Frequência dos pulsos elétricos"]
    )

    faixa_min: float = Field(
        allow_inf_nan=False,
        examples=[1.0]
    )

    faixa_max: float = Field(
        allow_inf_nan=False,
        examples=[100.0]
    )


# Estrutura dos dados devolvidos pela API.
class Parametro(ParametroEntrada):
    id: int


# GET para listar todos os parâmetros.
@router.get(
    "",
    response_model=list[Parametro],
    summary="Lista os parâmetros"
)
def listar():
    return servico.listar()


# GET para buscar um parâmetro pelo ID.
@router.get(
    "/{id}",
    response_model=Parametro,
    summary="Busca um parâmetro pelo id"
)
def buscar(id: int):
    return servico.buscar(id)


# POST para cadastrar um parâmetro.
@router.post(
    "",
    response_model=Parametro,
    status_code=201,
    summary="Cadastra um parâmetro"
)
def criar(dados: ParametroEntrada):
    return servico.criar(dados)


# PUT para atualizar um parâmetro.
@router.put(
    "/{id}",
    response_model=Parametro,
    summary="Atualiza um parâmetro"
)
def atualizar(id: int, dados: ParametroEntrada):
    return servico.atualizar(id, dados)


# DELETE para remover um parâmetro.
@router.delete(
    "/{id}",
    status_code=204,
    summary="Remove um parâmetro"
)
def remover(id: int):
    servico.remover(id)
