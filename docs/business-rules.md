# Regras de Negócio — Barber App

## 1. Objetivo

Este documento descreve as regras de negócio implementadas no Barber App, estabelecendo uma referência para o desenvolvimento, a manutenção, os testes e as futuras integrações do sistema.

## 2. Identificação das regras

Cada regra possui um identificador único, composto pelo prefixo RN, pela categoria e por uma sequência numérica.

| Prefixo | Categoria |
|---|---|
| RN-GER | Regras gerais |
| RN-USR | Usuários administrativos |
| RN-AUT | Autenticação |
| RN-CLI | Clientes |
| RN-SRV | Serviços |
| RN-EXP | Horários de funcionamento |
| RN-AGE | Agendamentos |
| RN-DIS | Disponibilidade |
| RN-CAN | Cancelamentos |
| RN-INT | Integridade e concorrência |

## 3. Regras gerais

| Identificador | Regra |
|---|---|
| RN-GER-001 | O sistema atende uma única barbearia. |
| RN-GER-002 | A barbearia possui uma agenda única de atendimento. |
| RN-GER-003 | Apenas um atendimento pode ocupar determinado intervalo de tempo. |
| RN-GER-004 | Usuários administrativos e clientes são entidades distintas. |
| RN-GER-005 | O fuso horário da barbearia deve ser configurável. |
| RN-GER-006 | Os instantes dos agendamentos devem ser tratados internamente em UTC. |
| RN-GER-007 | As regras de negócio devem ser centralizadas no backend. |

## 4. Usuários administrativos

| Identificador | Regra |
|---|---|
| RN-USR-001 | Todo usuário deve possuir nome, e-mail e senha. |
| RN-USR-002 | O nome deve possuir entre 2 e 150 caracteres. |
| RN-USR-003 | O e-mail deve ser válido e único. |
| RN-USR-004 | O e-mail deve ser normalizado para letras minúsculas e sem espaços nas extremidades. |
| RN-USR-005 | A senha deve possuir entre 8 e 128 caracteres. |
| RN-USR-006 | A senha deve ser armazenada exclusivamente como hash. |
| RN-USR-007 | O telefone é opcional. |
| RN-USR-008 | Quando informado, o telefone deve seguir o formato internacional aceito pela aplicação. |
| RN-USR-009 | Novos usuários são criados como ativos. |
| RN-USR-010 | Usuários podem ser ativados e desativados. |
| RN-USR-011 | A exclusão de usuários deve ser lógica. |
| RN-USR-012 | Usuários excluídos logicamente podem ser restaurados. |
| RN-USR-013 | Usuários excluídos continuam reservando seus respectivos e-mails. |
| RN-USR-014 | O hash da senha não deve ser exposto nas respostas da API. |
| RN-USR-015 | A criação do primeiro administrador deve ocorrer por meio do Bootstrap administrativo. |
| RN-USR-016 | O sistema não deve possuir credenciais administrativas predefinidas. |
| RN-USR-017 | O Bootstrap deve exigir a confirmação da senha. |

## 5. Autenticação

| Identificador | Regra |
|---|---|
| RN-AUT-001 | A autenticação deve ocorrer mediante e-mail e senha. |
| RN-AUT-002 | A autenticação bem-sucedida deve gerar um token JWT. |
| RN-AUT-003 | O token deve possuir prazo de expiração configurável. |
| RN-AUT-004 | Usuários desativados não podem realizar login. |
| RN-AUT-005 | Usuários excluídos logicamente não podem realizar login. |
| RN-AUT-006 | Endpoints protegidos devem exigir um token válido. |
| RN-AUT-007 | A validade do token não substitui a verificação do estado atual do usuário. |
| RN-AUT-008 | Usuários desativados ou excluídos devem ter seu acesso bloqueado mesmo quando possuem um token ainda válido. |
| RN-AUT-009 | Todos os usuários autenticados possuem acesso administrativo no escopo atual. |
| RN-AUT-010 | A consulta pública de serviços ativos não exige autenticação. |
| RN-AUT-011 | A consulta de disponibilidade não exige autenticação. |
| RN-AUT-012 | A criação, consulta e cancelamento de agendamentos exigem autenticação. |
| RN-AUT-013 | Falhas de autenticação não devem revelar se o e-mail informado está cadastrado. |

## 6. Clientes

