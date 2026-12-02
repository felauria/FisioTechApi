# FisioTech API: documento inicial

**UC:** Sistemas Distribuídos (A3)
**Repositório:** FisioTechApi

## Equipe

| Nome | RA | Responsabilidade |
|---|---|---|
| Felipe Lauria Fialho (líder) | 1261945833 | Esqueleto da API, Instituições (exemplo de referência), revisão e integração |
| Pedro Freitas Rufino | 1242022027 | Pacientes |
| Daniela Elaine da Silva de Oliveira | 1252211622222 | Aparelhos |
| Bernardo Luiz Vieira Gomes | 1252211623081 | Parâmetros |
| Gabriel Ramos da Silva | 1252211621112 | Módulos |

## Tema

Uma API REST para o **FisioTech**, o app que a turma da UC de Usabilidade está projetando: uma ferramenta de estudo e prática de eletroterapia para estudantes e profissionais de fisioterapia.

## Descrição

A eletroterapia usa corrente elétrica para aliviar dor e recuperar movimento. As três modalidades tratadas pelo app são TENS, NMES e FES. Para aplicar qualquer uma delas, é preciso acertar três parâmetros no aparelho: frequência (Hz), largura de pulso (µs) e intensidade (mA). Errar a unidade ou o valor é um erro comum de quem está aprendendo.

O FisioTech atende dois perfis:

- **Estudante**: estuda as modalidades em módulos, consulta um dicionário de parâmetros e pratica em um simulador.
- **Profissional**: cadastra pacientes, registra as sessões de atendimento e acompanha a evolução.

O protótipo no Figma tem 44 telas em 4 fluxos, um para cada persona: Sininho (estudante), Capitão Gancho (profissional), Peter Pan (estudante cego, que usa leitor de tela) e Wendy (professora revisora).

A partir dessas telas foi desenhada a API completa, com 27 tabelas e 55 rotas.

## Escopo deste trabalho

A API completa não cabe no prazo da A3, então a equipe implementa um recorte: cinco recursos, cada um com as operações de listar, buscar, cadastrar, atualizar e remover. Os aparelhos têm ainda quatro rotas para os seus controles. São 29 rotas no total.

| Recurso | Para que serve no app | Tela do protótipo |
|---|---|---|
| Instituições | lista de instituições no cadastro do estudante | S3 |
| Pacientes | cadastro e busca de pacientes do profissional | G2, G3, G4 |
| Aparelhos | aparelhos de eletroterapia usados nas sessões e os controles de cada um | G5, P4 |
| Parâmetros | dicionário de parâmetros (Hz, µs, mA) | S6 |
| Módulos | módulos de estudo (TENS, FES) | S4, S5 |

O recorte cobre os dois perfis do app: módulos e parâmetros atendem o estudante, pacientes e aparelhos atendem o profissional.

Ficam fora do recorte: login e verificação em duas etapas, simulador, consulta à IA, revisão editorial, sessões de atendimento e relatórios.

## Como o trabalho atende ao roteiro

| Requisito do roteiro | Como é atendido |
|---|---|
| API para o projeto da UC de Usabilidade | API do FisioTech, derivada das telas do Figma |
| Múltiplas camadas, com Flask ou FastAPI | FastAPI, com três camadas: rotas, serviços e repositórios |
| Ao menos uma rota GET, PUT, POST e DELETE | cada um dos cinco recursos tem os quatro verbos |
| Documentação com Swagger | Swagger UI gerado pelo FastAPI em `/docs` |
| Códigos de status HTTP (200, 400, 404, 500) | 200, 201, 204, 400, 404 e 500, com um formato único de erro |
| Dados em um banco de dados | SQLite |

## Arquitetura

```
rotas/  ->  servicos/  ->  repositorios/  ->  SQLite
 HTTP       regras do      acesso ao
            sistema        banco (SQL)
```

Cada camada só conversa com a seguinte. A rota não acessa o banco e o serviço não conhece HTTP: quando uma regra é violada, o serviço lança um erro da aplicação, e um tratador central o converte no código de status correto.

## Organização da equipe

Cada integrante é dono de um recurso e implementa as três camadas dele, em uma branch própria, a partir de um exemplo de referência já pronto (Instituições). A entrega de cada um entra na `main` por pull request revisado. Os detalhes estão em [divisao-de-tarefas.md](divisao-de-tarefas.md).
