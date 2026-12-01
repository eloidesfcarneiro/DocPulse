# Active Context

## Foco Atual
Fase 1: Subir ambiente local com Docker Compose e iniciar o `apps/core-api` (Java 21 + Spring Boot + Flyway + JWT + Upload MinIO/S3).

## Próximos Passos Imediatos
1. Validar `docker compose up -d` (Postgres pgvector, Redis, RabbitMQ, MinIO).
2. Bootstrap do `apps/core-api` com primeira migration Flyway (`V1__create_users_and_documents.sql`).
3. Implementar autenticação JWT e upload seguro com evento `DocumentUploaded`.