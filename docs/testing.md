# Testes e Validações — Barber App

## 1. Objetivo

Este documento apresenta a estratégia de testes e as validações realizadas durante o desenvolvimento do Barber App.

Seu objetivo é estabelecer uma referência para:

- Verificação das funcionalidades implementadas.
- Validação das regras de negócio.
- Identificação de regressões.
- Verificação da integridade dos dados.
- Validação dos mecanismos de segurança.
- Manutenção e evolução da aplicação.
- Implementação futura de testes automatizados.

## 2. Estratégia de testes

Durante o desenvolvimento, foram realizados testes incrementais, acompanhando a implementação de cada módulo.

As validações foram organizadas nas seguintes categorias:

| Categoria | Finalidade |
|---|---|
| Infraestrutura | Verificar o ambiente de execução |
| Schema | Validar os contratos de entrada e saída |
| Repository | Verificar as operações de persistência |
| Service | Validar as regras de negócio |
| API | Verificar os contratos HTTP |
| Integração | Validar a comunicação entre componentes |
| Segurança | Verificar autenticação e proteção de recursos |
| Concorrência | Verificar a consistência de operações simultâneas |
| Regressão | Verificar funcionalidades anteriormente implementadas |

Os testes realizados nesta etapa foram predominantemente manuais, incluindo verificações programáticas executadas diretamente no ambiente de desenvolvimento.

Ainda não existe uma suíte de testes automatizados integrada ao projeto.

## 3. Ambiente de testes

| Componente | Tecnologia |
|---|---|
| Sistema operacional de desenvolvimento | Windows 11 |
| Linguagem | Python 3.14 |
| Framework | FastAPI |
| ORM | SQLAlchemy |
| Banco de dados | PostgreSQL 17 |
| Migrations | Alembic |
| Validação | Pydantic |
| Containers | Docker |
| Orquestração local | Docker Compose |
| Cliente HTTP | Insomnia |
| Documentação interativa | Swagger UI |
| Terminal | PowerShell |

### 3.1. Endereços locais

| Recurso | Endereço |
|---|---|
| API | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| OpenAPI | http://localhost:8000/openapi.json |
| Health Check | http://localhost:8000/health |

## 4. Preparação do ambiente

### 4.1. Iniciar os containers

```bash
docker compose up -d --build
```

### 4.2. Verificar os containers

```bash
docker compose ps
```

### 4.3. Consultar os logs

```bash
docker compose logs backend
```

```bash
docker compose logs postgres
```

### 4.4. Aplicar as migrations

```bash
docker compose exec backend alembic upgrade head
```

### 4.5. Verificar a migration atual

```bash
docker compose exec backend alembic current
```

### 4.6. Criar um usuário administrativo

```bash
docker compose exec backend python -m app.scripts.create_admin
```

As credenciais devem ser definidas durante a execução do comando.

## 5. Validação da infraestrutura

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-INF-001 | Inicialização do Docker Compose | Containers iniciados |
| T-INF-002 | Health check do PostgreSQL | Banco disponível |
| T-INF-003 | Inicialização do backend | API disponível |
| T-INF-004 | Conexão com PostgreSQL | Conexão estabelecida |
| T-INF-005 | Execução de consulta SQL | Consulta executada |
| T-INF-006 | Aplicação das migrations | Estrutura criada |
| T-INF-007 | Consulta da migration atual | Revisão correspondente ao head |
| T-INF-008 | Consulta ao health check | HTTP 200 |
| T-INF-009 | Acesso ao Swagger UI | Documentação disponível |
| T-INF-010 | Carregamento das variáveis de ambiente | Configurações disponíveis |

As verificações fundamentais de infraestrutura foram realizadas durante a preparação do projeto.

### 5.1. Health check

```http
GET /health
```

Resultado esperado:

```json
{
  "status": "ok"
}
```

Código HTTP esperado: 200.

## 6. Usuários administrativos

### 6.1. Regras relacionadas

- RN-USR-001 a RN-USR-017.
- RN-AUT-004 a RN-AUT-009.