| Identificador | Regra |
|---|---|
| RN-CLI-001 | Todo cliente deve possuir nome e e-mail. |
| RN-CLI-002 | O nome deve possuir entre 2 e 150 caracteres. |
| RN-CLI-003 | O e-mail deve ser válido e único. |
| RN-CLI-004 | O e-mail deve ser normalizado para letras minúsculas e sem espaços nas extremidades. |
| RN-CLI-005 | O telefone é opcional. |
| RN-CLI-006 | Diferentes clientes podem possuir o mesmo telefone. |
| RN-CLI-007 | Quando informado, o telefone deve seguir o formato internacional aceito pela aplicação. |
| RN-CLI-008 | Novos clientes são criados como ativos. |
| RN-CLI-009 | Clientes podem ser ativados e desativados. |
| RN-CLI-010 | Clientes desativados não podem receber novos agendamentos. |
| RN-CLI-011 | Clientes não possuem credenciais de autenticação. |
| RN-CLI-012 | Clientes são preservados para manter o histórico de agendamentos. |

### 6.1. Identificação do cliente

O e-mail é utilizado como identificador único de negócio do cliente.

O telefone não possui restrição de unicidade, permitindo que diferentes clientes compartilhem um número de contato.

O identificador técnico de cada cliente é um UUID.

## 7. Serviços

| Identificador | Regra |
|---|---|
| RN-SRV-001 | Todo serviço deve possuir nome, duração e preço. |
| RN-SRV-002 | O nome deve possuir entre 2 e 150 caracteres. |
| RN-SRV-003 | A descrição é opcional. |
| RN-SRV-004 | A duração deve ser expressa em minutos inteiros. |
| RN-SRV-005 | A duração deve ser superior a zero. |
| RN-SRV-006 | O preço deve ser maior ou igual a zero. |
| RN-SRV-007 | O preço deve possuir precisão monetária de até duas casas decimais. |
| RN-SRV-008 | Novos serviços são criados como ativos. |
| RN-SRV-009 | Serviços podem ser ativados e desativados. |
| RN-SRV-010 | Serviços desativados não podem receber novos agendamentos. |
| RN-SRV-011 | A listagem pública deve apresentar somente serviços ativos. |
| RN-SRV-012 | A administração pode consultar serviços ativos e inativos. |
| RN-SRV-013 | Serviços são preservados para manter o histórico de agendamentos. |
| RN-SRV-014 | Alterações posteriores no preço ou na duração de um serviço não modificam os valores registrados nos agendamentos existentes. |

## 8. Horários de funcionamento

| Identificador | Regra |
|---|---|
| RN-EXP-001 | O horário de funcionamento deve ser configurável por dia da semana. |
| RN-EXP-002 | Os dias da semana devem ser representados por números inteiros de 0 a 6. |
| RN-EXP-003 | Um dia pode possuir múltiplos períodos de funcionamento. |
| RN-EXP-004 | O horário de abertura deve ser anterior ao horário de fechamento. |
| RN-EXP-005 | Um período não pode atravessar a meia-noite. |
| RN-EXP-006 | Períodos ativos do mesmo dia não podem se sobrepor. |
| RN-EXP-007 | Períodos consecutivos são permitidos. |
| RN-EXP-008 | Períodos podem ser ativados e desativados. |
| RN-EXP-009 | Períodos desativados não devem ser considerados na disponibilidade. |
| RN-EXP-010 | A reativação de um período deve respeitar as regras de sobreposição. |
| RN-EXP-011 | Dias sem períodos ativos são considerados fechados. |
| RN-EXP-012 | Os horários de funcionamento devem ser interpretados no fuso horário da barbearia. |

### 8.1. Representação dos dias da semana

| Valor | Dia |
|---|---|
| 0 | Segunda-feira |
| 1 | Terça-feira |
| 2 | Quarta-feira |
| 3 | Quinta-feira |
| 4 | Sexta-feira |
| 5 | Sábado |
| 6 | Domingo |

### 8.2. Exemplo de funcionamento

Uma barbearia pode configurar os seguintes períodos para segunda-feira:

| Abertura | Fechamento |
|---|---|
| 09:00 | 12:00 |
| 13:00 | 19:00 |

Nesse cenário, o intervalo entre 12:00 e 13:00 não está disponível para novos agendamentos.

## 9. Agendamentos

