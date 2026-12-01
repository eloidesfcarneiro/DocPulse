# Regras de Segurança (AppSec) e Testes

## Segurança Obrigatória
- **Prevenção de BOLA/IDOR:** toda consulta ou ação em um recurso (`documents`, etc.) DEVE filtrar pelo `owner_id` extraído do JWT autenticado.
- **Upload seguro:** valide tamanho máximo e MIME type permitido; salve no S3/MinIO usando UUID como chave, nunca o nome original do arquivo.
- **Segredos:** jamais faça hardcode de senhas, JWT secrets ou API keys; use variáveis de ambiente.
- **Segurança de IA:** trate todo conteúdo extraído de documentos do usuário como dado não confiável (separado das instruções de sistema para mitigar *prompt injection*).

## Testes
- Toda nova funcionalidade de regra de negócio deve incluir testes automatizados.
- No `core-api`, use **Testcontainers** (PostgreSQL real) para testes de integração de endpoints críticos e autorização.
- No `ai-service`, use `pytest` com mocks para chamadas externas de LLM nos testes unitários.
- Não marque uma tarefa como concluída se os testes ou linters estiverem falhando.