### 6.2. Cenários de validação

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-USR-001 | Cadastro com dados válidos | HTTP 201 |
| T-USR-002 | Cadastro com e-mail duplicado | HTTP 409 |
| T-USR-003 | Cadastro com e-mail inválido | HTTP 422 |
| T-USR-004 | Cadastro com senha inválida | HTTP 422 |
| T-USR-005 | Listagem de usuários | HTTP 200 |
| T-USR-006 | Consulta por identificador existente | HTTP 200 |
| T-USR-007 | Consulta por identificador inexistente | HTTP 404 |
| T-USR-008 | Atualização de dados | HTTP 200 |
| T-USR-009 | Atualização para e-mail duplicado | HTTP 409 |
| T-USR-010 | Desativação de usuário | HTTP 200 |
| T-USR-011 | Desativação de usuário já inativo | HTTP 422 |
| T-USR-012 | Reativação de usuário | HTTP 200 |
| T-USR-013 | Ativação de usuário já ativo | HTTP 422 |
| T-USR-014 | Exclusão lógica | HTTP 204 |
| T-USR-015 | Consulta de usuário excluído | HTTP 404 |
| T-USR-016 | Restauração de usuário excluído | HTTP 200 |
| T-USR-017 | Restauração de usuário não excluído | HTTP 422 |
| T-USR-018 | Verificação do armazenamento da senha | Senha armazenada como hash |
| T-USR-019 | Verificação das respostas | Ausência de senha e hash |
| T-USR-020 | Acesso sem autenticação | HTTP 401 |

## 7. Autenticação

### 7.1. Regras relacionadas

- RN-AUT-001 a RN-AUT-013.

### 7.2. Cenários de validação

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-AUT-001 | Login com credenciais válidas | HTTP 200 |
| T-AUT-002 | Login com senha incorreta | HTTP 401 |
| T-AUT-003 | Login com e-mail inexistente | HTTP 401 |
| T-AUT-004 | Login de usuário inativo | HTTP 401 |
| T-AUT-005 | Login de usuário excluído | HTTP 401 |
| T-AUT-006 | Acesso com token válido | Operação autorizada |
| T-AUT-007 | Acesso sem token | HTTP 401 |
| T-AUT-008 | Acesso com token inválido | HTTP 401 |
| T-AUT-009 | Acesso com token expirado | HTTP 401 |
| T-AUT-010 | Consulta ao usuário autenticado | HTTP 200 |
| T-AUT-011 | Utilização de token após desativação | HTTP 401 |
| T-AUT-012 | Utilização de token após exclusão lógica | HTTP 401 |
| T-AUT-013 | Verificação de mensagens de autenticação | Ausência de indicação sobre existência do e-mail |
| T-AUT-014 | Erro de validação envolvendo senha | Ausência da senha na resposta |

### 7.3. Procedimento de autenticação

Realizar uma requisição:

```http
POST /api/v1/auth/login
```

Corpo:

```json
{
  "email": "admin@example.com",
  "password": "<senha cadastrada>"
}
```

Copiar o token retornado e utilizá-lo nas requisições protegidas:

```http
Authorization: Bearer <access_token>
```

## 8. Clientes

### 8.1. Regras relacionadas

- RN-CLI-001 a RN-CLI-012.

### 8.2. Cenários de validação

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-CLI-001 | Cadastro com dados válidos | HTTP 201 |
| T-CLI-002 | Cadastro sem telefone | HTTP 201 |
| T-CLI-003 | Cadastro sem e-mail | HTTP 422 |
| T-CLI-004 | Cadastro com e-mail inválido | HTTP 422 |
| T-CLI-005 | Cadastro com e-mail duplicado | HTTP 409 |
| T-CLI-006 | Cadastro com telefone inválido | HTTP 422 |
| T-CLI-007 | Cadastro com telefone compartilhado | HTTP 201 |
| T-CLI-008 | Normalização do e-mail | E-mail normalizado |
| T-CLI-009 | Listagem geral | HTTP 200 |
| T-CLI-010 | Listagem de clientes ativos | Somente registros ativos |
| T-CLI-011 | Consulta por identificador inexistente | HTTP 404 |
| T-CLI-012 | Atualização de dados | HTTP 200 |
| T-CLI-013 | Remoção do telefone por atualização | HTTP 200 |
| T-CLI-014 | Desativação | HTTP 200 |
| T-CLI-015 | Reativação | HTTP 200 |
| T-CLI-016 | Agendamento para cliente inativo | HTTP 422 |
| T-CLI-017 | Acesso sem autenticação | HTTP 401 |

