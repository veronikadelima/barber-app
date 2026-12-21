# Referência da API — Barber App

## 1. Informações gerais

| Propriedade | Valor |
|---|---|
| Nome | Barber App API |
| Versão | 0.1.0 |
| Arquitetura | REST |
| Formato de dados | JSON |
| Autenticação | JWT Bearer Token |
| URL base | http://localhost:8000 |
| Prefixo | /api/v1 |
| Total de operações HTTP | 42 |

## 2. Documentação interativa

| Recurso | Endereço |
|---|---|
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| OpenAPI | http://localhost:8000/openapi.json |
| Health Check | http://localhost:8000/health |

A especificação OpenAPI gerada pela aplicação deve ser utilizada como referência dos contratos técnicos dos endpoints.

## 3. Convenções

### 3.1. Métodos HTTP

| Método | Finalidade |
|---|---|
| GET | Consultar recursos |
| POST | Criar recursos ou executar operações específicas |
| PATCH | Atualizar parcialmente um recurso ou alterar seu estado |
| DELETE | Executar exclusão lógica ou cancelamento |

### 3.2. Identificadores

Os recursos são identificados por UUID.

### 3.3. Datas e horários

As datas devem utilizar o formato ISO 8601:

```text
2027-01-15
```

Os instantes devem incluir informação de fuso horário:

```text
2027-01-15T09:00:00-03:00
```

Os exemplos de agendamento devem ser adaptados para datas futuras e períodos de funcionamento efetivamente configurados.

### 3.4. Valores monetários

Os valores monetários utilizam precisão decimal de até duas casas decimais.

O frontend deve considerar que valores Decimal podem ser serializados como strings nas respostas JSON.

### 3.5. Níveis de acesso

| Acesso | Descrição |
|---|---|
| Público | Não exige token de autenticação |
| Protegido | Exige token JWT válido e usuário autorizado a se autenticar |

## 4. Autenticação

### 4.1. Endpoints

| Método | Endpoint | Acesso | Sucesso |
|---|---|---|---|
| POST | /api/v1/auth/login | Público | 200 |
| GET | /api/v1/auth/me | Protegido | 200 |

### 4.2. Realizar login

```http
POST /api/v1/auth/login
Content-Type: application/json
```

Corpo da requisição:

```json
{
  "email": "admin@example.com",
  "password": "<senha cadastrada>"
}
```

Resposta:

```json
{
  "access_token": "<token JWT>",
  "token_type": "bearer",
  "expires_in": 3600
}
```

O prazo de expiração depende da configuração do ambiente.

### 4.3. Utilizar o token

Os endpoints protegidos devem receber o cabeçalho:

```http
Authorization: Bearer <access_token>
```

### 4.4. Consultar usuário autenticado

```http
GET /api/v1/auth/me
```

Retorna os dados do usuário associado ao token.

Usuários desativados ou excluídos logicamente não podem acessar endpoints protegidos, mesmo quando possuem tokens ainda válidos.

## 5. Usuários administrativos

Prefixo: `/api/v1/users`

### 5.1. Endpoints

| Método | Endpoint | Acesso | Sucesso |
|---|---|---|---|
| GET | / | Protegido | 200 |
| POST | / | Protegido | 201 |
| GET | /{user_id} | Protegido | 200 |
| PATCH | /{user_id} | Protegido | 200 |
| DELETE | /{user_id} | Protegido | 204 |
| PATCH | /{user_id}/activate | Protegido | 200 |
| PATCH | /{user_id}/deactivate | Protegido | 200 |
| PATCH | /{user_id}/restore | Protegido | 200 |

Os caminhos desta tabela devem ser concatenados ao prefixo do módulo.

### 5.2. Criar usuário

```http
POST /api/v1/users/
```

```json
{
  "name": "Recepcionista",
  "email": "recepcao@example.com",
  "phone_number": "+5522999999999",
  "password": "<senha segura>"
}
```

### 5.3. Atualizar usuário

```http
PATCH /api/v1/users/{user_id}
```

```json
{
  "name": "Recepcionista Principal"
}
```

### 5.4. Exclusão e restauração

A exclusão é lógica e não remove fisicamente o registro.

O endpoint de restauração permite recuperar usuários excluídos.

A senha e seu hash não são retornados nas respostas.

### 5.5. Bootstrap administrativo

Em uma instalação nova, o primeiro administrador deve ser criado pelo comando:

```bash
docker compose exec backend python -m app.scripts.create_admin
```

Não existe endpoint público para criação de usuários administrativos.

## 6. Clientes

