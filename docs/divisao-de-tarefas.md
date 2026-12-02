# Divisão de tarefas

Cada integrante é dono de **um recurso** e cria as **cinco rotas** dele. Assim todo mundo faz os quatro verbos (GET, POST, PUT, DELETE).

| Integrante | Recurso | Sua branch |
|---|---|---|
| Felipe (líder) | estrutura do projeto + `instituicoes` (exemplo pronto) + revisão | `main` |
| Pedro | `pacientes` | `feature/pacientes` |
| Daniela | `aparelhos` | `feature/aparelhos` |
| Bernardo | `parametros` | `feature/parametros` |
| Gabriel | `modulos` | `feature/modulos` |

## Você só mexe em 3 arquivos

Cada recurso tem três arquivos com o mesmo nome, um em cada camada. Os seus já existem, com um `TODO` no topo dizendo o que escrever:

| Camada | Seu arquivo | O que ela faz |
|---|---|---|
| 3. Repositório | `app/repositorios/<recurso>.py` | lê e grava no banco, com SQL |
| 2. Serviço | `app/servicos/<recurso>.py` | aplica a regra do sistema |
| 1. Rotas | `app/rotas/<recurso>.py` | recebe o pedido e devolve a resposta |

O resto já está pronto: a tabela do seu recurso existe em `app/banco.py` e as suas rotas já estão ligadas em `app/main.py`. Como cada um mexe só nos próprios arquivos, o trabalho de um não atrapalha o do outro.

## Passo a passo

O recurso `instituicoes` está pronto e é o seu molde. Faça nesta ordem, do banco até a rota:

1. **Repositório.** Abra `app/repositorios/instituicoes.py`, copie as funções para o seu arquivo e troque o nome da tabela e os campos.
2. **Serviço.** Abra `app/servicos/instituicoes.py`, copie as funções para o seu arquivo e troque a regra pela do seu recurso.
3. **Rotas.** Abra `app/rotas/instituicoes.py`, copie as duas classes e as cinco rotas para o seu arquivo e troque os campos e os textos.
4. **Teste no Swagger.** Suba a API, abra <http://localhost:8000/docs> e experimente cada rota no botão "Try it out".

## O que cada recurso tem

### Pedro: `pacientes` (telas G2, G3, G4)

| Campo | Tipo | Regra |
|---|---|---|
| `nome` | texto | obrigatório, de 2 a 120 caracteres |
| `cpf` | texto | obrigatório, de 11 a 14 caracteres |
| `data_nascimento` | data | obrigatório |
| `telefone` | texto | opcional |

Regras do sistema (400): a data de nascimento não pode ser uma data futura, e não pode haver dois pacientes com o mesmo CPF.

### Daniela: `aparelhos` (telas G5, P4)

| Campo | Tipo | Regra |
|---|---|---|
| `nome` | texto | obrigatório, de 2 a 120 caracteres |
| `modalidade` | texto | obrigatório: `TENS`, `NMES` ou `FES` |
| `manual_url` | texto | opcional |

Regra do sistema (400): não pode haver dois aparelhos com o mesmo nome.

Cada aparelho tem também os seus **controles** (os botões do painel), em quatro rotas a mais:

| Verbo | Rota | Responde |
|---|---|---|
| GET | `/api/aparelhos/{aparelho_id}/controles` | 200 com a lista de controles |
| GET | `/api/aparelhos/{aparelho_id}/controles/{controle_id}` | 200 com o controle, ou 404 |
| POST | `/api/aparelhos/{aparelho_id}/controles` | 201 com o controle criado, ou 400, ou 404 |
| DELETE | `/api/aparelhos/{aparelho_id}/controles/{controle_id}` | 204 sem conteúdo, ou 404 |

| Campo do controle | Tipo | Regra |
|---|---|---|
| `parametro_id` | número inteiro | obrigatório: o id de um parâmetro já cadastrado |
| `funcao` | texto | obrigatório, ex.: "Ajusta a frequência dos pulsos" |
| `valor` | número | opcional: o valor padrão do controle |
| `descricao` | texto | obrigatório |
| `ordem` | número inteiro | obrigatório, a partir de 1 |

Regra do sistema (400): o `parametro_id` precisa ser de um parâmetro que existe. Remover um aparelho remove também os controles dele.

### Bernardo: `parametros` (tela S6)

| Campo | Tipo | Regra |
|---|---|---|
| `nome` | texto | obrigatório, ex.: "Frequência" |
| `simbolo` | texto | obrigatório, ex.: "Hz" |
| `unidade_nome` | texto | opcional, ex.: "hertz" |
| `descricao` | texto | obrigatório |
| `faixa_min` | número | obrigatório |
| `faixa_max` | número | obrigatório |

Regras do sistema (400): `faixa_min` não pode ser maior que `faixa_max`, e um parâmetro usado por um controle de aparelho não pode ser removido.

### Gabriel: `modulos` (telas S4, S5)

| Campo | Tipo | Regra |
|---|---|---|
| `numero` | número inteiro | obrigatório (1, 2, 3...) |
| `titulo` | texto | obrigatório, ex.: "Alívio da dor" |
| `modalidade` | texto | obrigatório: `TENS`, `NMES` ou `FES` |
| `resumo` | texto | opcional |

Regra do sistema (400): não pode haver dois módulos com o mesmo número.

## As cinco rotas

| Verbo | Rota | Responde |
|---|---|---|
| GET | `/api/<recurso>` | 200 com a lista |
| GET | `/api/<recurso>/{id}` | 200 com o registro, ou 404 se não existir |
| POST | `/api/<recurso>` | 201 com o registro criado, ou 400 |
| PUT | `/api/<recurso>/{id}` | 200 com o registro atualizado, ou 400, ou 404 |
| DELETE | `/api/<recurso>/{id}` | 204 sem conteúdo, ou 404 |

## Como enviar o seu trabalho

Antes de começar, crie a sua branch:

```bash
git checkout main
git pull
git checkout -b feature/pacientes
```

Quando terminar, envie:

```bash
git add .
git commit -m "Adiciona as rotas de pacientes"
git push -u origin feature/pacientes
```

Depois abra um pull request no GitHub e marque o Felipe como revisor.

## Antes de enviar, confira

- [ ] As cinco rotas aparecem no Swagger
- [ ] POST responde 201, GET e PUT respondem 200, DELETE responde 204
- [ ] Um id que não existe responde 404 no GET, no PUT e no DELETE
- [ ] Quebrar a regra do seu recurso responde 400
- [ ] O que você cadastrou continua lá depois de parar e subir a API de novo
- [ ] Você só alterou os seus três arquivos