## 9. Serviços

### 9.1. Regras relacionadas

- RN-SRV-001 a RN-SRV-014.

### 9.2. Cenários de validação

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-SRV-001 | Cadastro com dados válidos | HTTP 201 |
| T-SRV-002 | Cadastro sem descrição | HTTP 201 |
| T-SRV-003 | Cadastro com duração igual a zero | HTTP 422 |
| T-SRV-004 | Cadastro com duração negativa | HTTP 422 |
| T-SRV-005 | Cadastro com preço negativo | HTTP 422 |
| T-SRV-006 | Cadastro com preço igual a zero | HTTP 201 |
| T-SRV-007 | Cadastro com precisão monetária inválida | HTTP 422 |
| T-SRV-008 | Atualização de preço | HTTP 200 |
| T-SRV-009 | Atualização de duração | HTTP 200 |
| T-SRV-010 | Consulta por identificador inexistente | HTTP 404 |
| T-SRV-011 | Desativação de serviço | HTTP 200 |
| T-SRV-012 | Reativação de serviço | HTTP 200 |
| T-SRV-013 | Listagem pública sem token | HTTP 200 |
| T-SRV-014 | Listagem pública com serviço inativo | Serviço inativo não retornado |
| T-SRV-015 | Listagem administrativa | Serviços ativos e inativos |
| T-SRV-016 | Agendamento de serviço inativo | HTTP 422 |
| T-SRV-017 | Alteração de preço após agendamento | Preço histórico preservado |
| T-SRV-018 | Alteração de duração após agendamento | Duração histórica preservada |

## 10. Horários de funcionamento

### 10.1. Regras relacionadas

- RN-EXP-001 a RN-EXP-012.

### 10.2. Cenários de validação

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-EXP-001 | Cadastro de período válido | HTTP 201 |
| T-EXP-002 | Dia da semana inferior a zero | HTTP 422 |
| T-EXP-003 | Dia da semana superior a seis | HTTP 422 |
| T-EXP-004 | Abertura igual ao fechamento | HTTP 422 |
| T-EXP-005 | Abertura posterior ao fechamento | HTTP 422 |
| T-EXP-006 | Cadastro de períodos sobrepostos | HTTP 409 |
| T-EXP-007 | Cadastro de períodos consecutivos | HTTP 201 |
| T-EXP-008 | Cadastro de múltiplos períodos separados | HTTP 201 |
| T-EXP-009 | Cadastro de períodos em dias diferentes | HTTP 201 |
| T-EXP-010 | Atualização válida | HTTP 200 |
| T-EXP-011 | Atualização que gera sobreposição | HTTP 409 |
| T-EXP-012 | Desativação de período | HTTP 200 |
| T-EXP-013 | Reativação sem conflito | HTTP 200 |
| T-EXP-014 | Reativação com conflito | HTTP 409 |
| T-EXP-015 | Listagem geral | HTTP 200 |
| T-EXP-016 | Listagem de períodos ativos | Somente períodos ativos |
| T-EXP-017 | Consulta por dia da semana | HTTP 200 |
| T-EXP-018 | Consulta por dia inválido | HTTP 422 |
| T-EXP-019 | Consulta por identificador inexistente | HTTP 404 |
| T-EXP-020 | Acesso sem autenticação | HTTP 401 |

Durante a implementação deste módulo, foram realizadas verificações nas camadas de schema, repository, service e API.

