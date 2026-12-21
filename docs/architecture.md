# Arquitetura — Barber App

## 1. Visão geral

O Barber App utiliza uma arquitetura de monólito modular, orientada a objetos, com separação de responsabilidades e organização por domínios de negócio.

A aplicação disponibiliza uma API REST desenvolvida com FastAPI, utilizando SQLAlchemy para persistência e PostgreSQL como banco de dados relacional.

### 1.1. Princípios arquiteturais

- Separation of Concerns (SoC).
- Single Responsibility Principle (SRP).
- Don't Repeat Yourself (DRY).
- Keep It Simple (KISS).
- You Aren't Gonna Need It (YAGNI).
- Injeção de dependências.
- Reutilização de componentes.
- Centralização das regras de negócio.

## 2. Arquitetura geral

```text
Consumidores da API
        |
        v
    FastAPI
        |
        v
      Routers
        |
        v
     Services
        |
        v
   Repositories
        |
        v
    SQLAlchemy
        |
        v
    PostgreSQL
```

Os consumidores da API não acessam diretamente o banco de dados. Todas as operações de negócio são intermediadas pela aplicação.

## 3. Estrutura do backend

```text
backend/
├── app/
│   ├── catalog/
│   │   └── services/
│   ├── core/
│   │   ├── config.py
│   │   ├── exceptions.py
│   │   ├── exception_handlers.py
│   │   └── security.py
│   ├── database/
│   │   ├── base.py
│   │   ├── engine.py
│   │   └── session.py
│   ├── identity/
│   │   ├── auth/
│   │   ├── customers/
│   │   └── users/
│   ├── scheduling/
│   │   ├── appointments/
│   │   ├── availability/
│   │   └── business_hours/
│   ├── scripts/
│   │   └── create_admin.py
│   ├── shared/
│   │   └── mixins/
│   │       ├── soft_delete.py
│   │       ├── timestamp.py
│   │       └── uuid.py
│   └── main.py
├── Dockerfile
└── requirements.txt
```

Os arquivos `__init__.py`, diretórios de cache e arquivos auxiliares foram omitidos para simplificar a representação.

## 4. Domínios de negócio

### 4.1. Identity

Responsável pela identidade, autenticação e gerenciamento de usuários e clientes.

| Módulo | Responsabilidade |
|---|---|
| auth | Autenticação e identificação do usuário autenticado |
| users | Gerenciamento de usuários administrativos |
| customers | Gerenciamento dos clientes da barbearia |

Usuários administrativos e clientes são entidades distintas.

Os clientes não possuem credenciais de autenticação no escopo atual.

### 4.2. Catalog

Responsável pelo catálogo de serviços oferecidos pela barbearia.

| Módulo | Responsabilidade |
|---|---|
| services | Cadastro, consulta, atualização e controle de ativação dos serviços |

### 4.3. Scheduling

Responsável pelo gerenciamento da agenda de atendimento.

| Módulo | Responsabilidade |
|---|---|
| appointments | Criação, consulta e cancelamento de agendamentos |
| availability | Cálculo dos horários disponíveis |
| business_hours | Configuração dos períodos de funcionamento |

O sistema utiliza uma agenda única, permitindo apenas um atendimento simultâneo.

## 5. Organização dos módulos

Os módulos que possuem entidades persistidas seguem a seguinte estrutura:

```text
module/
├── dependencies.py
├── model.py
├── repository.py
├── router.py
├── schema.py
├── service.py
└── __init__.py
```

### 5.1. Model

Representa as entidades persistidas no banco de dados.

Responsabilidades:

- Mapeamento objeto-relacional.
- Definição de campos e tipos.
- Restrições de integridade.
- Relacionamentos entre entidades.
- Comportamentos associados ao estado da entidade.

### 5.2. Schema

Define os contratos de entrada e saída da aplicação utilizando Pydantic.

Responsabilidades:

- Validação dos dados recebidos.
- Normalização de valores.
- Serialização das respostas.
- Definição dos campos expostos pela API.

### 5.3. Repository

Encapsula as operações de persistência utilizando SQLAlchemy.

Responsabilidades:

- Consultar registros.
- Inserir registros.
- Atualizar registros.
- Aplicar filtros.
- Executar operações de bloqueio quando necessário.

Os repositories não são responsáveis pelo commit das transações de negócio.

### 5.4. Service

Centraliza as regras de negócio da aplicação.

Responsabilidades:

- Validar operações de negócio.
- Coordenar repositories.
- Controlar transações.
- Garantir a consistência das operações.
- Gerar exceções de domínio.

### 5.5. Router

Define os endpoints HTTP utilizando FastAPI.

Responsabilidades:

- Receber requisições.
- Declarar parâmetros e schemas.
- Aplicar dependências de autenticação.
- Invocar os services.
- Retornar respostas HTTP.

### 5.6. Dependencies

Responsável pela composição e injeção de dependências, conectando sessões, repositories e services aos endpoints.

### 5.7. Módulos especializados

Nem todos os módulos precisam implementar todas as camadas.

O módulo `auth` utiliza o repository de usuários, enquanto o módulo `availability` consulta repositories existentes para calcular os horários disponíveis.

Esses módulos não possuem tabelas próprias.

## 6. Módulos de apoio

### 6.1. Core

Centraliza componentes essenciais da aplicação.

| Arquivo | Responsabilidade |
|---|---|
| config.py | Configuração e variáveis de ambiente |
| exceptions.py | Exceções da aplicação |
| exception_handlers.py | Conversão de exceções em respostas HTTP |
| security.py | Hash de senhas e gerenciamento de tokens JWT |

### 6.2. Database

Centraliza a infraestrutura de acesso ao banco de dados.

| Arquivo | Responsabilidade |
|---|---|
| base.py | Base declarativa do SQLAlchemy |
| engine.py | Configuração da conexão com PostgreSQL |
| session.py | Criação e gerenciamento das sessões |

### 6.3. Shared

Disponibiliza componentes reutilizáveis entre os domínios.

| Componente | Responsabilidade |
|---|---|
| UUIDMixin | Identificadores únicos |
| TimestampMixin | Controle de criação e atualização |
| SoftDeleteMixin | Exclusão lógica de registros |

Os mixins são utilizados conforme as necessidades de cada entidade.

### 6.4. Scripts

Contém ferramentas administrativas executadas por linha de comando.

O script `create_admin.py` permite criar usuários administrativos sem depender de endpoints públicos ou credenciais predefinidas.

O script reutiliza o `UserCreate`, o `UserRepository` e o `UserService`.

## 7. Modelo de dados

O sistema possui cinco entidades persistidas.

| Entidade | Tabela |
|---|---|
| User | users |
| Customer | customers |
| Service | services |
| BusinessHours | business_hours |
| Appointment | appointments |

### 7.1. Relacionamentos

```text
Customer (1) ───────── (N) Appointment
Service  (1) ───────── (N) Appointment
```

Cada agendamento pertence a um cliente e está associado a um serviço.

Os horários de funcionamento são utilizados para validar os agendamentos, sem necessidade de relacionamento por chave estrangeira.

Os usuários administrativos são responsáveis pelo acesso autenticado à aplicação.

## 8. Fluxo das requisições

```text
Requisição HTTP
       |
       v
Validação e dependências
       |
       v
     Router
       |
       v
     Service
       |
       v
   Repository
       |
       v
 Banco de dados
       |
       v
Serialização da resposta
       |
       v
 Resposta HTTP
```

A validação estrutural dos dados é realizada pelos schemas.

As regras de negócio são executadas pelos services.

As restrições do banco de dados complementam a integridade da aplicação.

## 9. Gerenciamento de transações

A aplicação utiliza sessões síncronas do SQLAlchemy.

O gerenciamento das transações de negócio ocorre na camada de services.

Os repositories executam operações de persistência sem realizar commits independentes.

Operações compostas, como o cadastro de um cliente associado à criação de um agendamento, são executadas dentro da mesma transação.

Em caso de falha, a transação é revertida, evitando persistência parcial.

## 10. Controle de concorrência

O sistema utiliza recursos do PostgreSQL para controlar operações concorrentes relacionadas à agenda.