Prefixo: `/api/v1/customers`

### 6.1. Endpoints

| Método | Endpoint | Acesso | Sucesso |
|---|---|---|---|
| GET | / | Protegido | 200 |
| POST | / | Protegido | 201 |
| GET | /active | Protegido | 200 |
| GET | /{customer_id} | Protegido | 200 |
| PATCH | /{customer_id} | Protegido | 200 |
| PATCH | /{customer_id}/activate | Protegido | 200 |
| PATCH | /{customer_id}/deactivate | Protegido | 200 |

### 6.2. Criar cliente

```http
POST /api/v1/customers/
```

```json
{
  "name": "Maria Silva",
  "email": "maria@example.com",
  "phone_number": "+5522999999999"
}
```

### 6.3. Atualizar cliente

```http
PATCH /api/v1/customers/{customer_id}
```

```json
{
  "phone_number": "+5522988888888"
}
```

### 6.4. Regras principais

- O nome e o e-mail são obrigatórios.
- O e-mail deve ser único.
- O telefone é opcional.
- Clientes desativados não podem receber novos agendamentos.
- Não existe endpoint de exclusão de clientes.

## 7. Serviços

Prefixo: `/api/v1/services`

### 7.1. Endpoints

| Método | Endpoint | Acesso | Sucesso |
|---|---|---|---|
| GET | / | Público | 200 |
| POST | / | Protegido | 201 |
| GET | /all | Protegido | 200 |
| GET | /{service_id} | Protegido | 200 |
| PATCH | /{service_id} | Protegido | 200 |
| PATCH | /{service_id}/activate | Protegido | 200 |
| PATCH | /{service_id}/deactivate | Protegido | 200 |

### 7.2. Criar serviço

```http
POST /api/v1/services/
```

```json
{
  "name": "Corte masculino",
  "description": "Corte de cabelo masculino",
  "duration_minutes": 40,
  "price": 50.00
}
```

### 7.3. Atualizar serviço

```http
PATCH /api/v1/services/{service_id}
```

```json
{
  "price": 55.00
}
```

### 7.4. Listagem pública

```http
GET /api/v1/services/
```

Retorna somente os serviços ativos.

### 7.5. Listagem administrativa

```http
GET /api/v1/services/all
```

Retorna serviços ativos e inativos.

## 8. Horários de funcionamento

Prefixo: `/api/v1/business-hours`

### 8.1. Endpoints

| Método | Endpoint | Acesso | Sucesso |
|---|---|---|---|
| GET | / | Protegido | 200 |
| POST | / | Protegido | 201 |
| GET | /active | Protegido | 200 |
| GET | /day/{day_of_week} | Protegido | 200 |
| GET | /day/{day_of_week}/active | Protegido | 200 |
| GET | /{business_hours_id} | Protegido | 200 |
| PATCH | /{business_hours_id} | Protegido | 200 |
| PATCH | /{business_hours_id}/activate | Protegido | 200 |
| PATCH | /{business_hours_id}/deactivate | Protegido | 200 |

### 8.2. Criar período de funcionamento

```http
POST /api/v1/business-hours/
```

```json
{
  "day_of_week": 0,
  "opening_time": "09:00:00",
  "closing_time": "12:00:00"
}
```

Para configurar um segundo período no mesmo dia:

```json
{
  "day_of_week": 0,
  "opening_time": "13:00:00",
  "closing_time": "19:00:00"
}
```

### 8.3. Atualizar período

```http
PATCH /api/v1/business-hours/{business_hours_id}
```

```json
{
  "closing_time": "12:30:00"
}
```

### 8.4. Dias da semana

| Valor | Dia |
|---|---|
| 0 | Segunda-feira |
| 1 | Terça-feira |
| 2 | Quarta-feira |
| 3 | Quinta-feira |
| 4 | Sexta-feira |
| 5 | Sábado |
| 6 | Domingo |

Os períodos ativos de um mesmo dia não podem se sobrepor.

## 9. Disponibilidade

Prefixo: `/api/v1/availability`

### 9.1. Endpoint

| Método | Endpoint | Acesso | Sucesso |
|---|---|---|---|
| GET | / | Público | 200 |

### 9.2. Parâmetros

| Parâmetro | Tipo | Obrigatório |
|---|---|---|
| service_id | UUID | Sim |
| date | Data | Sim |

### 9.3. Consultar disponibilidade

```http
GET /api/v1/availability/?service_id={service_id}&date=2027-01-15
```

Exemplo ilustrativo de resposta:

