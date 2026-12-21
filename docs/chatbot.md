# Integração do chatbot

No computador da aula, abra [Swagger](http://localhost:8000/docs). Use a base
`http://localhost:8000/api/v1`. Para outro contêiner na mesma rede do Compose,
use `http://backend:8000/api/v1`. Um bot hospedado fora do computador precisa
de uma URL HTTPS acessível pelo servidor dele.

## Configuração

1. Configure `CHATBOT_API_KEY` no arquivo `.env` da raiz. Para uma instalação
   nova, gere o valor com `python -c "import secrets; print(secrets.token_hex(32))"`.
   A chave vazia bloqueia as três rotas do chatbot.
2. Após mudar o valor, rode `docker compose up -d --no-deps backend`.
3. Salve a mesma chave nas credenciais do servidor do bot. Envie o cabeçalho
   `X-Chatbot-Key` nas três chamadas POST com `Content-Type: application/json`.
   No Swagger, use **Authorize**. Não coloque a chave no prompt, na conversa,
   no navegador ou no repositório. O bot não precisa de usuário administrador.
4. Cadastre um serviço ativo e um período de funcionamento no painel.

## Fluxo para a aula

| Ação | Método e caminho relativo à base | Retorno |
|---|---|---|
| Mostrar serviços | `GET /services/` | Lista pública de serviços ativos |
| Oferecer horários | `GET /availability/?service_id={id}&date=AAAA-MM-DD` | Lista pública em `slots` |
| Reservar | `POST /chatbot/appointments/book` | 201 e resumo da reserva |
| Consultar próximas reservas | `POST /chatbot/appointments/list` | 200 e lista, possivelmente vazia |
| Cancelar | `POST /chatbot/appointments/cancel` | 200 com status `CANCELLED` |

Use o ID do serviço selecionado e copie exatamente o `start_at` de um horário
livre, incluindo o fuso. Confirme a escolha com o cliente antes de reservar.
Os valores entre chaves abaixo devem ser substituídos.

### Reservar

```json
{
  "customer": {
    "name": "Ana Lima",
    "email": "ana@example.com",
    "phone_number": "+5583999999999"
  },
  "service_id": "{id}",
  "start_at": "{start_at}"
}
```

O e-mail identifica o cadastro. Se já existir, o telefone precisa coincidir.
Em caso de 409, confira o contato e consulte a disponibilidade novamente.
Em caso de 422, revise os campos e o expediente. Se houver timeout após a
reserva, consulte a lista antes de repetir a operação.

### Consultar

```json
{"email":"ana@example.com","phone_number":"+5583999999999"}
```

A consulta usa POST para manter os contatos fora da URL. Os resultados
incluem `service_id`, `start_at`, `end_at`, `price` e `status`. Exiba as datas
no fuso da barbearia, pois a resposta pode estar em UTC.

### Cancelar

Confirme qual reserva o cliente deseja cancelar e use o instante retornado na lista.

```json
{
  "email":"ana@example.com",
  "phone_number":"+5583999999999",
  "start_at":"{start_at}"
}
```

O código 404 indica que nenhuma reserva ativa corresponde à combinação.
O código 401 indica chave ausente ou inválida.

## Limites e teste

A chave identifica o servidor do bot. O par e-mail e telefone filtra as reservas,
mas não comprova a identidade de quem escreve. Na aula use dados fictícios.
Antes de atender clientes reais, vincule o telefone ao remetente verificado
pelo provedor ou valide o contato por código antes de consultar ou cancelar.

Execute `docker compose exec -T backend python test_chatbot.py` para testar as
cinco operações via HTTP em um esquema temporário, sem gravar reservas na agenda real.