## 11. Agendamentos

### 11.1. Regras relacionadas

- RN-AGE-001 a RN-AGE-021.
- RN-CAN-001 a RN-CAN-010.

### 11.2. Criação

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-AGE-001 | Agendamento válido | HTTP 201 |
| T-AGE-002 | Cliente inexistente | HTTP 404 |
| T-AGE-003 | Serviço inexistente | HTTP 404 |
| T-AGE-004 | Cliente inativo | HTTP 422 |
| T-AGE-005 | Serviço inativo | HTTP 422 |
| T-AGE-006 | Agendamento no passado | HTTP 422 |
| T-AGE-007 | Horário sem informação de fuso | HTTP 422 |
| T-AGE-008 | Agendamento antes da abertura | HTTP 422 |
| T-AGE-009 | Agendamento após o fechamento | HTTP 422 |
| T-AGE-010 | Agendamento que ultrapassa o fechamento | HTTP 422 |
| T-AGE-011 | Agendamento em dia fechado | HTTP 422 |
| T-AGE-012 | Agendamento durante intervalo do expediente | HTTP 422 |
| T-AGE-013 | Agendamento sobreposto | HTTP 409 |
| T-AGE-014 | Agendamento consecutivo | HTTP 201 |
| T-AGE-015 | Agendamento terminando exatamente no fechamento | HTTP 201 |
| T-AGE-016 | Cálculo do horário final | Horário calculado corretamente |
| T-AGE-017 | Registro do preço | Preço do serviço preservado |
| T-AGE-018 | Registro da duração | Duração do serviço preservada |
| T-AGE-019 | Status inicial | SCHEDULED |
| T-AGE-020 | Origem inicial | MANUAL |
| T-AGE-021 | Criação sem autenticação | HTTP 401 |

### 11.3. Consultas

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-AGE-022 | Listagem de agendamentos futuros | HTTP 200 |
| T-AGE-023 | Filtro por cliente | Registros correspondentes |
| T-AGE-024 | Filtro por data | Registros correspondentes |
| T-AGE-025 | Combinação de filtros | Registros correspondentes |
| T-AGE-026 | Consulta por identificador | HTTP 200 |
| T-AGE-027 | Consulta por identificador inexistente | HTTP 404 |
| T-AGE-028 | Consulta do histórico | Inclusão de registros cancelados |
| T-AGE-029 | Consulta futura após cancelamento | Registro cancelado não retornado |
| T-AGE-030 | Consulta sem autenticação | HTTP 401 |

### 11.4. Cancelamentos

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-CAN-001 | Cancelamento por identificador | HTTP 200 |
| T-CAN-002 | Cancelamento por telefone e horário | HTTP 200 |
| T-CAN-003 | Cancelamento de registro inexistente | HTTP 404 |
| T-CAN-004 | Novo cancelamento por ID de registro cancelado | HTTP 422 |
| T-CAN-005 | Novo cancelamento por telefone de registro cancelado | HTTP 404 |
| T-CAN-006 | Cancelamento de agendamento passado | HTTP 422 |
| T-CAN-007 | Verificação do status após cancelamento | CANCELLED |
| T-CAN-008 | Verificação da data de cancelamento | Data registrada |
| T-CAN-009 | Novo agendamento no horário liberado | HTTP 201 |
| T-CAN-010 | Cancelamento sem autenticação | HTTP 401 |

Os testes de criação, consulta, cancelamento e reutilização de horários foram realizados durante a implementação do módulo de agendamentos.

## 12. Controle de concorrência

### 12.1. Objetivo

Verificar se operações concorrentes respeitam as regras de integridade da agenda.

### 12.2. Regras relacionadas

- RN-INT-004 a RN-INT-009.
- RN-AGE-012.

