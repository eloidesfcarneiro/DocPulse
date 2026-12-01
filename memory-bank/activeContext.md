# Active Context

## Foco Atual
Fase 1: ambiente local de infra validado. Próximo passo: `apps/core-api` (Spring Boot + Flyway + JWT + upload MinIO/S3).

## Concluído Recentemente (PR #1 — Ambiente local de infra)
- `docker-compose.yml` escopado a **apenas** 4 serviços de infra: PostgreSQL/pgvector, Redis, RabbitMQ e MinIO (apps/observabilidade saíram para PRs futuras).
- Portas publicadas somente em `127.0.0.1` (localhost).
- Redis com senha (`--requirepass`) e healthcheck sem expor credencial (env `REDISCLI_AUTH`).
- MinIO: imagens oficiais indisponíveis (Docker Hub removido; Quay nega pull anônimo desde 10/2026) → imagem **Chainguard** fixada por digest `cgr.dev/chainguard/minio@sha256:fdbc0d5b…`.
- `docs/LOCAL_SETUP.md` criado (setup, buckets, portas, host vs container, parada sem perda de dados).
- Validado: `docker compose up -d` → postgres/redis/rabbitmq `healthy`, MinIO up; extensão `vector` confirmada no Postgres.

## Próximos Passos Imediatos
1. Criar o bucket privado `docpulse-documents` (manual, console MinIO http://localhost:9001).
2. Bootstrap do `apps/core-api` (Java 21 + Spring Boot) com a primeira migration Flyway.
3. Autenticação JWT e upload seguro (evento `DocumentUploaded`).