| Identificador | Regra |
|---|---|
| RN-AGE-001 | Todo agendamento deve estar associado a um cliente. |
| RN-AGE-002 | Todo agendamento deve estar associado a um serviço. |
| RN-AGE-003 | O cliente deve estar ativo no momento da criação. |
| RN-AGE-004 | O serviço deve estar ativo no momento da criação. |
| RN-AGE-005 | O horário inicial deve possuir informação de fuso horário. |
| RN-AGE-006 | O horário inicial deve estar no futuro. |
| RN-AGE-007 | O horário final deve ser calculado com base na duração do serviço. |
| RN-AGE-008 | O horário final deve ser posterior ao horário inicial. |
| RN-AGE-009 | O agendamento deve estar integralmente contido em um único período ativo de funcionamento. |
| RN-AGE-010 | Não é permitido agendar em dias fechados. |
| RN-AGE-011 | Não é permitido agendar durante intervalos de funcionamento. |
| RN-AGE-012 | Não é permitido criar agendamentos sobrepostos a outros agendamentos não cancelados. |
| RN-AGE-013 | Agendamentos consecutivos são permitidos. |
| RN-AGE-014 | A duração do serviço deve ser registrada no momento do agendamento. |
| RN-AGE-015 | O preço do serviço deve ser registrado no momento do agendamento. |
| RN-AGE-016 | Novos agendamentos devem possuir o status SCHEDULED. |
| RN-AGE-017 | O agendamento pode possuir observações opcionais. |
| RN-AGE-018 | O agendamento deve registrar sua origem. |
| RN-AGE-019 | A consulta de agendamentos futuros deve considerar somente registros SCHEDULED com início igual ou posterior ao instante da consulta. |
| RN-AGE-020 | A consulta de agendamentos futuros pode ser filtrada por cliente e data. |
| RN-AGE-021 | Agendamentos cancelados devem permanecer disponíveis no histórico. |

### 9.1. Status dos agendamentos

| Status | Descrição |
|---|---|
| SCHEDULED | Agendamento registrado |
| CANCELLED | Agendamento cancelado |
| COMPLETED | Atendimento concluído |
| NO_SHOW | Cliente não compareceu |

Os estados COMPLETED e NO_SHOW estão previstos no modelo de dados, mas ainda não possuem fluxos de atualização implementados.

### 9.2. Origem dos agendamentos

| Origem | Descrição |
|---|---|
| MANUAL | Agendamento registrado por operação administrativa |
| WEB | Agendamento originado de uma interface web |
| CHATBOT | Agendamento originado de um chatbot |

Atualmente, os endpoints de criação utilizam a origem MANUAL.

As origens WEB e CHATBOT estão previstas para futuras integrações.

### 9.3. Agendamentos consecutivos

Considere um agendamento das 09:00 às 09:40.

| Novo agendamento | Resultado |
|---|---|
| 09:20 às 10:00 | Não permitido |
| 09:39 às 10:00 | Não permitido |
| 09:40 às 10:00 | Permitido |
| 10:00 às 10:40 | Permitido |

Os resultados pressupõem que as demais regras de negócio sejam atendidas.

### 9.4. Cadastro integrado de cliente e agendamento

| Identificador | Regra |
|---|---|
| RN-AGE-022 | O sistema deve permitir criar um cliente e seu agendamento em uma única operação. |
| RN-AGE-023 | O e-mail deve ser utilizado para identificar clientes previamente cadastrados. |
| RN-AGE-024 | Quando o cliente já existir e estiver ativo, seu cadastro deve ser reutilizado. |
| RN-AGE-025 | A reutilização do cadastro não deve modificar automaticamente os dados existentes. |
| RN-AGE-026 | Quando informado, o telefone deve corresponder ao telefone do cliente existente. |
| RN-AGE-027 | A ausência de telefone na requisição não impede a reutilização de um cliente existente. |
| RN-AGE-028 | Caso a criação do agendamento falhe, um novo cliente criado na mesma operação não deve ser persistido. |

## 10. Disponibilidade

| Identificador | Regra |
|---|---|
| RN-DIS-001 | A consulta deve receber o identificador do serviço e a data desejada. |
| RN-DIS-002 | O serviço consultado deve existir. |
| RN-DIS-003 | O serviço consultado deve estar ativo. |
| RN-DIS-004 | A duração do serviço deve ser considerada no cálculo dos horários disponíveis. |
| RN-DIS-005 | Somente períodos ativos de funcionamento devem ser considerados. |
| RN-DIS-006 | Agendamentos não cancelados devem bloquear seus respectivos intervalos. |
| RN-DIS-007 | Agendamentos cancelados não devem bloquear horários. |
| RN-DIS-008 | Horários passados ou iguais ao instante atual não devem ser apresentados. |
| RN-DIS-009 | Datas anteriores ao dia atual devem retornar uma lista vazia de horários. |
| RN-DIS-010 | Dias fechados devem retornar uma lista vazia de horários. |
| RN-DIS-011 | Cada horário disponível deve comportar integralmente a duração do serviço dentro de um único período de funcionamento. |
| RN-DIS-012 | Os horários candidatos devem ser gerados em intervalos de 10 minutos, a partir da abertura de cada período. |
| RN-DIS-013 | Os horários disponíveis devem ser apresentados em ordem cronológica. |
| RN-DIS-014 | Os horários retornados devem utilizar o fuso horário da barbearia. |
| RN-DIS-015 | A consulta de disponibilidade não representa uma reserva de horário. |
| RN-DIS-016 | A disponibilidade deve ser revalidada no momento da criação do agendamento. |

