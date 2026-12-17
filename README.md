# Barber App API

API REST para gerenciamento de barbearia, desenvolvida
como projeto acadêmico.

## Objetivo

Gerenciar clientes, barbeiros, serviços, horários de
atendimento e agendamentos.

## Tecnologias

- Python 3.14
- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL 17
- Pydantic
- Docker
- Docker Compose

## Arquitetura

API REST modular, orientada a objetos e preparada para
futuras integrações, incluindo chatbots de atendimento.

## Executando o projeto

1. Crie o arquivo .env com base no .env.example.
2. Configure as variáveis de ambiente.
3. Execute:

    docker compose up -d --build

## Documentação da API

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Health Check: http://localhost:8000/health

## Status

Em desenvolvimento.