Entre os mecanismos utilizados estão:

- Advisory locks transacionais.
- Bloqueios de registros com `SELECT FOR UPDATE`.
- Validação de sobreposição de horários.
- Restrições de integridade do banco de dados.

As operações de escrita da agenda e dos horários de funcionamento utilizam uma chave de bloqueio compartilhada.

Essa estratégia serializa as operações que precisam preservar a consistência da agenda.

A proteção contra sobreposição depende de as operações de escrita respeitarem os mecanismos de bloqueio definidos pela aplicação.

## 11. Autenticação e segurança

A autenticação utiliza tokens JWT.

As senhas são armazenadas utilizando hash Argon2, sem persistência em texto puro.

Os endpoints protegidos verificam:

- Presença do token.
- Validade da assinatura.
- Prazo de expiração.
- Existência do usuário.
- Estado de ativação do usuário.
- Estado de exclusão lógica do usuário.

As credenciais e chaves secretas são configuradas por variáveis de ambiente.

O arquivo `.env` não deve ser versionado.

### 11.1. Controle de acesso

O sistema possui dois níveis de acesso:

- Público.
- Autenticado.

No escopo atual, os usuários autenticados possuem acesso administrativo. Não existe diferenciação de permissões por papéis ou funções.

### 11.2. Endpoints públicos

A listagem de serviços ativos, a consulta de disponibilidade e a autenticação são acessíveis sem token.

As operações administrativas e de gerenciamento de agendamentos exigem autenticação.

## 12. Tratamento de exceções

A aplicação centraliza o tratamento de exceções para manter respostas HTTP consistentes.

| Código HTTP | Significado |
|---|---|
| 401 | Falha de autenticação |
| 403 | Acesso proibido |
| 404 | Recurso não encontrado |
| 409 | Conflito de dados ou regras de negócio |
| 422 | Dados ou operação inválidos |
| 500 | Erro interno da aplicação |

Os erros de validação são tratados de maneira a evitar a exposição dos valores sensíveis recebidos nas requisições.

## 13. Gerenciamento de datas e horários

O sistema utiliza datas e horários com informações de fuso horário.

Os instantes dos agendamentos são tratados internamente em UTC.

Os horários de funcionamento são interpretados conforme o fuso horário configurado para a barbearia.

A configuração padrão é:

```env
BUSINESS_TIMEZONE=America/Sao_Paulo
```

A consulta de disponibilidade retorna os horários no fuso horário da barbearia.

## 14. Infraestrutura

O ambiente de execução utiliza Docker e Docker Compose.

```text
Cliente HTTP
      |
      | Porta 8000
      v
Container Backend
FastAPI + Uvicorn
      |
      | Rede interna Docker
      v
Container PostgreSQL 17
      |
      v
Volume postgres_data
```

O PostgreSQL utiliza um volume persistente para armazenamento dos dados.

O Alembic é responsável pelo versionamento e evolução da estrutura do banco de dados.

O Docker Compose utiliza um health check para verificar a disponibilidade do PostgreSQL antes de iniciar o backend.

## 15. Evolução da arquitetura

A separação entre regras de negócio e interfaces HTTP permite que a aplicação evolua sem duplicar a lógica existente.

As evoluções previstas incluem:

- Frontend administrativo.
- Interface pública da barbearia.
- Integração com chatbot de atendimento.
- Testes automatizados.
- Aprimoramento da documentação OpenAPI.

As futuras interfaces deverão consumir a API e respeitar suas regras de negócio e mecanismos de segurança.

## 16. Limitações atuais

- Atendimento de uma única barbearia.
- Agenda única de atendimento.
- Ausência de gerenciamento individual de barbeiros.
- Ausência de controle granular de permissões.
- Ausência de refresh tokens e revogação individual de tokens.
- Ausência de testes automatizados.
- Frontend e integrações externas ainda não implementados.

A arquitetura foi definida considerando o escopo acadêmico atual, evitando a introdução prematura de complexidade.

## 17. Documentação relacionada

- [README](../README.md)
- [Regras de negócio](business-rules.md)
- [Referência da API](api.md)
- [Testes e validações](testing.md)