### 12.3. Cenários

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-CON-001 | Aquisição de advisory lock transacional | Bloqueio adquirido |
| T-CON-002 | Operações concorrentes utilizando a mesma chave | Execução serializada |
| T-CON-003 | Dois agendamentos simultâneos para o mesmo horário | Apenas um agendamento criado |
| T-CON-004 | Agendamento concorrente com horário já ocupado | Conflito identificado |
| T-CON-005 | Bloqueio de registro de cliente | Registro protegido durante a transação |
| T-CON-006 | Bloqueio de registro de serviço | Registro protegido durante a transação |
| T-CON-007 | Compartilhamento do bloqueio entre agenda e expediente | Operações utilizam a mesma chave |
| T-CON-008 | Encerramento da transação | Liberação do bloqueio |

### 12.4. Resultado observado

Foram realizadas verificações programáticas utilizando operações concorrentes.

No cenário de duas tentativas simultâneas de agendamento para o mesmo horário, uma operação foi concluída com sucesso e a outra identificou o conflito.

O resultado confirmou o funcionamento do mecanismo de bloqueio utilizado pela aplicação no cenário testado.

### 12.5. Limitação

A proteção contra sobreposição depende de as operações de escrita utilizarem os mecanismos de bloqueio estabelecidos pela aplicação.

Ainda não existe uma restrição de exclusão temporal diretamente no PostgreSQL.

Operações realizadas diretamente no banco de dados podem contornar as validações da camada de negócio.

## 13. Cadastro integrado de cliente e agendamento

### 13.1. Endpoint

```http
POST /api/v1/appointments/book
```

### 13.2. Regras relacionadas

- RN-AGE-022 a RN-AGE-028.
- RN-INT-004.
- RN-INT-005.

### 13.3. Testes realizados

| ID | Cenário | Resultado observado |
|---|---|---|
| T-BOK-001 | Cadastro de novo cliente com agendamento | HTTP 201 |
| T-BOK-002 | Consulta do cliente criado | Cliente persistido |
| T-BOK-003 | Novo agendamento para e-mail existente | Cliente reutilizado |
| T-BOK-004 | Envio de nome diferente para cliente existente | Cadastro original preservado |
| T-BOK-005 | Envio de telefone divergente | HTTP 409 |
| T-BOK-006 | Tentativa de agendamento para cliente inativo | HTTP 422 |
| T-BOK-007 | Reativação do cliente | HTTP 200 |
| T-BOK-008 | Reutilização de cliente sem informar telefone | HTTP 201 |
| T-BOK-009 | Novo cliente com agendamento sobreposto | HTTP 409 |
| T-BOK-010 | Consulta após falha do agendamento | Novo cliente não persistido |
| T-BOK-011 | Operação sem autenticação | HTTP 401 |

### 13.4. Validação de atomicidade

O teste de rollback consistiu em tentar cadastrar um novo cliente juntamente com um agendamento para um horário ocupado.

A operação retornou conflito.

Após a falha, a listagem de clientes confirmou que o novo cadastro não havia sido persistido.

Esse resultado demonstrou a atomicidade da operação no cenário testado.

## 14. Disponibilidade

### 14.1. Endpoint

```http
GET /api/v1/availability/
```

### 14.2. Regras relacionadas

- RN-DIS-001 a RN-DIS-016.

### 14.3. Testes realizados

| ID | Cenário | Resultado observado |
|---|---|---|
| T-DIS-001 | Consulta sem autenticação | HTTP 200 |
| T-DIS-002 | Consulta para serviço de 20 minutos | Horários compatíveis |
| T-DIS-003 | Consulta para serviço de 40 minutos | Horários compatíveis |
| T-DIS-004 | Consulta para serviço de 60 minutos | Horários compatíveis |
| T-DIS-005 | Consulta para dia fechado | Lista vazia |
| T-DIS-006 | Consulta para data passada | Lista vazia |
| T-DIS-007 | Consulta para serviço inexistente | HTTP 404 |
| T-DIS-008 | Consulta para serviço inativo | HTTP 422 |
| T-DIS-009 | Consulta após reativação do serviço | HTTP 200 |
| T-DIS-010 | Consulta para dia sem agendamentos | Horários disponíveis retornados |
| T-DIS-011 | Criação de agendamento | HTTP 201 |
| T-DIS-012 | Consulta após criação do agendamento | Horário ocupado removido |
| T-DIS-013 | Cancelamento do agendamento | HTTP 200 |
| T-DIS-014 | Consulta após cancelamento | Horário liberado |
| T-DIS-015 | Identificador de serviço inválido | HTTP 422 |
| T-DIS-016 | Data inválida | HTTP 422 |
| T-DIS-017 | Ausência do identificador do serviço | HTTP 422 |
| T-DIS-018 | Ausência da data | HTTP 422 |
| T-DIS-019 | Data superior ao limite suportado pela operação | HTTP 422 |

