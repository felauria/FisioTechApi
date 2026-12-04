# FisioTech API

API REST do **FisioTech**, um app de estudo e prática de eletroterapia (TENS, NMES e FES) para estudantes e profissionais de fisioterapia.

Trabalho A3 da UC de **Sistemas Distribuídos**. O app em si (telas e protótipo no Figma) é desenvolvido na UC de Usabilidade; este repositório é o backend.

- [Documento inicial](docs/documento-inicial.md): tema, descrição, escopo e equipe
- [Artigo (PDF)](https://drive.google.com/file/d/1drJr8b6Ecl4-MApcYaXIGh2VnJ35uF7L/view?usp=sharing)
- [Vídeo de demonstração](https://drive.google.com/file/d/1iY7kPnqEB6SpPxd5ZOTKHhR4PufbSeuU/view?usp=sharing)
- Swagger: <http://localhost:8000/docs>, com a API rodando (veja [Como rodar](#como-rodar))

## Equipe

Em ordem alfabética:

- Bernardo Luiz Vieira Gomes
- Daniela Elaine da Silva de Oliveira
- Felipe Lauria Fialho
- Gabriel Ramos da Silva
- Pedro Freitas Rufino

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
| DELETE | `/{recurso}/{id}` | remove | 204 (em `/instituicoes`, 200 com mensagem) | 400, 404, 500 |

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
| 200 | leitura ou atualização com sucesso; também a remoção de instituição, que devolve `{ "mensagem": "Instituição deletada com sucesso." }` |
| 201 | registro criado |
| 204 | registro removido, sem conteúdo na resposta |
| 400 | dados inválidos ou regra do sistema violada |
| 404 | registro não encontrado |
| 500 | erro inesperado no servidor |

Todo erro tem o mesmo formato:

```json
{ "mensagem": "Instituição não encontrada." }
```

## Forma de integração

Qualquer cliente que fale HTTP consome a API: o app, o Swagger, o Postman, o `curl` ou outro sistema.

- **Endereço base:** `http://localhost:8000/api`
- **Formato:** os dados vão e voltam em JSON. Nos pedidos com corpo (POST e PUT), envie o cabeçalho `Content-Type: application/json`.
- **Resposta:** o cliente decide o que fazer pelo código de status. Nos erros, a mensagem para mostrar ao usuário vem no campo `mensagem`.
- **Contrato:** o Swagger, em `/docs`, mostra os campos de cada recurso, quais são obrigatórios e os retornos possíveis de cada rota. O mesmo contrato, em formato OpenAPI, fica em `/openapi.json`.

Exemplo: cadastrar uma instituição.

```bash
curl -X POST http://localhost:8000/api/instituicoes \
  -H "Content-Type: application/json" \
  -d '{"nome": "Centro Universitário de Belo Horizonte", "sigla": "UniBH"}'
```

Resposta `201`:

```json
{ "nome": "Centro Universitário de Belo Horizonte", "sigla": "UniBH", "id": 1 }
```

Buscando um id que não existe (`GET /api/instituicoes/99`), a resposta é `404`:

```json
{ "mensagem": "Instituição não encontrada." }
```

## Testes

```bash
pytest
```
