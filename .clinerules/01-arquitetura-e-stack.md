# Regras de Arquitetura e Stack

- Respeite a separação de responsabilidades do monorepo:
  - `apps/core-api` (Java): dono das regras transacionais, usuários, autenticação e tabela `documents`.
  - `apps/ai-service` (Python): dono de extração de texto, chunking, embeddings, RAG e chamadas a LLMs.
  - `apps/web` (TypeScript): interface do usuário, consome apenas APIs HTTP documentadas.
- Comunicação entre `core-api` e `ai-service` para processamento pesado deve ser **assíncrona via RabbitMQ** (fila `documents.uploaded`), nunca síncrona bloqueante.
- Todas as mudanças de schema no PostgreSQL devem ser feitas via **migrations Flyway** (nunca `ddl-auto: update` em produção).
- Toda decisão arquitetural relevante deve gerar ou atualizar um ADR em `docs/adr/`.