```json
{
  "service_id": "64ab7e19-32a2-4cf1-9983-d559ebe8e8e3",
  "date": "2027-01-15",
  "duration_minutes": 40,
  "interval_minutes": 10,
  "timezone": "America/Sao_Paulo",
  "slots": [
    {
      "start_at": "2027-01-15T09:00:00-03:00",
      "end_at": "2027-01-15T09:40:00-03:00"
    },
    {
      "start_at": "2027-01-15T09:10:00-03:00",
      "end_at": "2027-01-15T09:50:00-03:00"
    },
    {
      "start_at": "2027-01-15T09:20:00-03:00",
      "end_at": "2027-01-15T10:00:00-03:00"
    }
  ]
}
```

O exemplo considera um período disponível das 09:00 às 10:00.

### 9.4. Ausência de disponibilidade

Quando não existem horários disponíveis, a API retorna HTTP 200 com uma lista vazia no campo `slots`.

### 9.5. Possíveis erros

| Código | Situação |
|---|---|
| 404 | Serviço não encontrado |
| 422 | Serviço inativo ou parâmetros inválidos |

A consulta não reserva o horário. A disponibilidade será novamente validada durante a criação do agendamento.

## 10. Agendamentos

Prefixo: `/api/v1/appointments`

### 10.1. Endpoints

| Método | Endpoint | Acesso | Sucesso |
|---|---|---|---|
| POST | / | Protegido | 201 |
| GET | / | Protegido | 200 |
| POST | /book | Protegido | 201 |
| GET | /all | Protegido | 200 |
| POST | /cancel | Protegido | 200 |
| GET | /{appointment_id} | Protegido | 200 |
| DELETE | /{appointment_id} | Protegido | 200 |

### 10.2. Criar agendamento para cliente existente

```http
POST /api/v1/appointments/
```

```json
{
  "customer_id": "850679da-681a-4262-9223-9decb59c585c",
  "service_id": "64ab7e19-32a2-4cf1-9983-d559ebe8e8e3",
  "start_at": "2027-01-15T09:00:00-03:00",
  "notes": "Preferência por corte tradicional"
}
```

Os identificadores devem corresponder a registros existentes no ambiente utilizado.

O horário final, a duração, o preço, o status e a origem são definidos pelo backend.

### 10.3. Cadastro integrado de cliente e agendamento

```http
POST /api/v1/appointments/book
```

```json
{
  "customer": {
    "name": "Carlos Almeida",
    "email": "carlos@example.com",
    "phone_number": "+5522955555555"
  },
  "service_id": "64ab7e19-32a2-4cf1-9983-d559ebe8e8e3",
  "start_at": "2027-01-15T10:00:00-03:00",
  "notes": "Primeiro atendimento"
}
```

O sistema identifica o cliente pelo e-mail.

Caso o cliente não exista, será criado na mesma transação do agendamento.

Caso exista e esteja ativo, seu cadastro será reutilizado, sem atualização automática de seus dados.

Se a criação do agendamento falhar, um novo cliente criado durante a operação não será persistido.

### 10.4. Estrutura da resposta

Exemplo ilustrativo:

```json
{
  "id": "27c58989-5698-4f00-bec4-f8e1e83c3e54",
  "customer_id": "850679da-681a-4262-9223-9decb59c585c",
  "service_id": "64ab7e19-32a2-4cf1-9983-d559ebe8e8e3",
  "start_at": "2027-01-15T12:00:00Z",
  "end_at": "2027-01-15T12:40:00Z",
  "duration_minutes": 40,
  "price": "50.00",
  "status": "SCHEDULED",
  "source": "MANUAL",
  "notes": "Preferência por corte tradicional",
  "cancelled_at": null,
  "created_at": "2026-12-20T20:00:00Z",
  "updated_at": "2026-12-20T20:00:00Z"
}
```

### 10.5. Consultar agendamentos futuros

```http
GET /api/v1/appointments/
```

Filtros opcionais:

| Parâmetro | Tipo |
|---|---|
| customer_id | UUID |
| appointment_date | Data |

Consultar por data:

```http
GET /api/v1/appointments/?appointment_date=2027-01-15
```

Consultar por cliente:

```http
GET /api/v1/appointments/?customer_id={customer_id}
```

Combinar filtros:

```http
GET /api/v1/appointments/?customer_id={customer_id}&appointment_date=2027-01-15
```

### 10.6. Consultar histórico

```http
GET /api/v1/appointments/all
```

Retorna todos os agendamentos, incluindo registros cancelados.

### 10.7. Consultar agendamento por identificador