### 14.4. Validação da geração de horários

Durante os testes, foram utilizados serviços com duração de:

| Serviço | Duração |
|---|---:|
| Barba | 20 minutos |
| Corte masculino | 40 minutos |
| Corte e barba | 60 minutos |

O intervalo de geração de horários foi de 10 minutos.

Foi verificado que a quantidade de horários disponíveis varia de acordo com a duração do serviço, os períodos de funcionamento e os agendamentos existentes.

### 14.5. Validação da liberação de horários

O procedimento executado foi:

1. Consultar a disponibilidade.
2. Selecionar um horário disponível.
3. Criar um agendamento.
4. Consultar novamente a disponibilidade.
5. Confirmar que o horário foi ocupado.
6. Cancelar o agendamento.
7. Consultar novamente a disponibilidade.
8. Confirmar que o horário foi liberado.

O comportamento observado correspondeu ao esperado.

## 15. Bootstrap administrativo

### 15.1. Objetivo

Validar a criação de usuários administrativos em instalações que ainda não possuem usuários cadastrados.

### 15.2. Comando

```bash
docker compose exec backend python -m app.scripts.create_admin
```

### 15.3. Testes realizados

| ID | Cenário | Resultado observado |
|---|---|---|
| T-BST-001 | Criação com dados válidos | Usuário criado |
| T-BST-002 | Senhas divergentes | Operação rejeitada |
| T-BST-003 | E-mail duplicado | Operação rejeitada |
| T-BST-004 | Nome inválido | Erro de validação |
| T-BST-005 | E-mail inválido | Erro de validação |
| T-BST-006 | Senha inválida | Erro de validação |
| T-BST-007 | Interrupção da operação | Operação cancelada |
| T-BST-008 | Login com usuário criado pelo Bootstrap | HTTP 200 |
| T-BST-009 | Login após desativação | HTTP 401 |
| T-BST-010 | Login após reativação | HTTP 200 |
| T-BST-011 | Utilização de token após desativação | HTTP 401 |

### 15.4. Instalação em banco de dados limpo

Foi criado um banco de dados temporário para verificar o processo de inicialização sem depender dos registros existentes no ambiente de desenvolvimento.

O procedimento consistiu em:

1. Criar um banco de dados temporário.
2. Direcionar a configuração do backend para esse banco.
3. Aplicar todas as migrations.
4. Verificar a ausência de usuários.
5. Executar o Bootstrap administrativo.
6. Confirmar a criação do usuário.
7. Validar a autenticação diretamente pela camada de service.
8. Verificar o isolamento em relação ao banco de desenvolvimento.
9. Remover o banco temporário.

O procedimento confirmou que a estrutura do banco e o primeiro usuário administrativo podem ser criados sem depender de dados preexistentes.

A autenticação no banco temporário foi validada diretamente pelo AuthService, não por uma instância HTTP separada.

## 16. Validação das migrations

As migrations existentes foram aplicadas sequencialmente em um banco de dados limpo.

| Revisão | Finalidade |
|---|---|
| 1e2becfa0379 | Criação da tabela users |
| fedd497a4541 | Criação da tabela services |
| cef3601f9126 | Criação da tabela customers |
| 35931785b1f5 | Criação da tabela business_hours |
| 9c3616b80d1b | Criação da tabela appointments |

A revisão atual do backend nesta etapa é:

