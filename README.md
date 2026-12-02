# FisioTech API

API REST do **FisioTech**, um app de estudo e prática de eletroterapia (TENS, NMES e FES) para estudantes e profissionais de fisioterapia.

Trabalho A3 da UC de **Sistemas Distribuídos**. O app em si (telas e protótipo no Figma) é desenvolvido na UC de Usabilidade; este repositório é o backend.

- [Documento inicial](docs/documento-inicial.md): tema, descrição e escopo
- [Divisão de tarefas](docs/divisao-de-tarefas.md): quem faz o quê e o passo a passo para criar as rotas

## Tecnologias

| Para quê | O que usamos |
|---|---|
| Linguagem | Python |
| Framework | FastAPI |
| Documentação | Swagger, gerado pelo FastAPI em `/docs` |
| Banco de dados | SQLite |

## Como rodar

Precisa de Python 3.10 ou mais novo.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Depois abra <http://localhost:8000/docs> para ver e testar as rotas no Swagger.

O banco é o arquivo `fisiotech.db`, criado sozinho na primeira execução.

## Arquitetura em camadas

A API tem três camadas. Cada pedido desce por elas, e cada camada só conversa com a de baixo:

```
Cliente (app, Swagger)
      │  pedido HTTP com JSON
      ▼
1. rotas/          recebe o pedido e devolve a resposta
      ▼
2. servicos/       aplica as regras do sistema
      ▼
3. repositorios/   lê e grava no banco, com SQL
      ▼
Banco SQLite
```

Cada recurso tem um arquivo com o mesmo nome em cada camada:

```
app/
├── main.py              liga tudo
├── banco.py             conexão e tabelas do banco
├── erros.py             erros 400, 404 e 500
├── rotas/
│   └── instituicoes.py   (e pacientes, aparelhos, parametros, modulos)
├── servicos/
│   └── instituicoes.py   (idem)
└── repositorios/
    └── instituicoes.py   (idem)
```

## Rotas

Todas ficam sob `/api`. Cada recurso tem as mesmas cinco rotas:

| Verbo | Rota | O que faz | Sucesso | Erros |
|---|---|---|---|---|
| GET | `/{recurso}` | lista | 200 | 500 |
| GET | `/{recurso}/{id}` | busca um | 200 | 400, 404, 500 |
| POST | `/{recurso}` | cadastra | 201 | 400, 500 |
| PUT | `/{recurso}/{id}` | atualiza | 200 | 400, 404, 500 |
| DELETE | `/{recurso}/{id}` | remove | 204 | 400, 404, 500 |

| Recurso | Tela do protótipo | Responsável |
|---|---|---|
| `/instituicoes` | S3, perfil de estudante | Felipe |
| `/pacientes` | G2, G3, G4 | Pedro |
| `/aparelhos` | G5, P4 | Daniela |
| `/parametros` | S6, dicionário de parâmetros | Bernardo |
| `/modulos` | S4, S5 | Gabriel |

Além das cinco rotas, cada aparelho tem os seus controles (os botões do painel, cada um ligado a um parâmetro):

| Verbo | Rota | O que faz | Sucesso | Erros |
|---|---|---|---|---|
| GET | `/aparelhos/{aparelho_id}/controles` | lista os controles | 200 | 400, 404, 500 |
| GET | `/aparelhos/{aparelho_id}/controles/{controle_id}` | detalha um controle | 200 | 400, 404, 500 |
| POST | `/aparelhos/{aparelho_id}/controles` | cadastra um controle | 201 | 400, 404, 500 |
| DELETE | `/aparelhos/{aparelho_id}/controles/{controle_id}` | remove um controle | 204 | 400, 404, 500 |

## Códigos de status

| Status | Quando |
|---|---|
| 200 | leitura ou atualização com sucesso |
| 201 | registro criado |
| 204 | registro removido |
| 400 | dados inválidos ou regra do sistema violada |
| 404 | registro não encontrado |
| 500 | erro inesperado no servidor |

Todo erro tem o mesmo formato:

```json
{ "mensagem": "Instituição não encontrada." }
```

## Testes

```bash
pytest
```