### 10.1. Exemplo de disponibilidade

Considerando um período de funcionamento das 09:00 às 10:00, sem agendamentos existentes, para um serviço com duração de 40 minutos:

| Início | Término |
|---|---|
| 09:00 | 09:40 |
| 09:10 | 09:50 |
| 09:20 | 10:00 |

O exemplo pressupõe uma data futura.

O intervalo de 10 minutos é utilizado para gerar sugestões de horários. A criação direta de agendamentos não exige que o horário inicial esteja alinhado a esse intervalo.

## 11. Cancelamentos

| Identificador | Regra |
|---|---|
| RN-CAN-001 | Somente agendamentos com status SCHEDULED podem ser cancelados. |
| RN-CAN-002 | Agendamentos iniciados ou passados não podem ser cancelados. |
| RN-CAN-003 | O cancelamento deve alterar o status para CANCELLED. |
| RN-CAN-004 | O cancelamento deve registrar a data e a hora da operação. |
| RN-CAN-005 | Agendamentos cancelados não devem ser excluídos fisicamente. |
| RN-CAN-006 | O cancelamento deve liberar o intervalo anteriormente ocupado. |
| RN-CAN-007 | O cancelamento pode ser realizado pelo identificador do agendamento. |
| RN-CAN-008 | O cancelamento pode ser realizado pelo telefone do cliente associado e pelo horário inicial do agendamento. |
| RN-CAN-009 | O cancelamento por telefone deve considerar somente agendamentos SCHEDULED. |
| RN-CAN-010 | O cancelamento exige autenticação. |

## 12. Integridade e concorrência

| Identificador | Regra |
|---|---|
| RN-INT-001 | As entidades devem possuir identificadores UUID. |
| RN-INT-002 | As entidades devem registrar suas datas de criação e atualização. |
| RN-INT-003 | A integridade referencial deve ser preservada entre clientes, serviços e agendamentos. |
| RN-INT-004 | Operações compostas devem ser executadas atomicamente. |
| RN-INT-005 | Falhas em operações compostas não devem resultar em persistência parcial. |
| RN-INT-006 | Operações concorrentes de criação de agendamentos devem utilizar mecanismos de bloqueio transacional. |
| RN-INT-007 | Alterações nos horários de funcionamento devem compartilhar o mecanismo de bloqueio utilizado pela agenda. |
| RN-INT-008 | A validação de sobreposição deve ocorrer dentro da transação protegida pelo bloqueio. |
| RN-INT-009 | As restrições de unicidade devem ser complementadas por restrições no banco de dados. |
| RN-INT-010 | As respostas de erro não devem expor senhas ou outros valores sensíveis recebidos durante a validação. |

## 13. Decisões e limitações do escopo atual

O sistema foi desenvolvido considerando uma única barbearia e uma agenda compartilhada.

As seguintes funcionalidades não estão implementadas:

- Gerenciamento individual de barbeiros.
- Agendamentos simultâneos.
- Gerenciamento de múltiplas unidades.
- Agendamentos com múltiplos serviços.
- Controle granular de permissões.
- Reagendamento.
- Registro de conclusão do atendimento.
- Registro automático de não comparecimento.
- Configuração de feriados e exceções por data.
- Pagamentos.
- Controle de estoque.
- Notificações automáticas.
- Integração com chatbot.

### 13.1. Pontos para evolução

Algumas políticas ainda precisam ser definidas ou aprimoradas:

- Tratamento de agendamentos existentes após alterações no expediente.
- Prazo mínimo de antecedência para agendamento e cancelamento.
- Limite máximo de antecedência para agendamentos.
- Configuração administrativa do intervalo de geração de horários.
- Revogação individual de tokens de autenticação.
- Agendamento público com mecanismos adequados de segurança.

Esses pontos não devem ser considerados regras implementadas.

## 14. Documentação relacionada

- [README](../README.md)
- [Arquitetura](architecture.md)
- [Referência da API](api.md)
- [Testes e validações](testing.md)