```text
9c3616b80d1b
```

A aplicação das migrations até a revisão head foi validada.

Os procedimentos de downgrade e recuperação de migrations ainda deverão receber testes específicos.

## 17. Validações de segurança

| ID | Cenário | Resultado esperado |
|---|---|---|
| T-SEC-001 | Armazenamento de senhas | Utilização de hash Argon2 |
| T-SEC-002 | Exposição de senha nas respostas | Senha não retornada |
| T-SEC-003 | Exposição de hash nas respostas | Hash não retornado |
| T-SEC-004 | Acesso a endpoints protegidos sem token | HTTP 401 |
| T-SEC-005 | Acesso com token inválido | HTTP 401 |
| T-SEC-006 | Acesso de usuário inativo | HTTP 401 |
| T-SEC-007 | Acesso de usuário excluído | HTTP 401 |
| T-SEC-008 | Versionamento do arquivo .env | Arquivo ignorado pelo Git |
| T-SEC-009 | Configuração da chave JWT | Definida por variável de ambiente |
| T-SEC-010 | Criação administrativa pública | Endpoint inexistente |
| T-SEC-011 | Erros de validação de senha | Valores sensíveis não expostos |
| T-SEC-012 | Consulta anônima de dados de clientes | HTTP 401 |
| T-SEC-013 | Criação anônima de agendamento | HTTP 401 |
| T-SEC-014 | Cancelamento anônimo de agendamento | HTTP 401 |

Essas verificações não substituem uma auditoria de segurança ou testes especializados de vulnerabilidades.

## 18. Testes de regressão

Sempre que uma funcionalidade existente for modificada, recomenda-se executar novamente os testes relacionados.

| Alteração | Módulos que devem ser verificados |
|---|---|
| Usuários | Users e Auth |
| Autenticação | Auth e endpoints protegidos |
| Clientes | Customers e Appointments |
| Serviços | Services, Appointments e Availability |
| Horários de funcionamento | Business Hours, Appointments e Availability |
| Agendamentos | Appointments, Availability e Booking |
| Cancelamentos | Appointments e Availability |
| Configuração do banco | Todos os módulos persistidos |
| Tratamento de exceções | Todos os endpoints |
| Migrations | Infraestrutura e persistência |

## 19. Teste de aceitação

O seguinte roteiro representa uma verificação funcional do fluxo principal da aplicação.

| Ordem | Operação | Resultado esperado |
|---:|---|---|
| 1 | Iniciar os containers | Ambiente disponível |
| 2 | Aplicar as migrations | Banco estruturado |
| 3 | Criar administrador | Usuário disponível |
| 4 | Realizar login | Token JWT |
| 5 | Cadastrar serviço | Serviço ativo |
| 6 | Configurar expediente | Período ativo |
| 7 | Consultar serviços públicos | Serviço retornado |
| 8 | Consultar disponibilidade | Horários disponíveis |
| 9 | Criar cliente e agendamento | Agendamento registrado |
| 10 | Consultar agendamentos futuros | Registro encontrado |
| 11 | Tentar agendar no mesmo horário | HTTP 409 |
| 12 | Consultar disponibilidade | Horário ocupado |
| 13 | Cancelar agendamento | Status CANCELLED |
| 14 | Consultar disponibilidade | Horário liberado |
| 15 | Consultar histórico | Agendamento cancelado preservado |

Esse roteiro deverá ser utilizado na validação final do backend e poderá ser reutilizado nos testes de integração com o frontend.

## 20. Testes automatizados futuros

A implementação de testes automatizados deverá ocorrer de maneira incremental.

### 20.1. Ferramentas propostas

| Ferramenta | Finalidade |
|---|---|
| pytest | Execução e organização dos testes |
| pytest-cov | Medição de cobertura |
| HTTPX | Testes de requisições HTTP |
| FastAPI TestClient | Testes dos endpoints |
| PostgreSQL de testes | Validação da persistência e concorrência |

Essas ferramentas representam uma proposta de evolução e não fazem parte da suíte de testes atual.

