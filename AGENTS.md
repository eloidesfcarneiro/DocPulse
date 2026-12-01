# DocPulse — Instruções para Agentes de Código

## Visão Geral
Monorepo de uma plataforma SaaS de análise inteligente de documentos com arquitetura políglota:
- `apps/core-api`: Java 21+ / Spring Boot (autenticação, usuários, upload S3/MinIO, mensageria RabbitMQ, PostgreSQL).
- `apps/ai-service`: Python 3.12+ / FastAPI / `uv` (consumo da fila, embeddings, RAG com `pgvector`, Redis, LLMs).
- `apps/web`: TypeScript + React (ou Angular com Signals).
- `infra/`: Docker, Terraform (AWS), Kubernetes e Observabilidade (OpenTelemetry, Prometheus, Grafana).

## Fluxo de Trabalho Obrigatório
1. Antes de alterar código, leia `memory-bank/activeContext.md` e `memory-bank/progress.md`.
2. Sempre planeje mudanças maiores antes de sair editando arquivos (use **Plan Mode** primeiro).
3. Faça alterações pequenas, focadas na tarefa atual, sem refatorações não solicitadas.
4. Após implementar, rode os testes/linters do módulo alterado antes de encerrar.
5. Nunca leia, imprima ou commite arquivos `.env`, chaves privadas ou credenciais reais.

## Comandos Úteis
- Infra local: `docker compose up -d`
- Core API (Java): `cd apps/core-api && ./mvnw test`
- AI Service (Python): `cd apps/ai-service && uv run pytest && uv run ruff check .`
- Web (TS): `cd apps/web && npm run lint && npm test`