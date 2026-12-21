# Publicação do Barber App

Use um diretório exclusivo no servidor. O arquivo `compose.prod.yaml` usa um banco separado, executa as migrations ao iniciar a API e mantém as portas acessíveis apenas no próprio servidor.

1. Copie `.env.example` para `.env` no servidor e restrinja a leitura com `chmod 600 .env`. Configure credenciais novas para o banco, `SECRET_KEY` e `CHATBOT_API_KEY`. Não reutilize os segredos locais.
2. Adicione `APP_ORIGIN` com a origem HTTPS exata, por exemplo `APP_ORIGIN=https://barber.potencialtechnology.com`. Verifique o DNS e a disponibilidade das portas locais 3103 e 8103.
3. Execute `docker compose -f compose.prod.yaml up -d --build`. Aguarde `curl -f http://127.0.0.1:8103/health` responder e execute `docker compose -f compose.prod.yaml exec backend python -m app.scripts.create_admin` na primeira instalação.
4. No proxy reverso, use um host exclusivo com certificado TLS válido. Encaminhe o painel para `http://127.0.0.1:3103` e apenas o prefixo `/api/v1/` para `http://127.0.0.1:8103` preservando o caminho. Mantenha `/api/auth/` e `/api/admin/` no Next.js. Preserve os cabeçalhos Host e X-Forwarded-Proto.
5. Confira o login, a listagem pública em `/api/v1/services/` e o bloqueio das rotas privadas sem credenciais antes de divulgar o link. Use dados fictícios para a demonstração.

## Instalação no domínio da Potencial Technology

Use `APP_ORIGIN=https://potencialtechnology.com` e `NEXT_PUBLIC_BASE_PATH=/barber` no arquivo de ambiente antes do build. Inclua [a configuração de proxy](../deploy/barber.nginx.conf) no bloco HTTPS do domínio, valide com `nginx -t` e recarregue o Nginx. O painel fica em [Barber App](https://potencialtechnology.com/barber) e a base do bot em `https://potencialtechnology.com/barber/api/v1`.