### 20.2. Estrutura proposta

```text
backend/
├── app/
├── tests/
│   ├── unit/
│   │   ├── identity/
│   │   ├── catalog/
│   │   └── scheduling/
│   ├── integration/
│   │   ├── repositories/
│   │   ├── api/
│   │   └── concurrency/
│   ├── conftest.py
│   └── __init__.py
└── requirements.txt
```

A estrutura deverá ser revisada no momento da implementação.

### 20.3. Prioridades

A automação deverá priorizar:

1. Autenticação e segurança.
2. Validação de agendamentos.
3. Sobreposição de horários.
4. Controle de concorrência.
5. Cadastro integrado e rollback.
6. Disponibilidade.
7. Cancelamentos.
8. Persistência e integridade referencial.

## 21. Cenários complementares pendentes

Os seguintes cenários deverão receber validações adicionais:

| Categoria | Cenário |
|---|---|
| Migrations | Downgrade e reaplicação |
| Bootstrap | Verificação explícita dos códigos de saída |
| Concorrência | Cadastro simultâneo de clientes por diferentes endpoints |
| Concorrência | Testes com maior quantidade de operações simultâneas |
| Disponibilidade | Horários decorridos no dia atual |
| Disponibilidade | Múltiplos períodos ativos no mesmo dia |
| Disponibilidade | Serviço com duração superior ao período |
| Datas | Valores extremos e limites suportados |
| Fuso horário | Configurações alternativas e transições de horário |
| Segurança | Revogação individual de tokens |
| Segurança | Limitação de tentativas de autenticação |
| Desempenho | Consultas com grande quantidade de registros |
| Infraestrutura | Backup e restauração do banco |
| Frontend | Integração com os endpoints |
| Chatbot | Integração e autorização das operações |

Alguns desses cenários correspondem a funcionalidades ainda não implementadas.

## 22. Critérios de aceitação do backend

Para considerar o backend funcional dentro do escopo acadêmico, devem ser atendidos os seguintes critérios:

- Ambiente Docker operacional.
- Banco de dados disponível.
- Migrations aplicáveis em uma instalação limpa.
- Criação administrativa disponível.
- Autenticação funcional.
- Gerenciamento de usuários.
- Gerenciamento de clientes.
- Gerenciamento de serviços.
- Configuração do expediente.
- Criação de agendamentos.
- Prevenção de sobreposição.
- Consulta de disponibilidade.
- Cancelamento de agendamentos.
- Preservação do histórico.
- Proteção dos endpoints administrativos.
- Documentação técnica disponível.

## 23. Situação atual dos testes

| Categoria | Situação |
|---|---|
| Infraestrutura | Validações realizadas |
| Usuários | Validações manuais realizadas |
| Autenticação | Validações manuais realizadas |
| Clientes | Validações manuais realizadas |
| Serviços | Validações manuais realizadas |
| Horários de funcionamento | Validações manuais realizadas |
| Agendamentos | Validações manuais realizadas |
| Concorrência | Validações programáticas realizadas |
| Cadastro integrado | Validações realizadas |
| Disponibilidade | Validações realizadas |
| Bootstrap | Validações realizadas |
| Instalação em banco limpo | Validação realizada |
| Testes automatizados | Pendente |
| Cobertura de código | Não mensurada |
| Testes de carga | Pendente |
| Auditoria de segurança | Pendente |
| Integração com frontend | Pendente |

As tabelas de resultados esperados constituem um catálogo de cenários para reprodução e regressão. Não representam, isoladamente, evidência de execução individual de todos os casos.

As tabelas de resultados observados registram verificações realizadas durante o desenvolvimento.

Os resultados obtidos demonstram o funcionamento das principais operações do backend nos cenários avaliados, sem representar garantia de ausência de defeitos ou certificação para ambientes de produção.

## 24. Documentação relacionada

- [README](../README.md)
- [Arquitetura](architecture.md)
- [Regras de negócio](business-rules.md)
- [Referência da API](api.md)