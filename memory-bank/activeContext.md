# Active Context

## Foco Atual
Fase 1: ambiente local via Docker Compose e início do `apps/core-api` (Java 21 + Spring Boot + Flyway + JWT + Upload MinIO/S3).

## Concluído Recentemente (PR #3 — Infra Docker)
- `infra/docker/postgres/init.sql`: habilita `pgvector` automaticamente no primeiro boot.
- Redis com autenticação (comando `--requirepass` + `REDIS_PASSWORD`).
- RabbitMQ com `RABBITMQ_USER`/`RABBITMQ_PASS` (rename de `RABBITMQ_DEFAULT_*`), propagado aos apps.
- Serviço `minio` (S3 local) + volume `minio_data`; vars `MINIO_*` adicionadas ao `core-api`.
- `.env.example` alinhado (Postgres/Redis/RabbitMQ/MinIO) e `.env` local criado (gitignored).
- Configs de apps atualizadas por consistência: `application.yml` (core-api) e `core/config.py` (ai-service).

## Próximos Passos Imediatos
1. Validar `docker compose up -d` (Postgres pgvector, Redis, RabbitMQ, MinIO).
2. Bootstrap do `apps/core-api` com a primeira migration Flyway (`V1__create_users_and_documents.sql`).
3. Implementar autenticação JWT e upload seguro com evento `DocumentUploaded`.