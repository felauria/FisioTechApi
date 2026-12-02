"""
FisioTech API.

Para rodar a API: uvicorn app.main:app --reload
Documentação (Swagger): http://localhost:8000/docs
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app import banco
from app.erros import configurar_erros
from app.rotas import aparelhos, instituicoes, modulos, pacientes, parametros

# Essa funçao é chamada quando a API inicia (quando roda o comando la de cima)
@asynccontextmanager
async def ao_iniciar(_):
    banco.criar_tabelas() # Ela cria o banco e as tabelas, caso não existam
    yield

# Aqui a gente cria a API
app = FastAPI(
    title="FisioTech API",
    version="1.0.0",
    description=(
        "API do FisioTech. "
        "Trabalho A3 de Sistemas Distribuídos."
    ),
    lifespan=ao_iniciar,
)

configurar_erros(app)

# aqui a gente registra as rotas da API
# deixei a pasta de rotas ja criada para cada recurso
# nessa funçao eu faço um for para cada arquivo na pasta de rotas
for recurso in (
    instituicoes,
    pacientes,
    aparelhos,
    parametros,
    modulos
):
    app.include_router(recurso.router, prefix="/api")

@app.get("/", include_in_schema=False)
def raiz():
    return RedirectResponse("/docs")
