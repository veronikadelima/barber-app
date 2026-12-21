# Barber App

[Guia de integração do chatbot para a aula](docs/chatbot.md)

Projeto acadêmico de gestão de barbearia com painel administrativo em Next.js, API REST em FastAPI e PostgreSQL.

Após configurar o banco e criar o primeiro administrador, abra o [painel local](http://localhost:3000/login). Cadastre um serviço e configure o expediente antes de criar a primeira reserva. Consulte também o [guia de publicação](docs/publicacao.md).

## Objetivo

Simplificar o gerenciamento de clientes, serviços, horários de funcionamento e agendamentos de uma barbearia, disponibilizando uma API segura e organizada.

## Funcionalidades

- Gerenciamento de usuários administrativos.
- Autenticação e autorização utilizando JWT.
- Gerenciamento de clientes.
- Cadastro, edição e desativação de serviços.
- Configuração dos horários de funcionamento.
- Consulta de disponibilidade de horários.
- Criação e cancelamento de agendamentos.
- Consulta de agendamentos futuros e históricos.
- Prevenção de sobreposição de agendamentos.
- Criação do primeiro administrador por meio de CLI.

## Tecnologias

| Tecnologia | Finalidade |
|---|---|
| Python 3.14 | Linguagem de programação |
| FastAPI | Framework da API REST |
| SQLAlchemy | ORM e persistência |
| Alembic | Migrations do banco de dados |
| PostgreSQL 17 | Banco de dados relacional |
| Pydantic | Validação de dados |
| JWT | Autenticação |
| Argon2 | Hash de senhas |
| Docker | Containerização |
| Docker Compose | Orquestração do ambiente |

## Arquitetura

O projeto utiliza uma arquitetura de monólito modular, organizada por domínios e responsabilidades.

As principais camadas são:

- **Models:** representação das entidades persistidas.
- **Schemas:** validação e serialização dos dados.
- **Repositories:** acesso ao banco de dados.
- **Services:** implementação das regras de negócio.
- **Routers:** exposição dos endpoints da API.

Essa organização favorece a manutenção, a reutilização de código e futuras integrações, incluindo chatbots de atendimento.

## Pré-requisitos

- Git.
- Docker.
- Docker Compose.

Não é necessário instalar Python ou PostgreSQL localmente para executar o projeto utilizando Docker.

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/veronikadelima/barber-app.git
cd barber-app
```

### 2. Configurar as variáveis de ambiente

No Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

No Linux ou Git Bash:

```bash
cp .env.example .env
```

Configure as variáveis no arquivo `.env`.

| Variável | Descrição |
|---|---|
| POSTGRES_USER | Usuário do PostgreSQL |
| POSTGRES_PASSWORD | Senha do PostgreSQL |
| POSTGRES_DB | Nome do banco de dados |
| POSTGRES_HOST | Host do PostgreSQL |
| POSTGRES_PORT | Porta do PostgreSQL |
| SECRET_KEY | Chave secreta para assinatura dos tokens |
| JWT_ALGORITHM | Algoritmo de assinatura JWT |
| ACCESS_TOKEN_EXPIRE_MINUTES | Tempo de expiração do token |
| BUSINESS_TIMEZONE | Fuso horário da barbearia |

Defina uma senha segura para `POSTGRES_PASSWORD` e uma chave secreta aleatória para `SECRET_KEY`.

Nunca versione o arquivo `.env`.

### 3. Inicializar os containers

```bash
docker compose up -d --build
```

Verifique os serviços:

```bash
docker compose ps
```

### 4. Executar as migrations

```bash
docker compose exec backend alembic upgrade head
```

Verifique a revisão atual:

```bash
docker compose exec backend alembic current
```

### 5. Criar o primeiro administrador

```bash
docker compose exec backend python -m app.scripts.create_admin
```

Informe o nome, e-mail, senha e confirmação da senha.

O sistema não possui credenciais administrativas predefinidas.

### 6. Acessar a API

| Recurso | Endereço |
|---|---|
| API | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| Health Check | http://localhost:8000/health |
| OpenAPI | http://localhost:8000/openapi.json |

O prefixo dos endpoints de negócio é `/api/v1`.

## Autenticação

Realize uma requisição ao endpoint:

```http
POST /api/v1/auth/login
```

Informe o e-mail e a senha do administrador cadastrado.

A API retornará um token JWT que deverá ser utilizado nos endpoints protegidos:

```http
Authorization: Bearer <access_token>
```

No Swagger UI, utilize o botão **Authorize** para configurar o token.

## Configuração inicial da barbearia

Após a criação do administrador:

1. Realize a autenticação.
2. Cadastre os serviços oferecidos.
3. Configure os horários de funcionamento.
4. Cadastre os clientes ou utilize o fluxo integrado de agendamento.
5. Consulte a disponibilidade de horários.
6. Realize os agendamentos.

## Comandos úteis

Visualizar os logs do backend:

```bash
docker compose logs -f backend
```

Reiniciar o backend:

```bash
docker compose restart backend
```

Encerrar os containers:

```bash
docker compose down
```

Os dados do PostgreSQL são preservados no volume Docker.

## Documentação complementar

- [Arquitetura](docs/architecture.md)
- [Regras de negócio](docs/business-rules.md)
- [Referência da API](docs/api.md)
- [Testes e validações](docs/testing.md)

## Escopo atual

O sistema foi desenvolvido para atender uma única barbearia, utilizando uma agenda única de atendimento.

O gerenciamento individual de barbeiros, múltiplas unidades, pagamentos, estoque e integrações externas não fazem parte do escopo atual.

## Status do projeto

| Componente | Status |
|---|---|
| Infraestrutura | Implementada |
| Banco de dados | Implementado |
| Autenticação | Implementada |
| Usuários | Implementado |
| Clientes | Implementado |
| Serviços | Implementado |
| Horários de funcionamento | Implementado |
| Agendamentos | Implementado |
| Disponibilidade | Implementada |
| Bootstrap administrativo | Implementado |
| Testes manuais | Realizados |
| Testes automatizados | Fluxo da API do chatbot |
| Frontend | Painel administrativo implementado |
| Integração com chatbot | API pronta para conectar ao bot |

## Desenvolvimento

Projeto acadêmico desenvolvido com foco em boas práticas de engenharia de software, organização arquitetural, segurança e facilidade de manutenção.