```http
GET /api/v1/appointments/{appointment_id}
```

### 10.8. Cancelar por identificador

```http
DELETE /api/v1/appointments/{appointment_id}
```

O cancelamento altera o status para `CANCELLED` e registra o instante da operação.

O registro não é excluído fisicamente.

### 10.9. Cancelar por telefone e horário

```http
POST /api/v1/appointments/cancel
```

```json
{
  "phone_number": "+5522955555555",
  "start_at": "2027-01-15T10:00:00-03:00"
}
```

### 10.10. Status

| Valor | Descrição |
|---|---|
| SCHEDULED | Agendado |
| CANCELLED | Cancelado |
| COMPLETED | Concluído |
| NO_SHOW | Não comparecimento |

Os fluxos de atualização para COMPLETED e NO_SHOW ainda não estão implementados.

### 10.11. Origem

| Valor | Descrição |
|---|---|
| MANUAL | Operação administrativa |
| WEB | Interface web |
| CHATBOT | Chatbot |

Os endpoints atuais utilizam a origem MANUAL.

## 11. Health Check

```http
GET /health
```

Acesso público.

Resposta HTTP 200:

```json
{
  "status": "ok"
}
```

Esse endpoint verifica a disponibilidade da aplicação HTTP, não constituindo uma verificação completa da saúde do banco de dados.

## 12. Códigos de resposta

| Código | Significado |
|---|---|
| 200 | Operação realizada com sucesso |
| 201 | Recurso criado |
| 204 | Operação realizada sem corpo de resposta |
| 401 | Falha de autenticação |
| 403 | Acesso proibido |
| 404 | Recurso não encontrado |
| 409 | Conflito |
| 422 | Dados ou operação inválidos |
| 500 | Erro interno |

### 12.1. Exemplos de erros

Credenciais inválidas:

```json
{
  "detail": "Invalid credentials"
}
```

E-mail duplicado:

```json
{
  "detail": "Email already registered"
}
```

Sobreposição de agendamento:

```json
{
  "detail": "Appointment overlaps with an existing appointment"
}
```

Agendamento fora do expediente:

```json
{
  "detail": "Appointment must fit within business hours"
}
```

Erros de validação estrutural podem retornar uma lista de detalhes por campo.

## 13. Fluxo completo de agendamento

```text
Consultar serviços ativos
          |
          v
Selecionar serviço
          |
          v
Consultar disponibilidade
          |
          v
Selecionar data e horário
          |
          v
Identificar cliente
          |
          v
Criar agendamento
          |
          v
Backend revalida disponibilidade
          |
          v
Agendamento confirmado
```

### 13.1. Endpoints utilizados

| Ordem | Método | Endpoint |
|---|---|---|
| 1 | GET | /api/v1/services/ |
| 2 | GET | /api/v1/availability/ |
| 3 | POST | /api/v1/appointments/book |

A terceira operação exige autenticação.

Caso o horário seja ocupado entre a consulta de disponibilidade e a tentativa de agendamento, a API poderá retornar HTTP 409.

Nesse cenário, a interface consumidora deverá consultar novamente a disponibilidade.

## 14. Integração com frontend e chatbot

Consulte o [guia do chatbot](chatbot.md) para configurar a chave e testar as cinco operações.

A API disponibiliza os recursos necessários para futuras interfaces administrativas e integrações de atendimento.

As interfaces consumidoras devem:

- Respeitar os contratos definidos pelo OpenAPI.
- Utilizar autenticação nos endpoints protegidos.
- Não armazenar credenciais administrativas em código público.
- Tratar conflitos de disponibilidade.
- Respeitar o fuso horário da barbearia.
- Não duplicar as regras de negócio do backend.
- Não expor dados pessoais de clientes em interfaces públicas.

A implementação de agendamentos públicos deverá utilizar uma estratégia de segurança específica, sem disponibilizar tokens administrativos aos visitantes.

## 15. Limitações atuais

- Não existe paginação nas listagens.
- Não existe versionamento de permissões por usuário.
- Não existe renovação automática de tokens.
- Não existe endpoint de reagendamento.
- Não existe endpoint de conclusão de atendimento.
- Não existe endpoint de registro de não comparecimento.
- A documentação OpenAPI ainda não declara explicitamente todos os possíveis códigos de erro.
- A criação e o cancelamento de agendamentos não são operações anônimas.

## 16. Documentação relacionada

- [README](../README.md)
- [Arquitetura](architecture.md)
- [Regras de negócio](business-rules.md)
- [Testes e validações](testing.md)
