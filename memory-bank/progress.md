# Progress

## Concluído
- [x] Estrutura inicial do monorepo, `README.md`, `docs/ROADMAP.md`, `docs/SECURITY_CHECKLIST.md` e ADRs 0001/0002.
- [x] CI base em `.github/workflows/` (core-api, ai-service, web).
- [x] Ambiente local (`docker-compose.yml`): Postgres/pgvector (com `init.sql`), Redis (senha), RabbitMQ (credenciais) e MinIO (S3 local) — PR #3.

## Em Andamento
- [ ] Validação do `docker compose up -d` (requer Docker disponível no ambiente).
- [ ] `apps/core-api` (Fase 1): Flyway, JWT, upload seguro.

## Próximas Fases
- [ ] Fase 2: validação dos Dockerfiles multi-stage, Terraform na AWS.
- [ ] Fase 3: DevSecOps (Trivy/Sonar) e Observabilidade (OpenTelemetry/Grafana).
- [ ] Fase 4: `apps/ai-service` (Python/FastAPI/RAG/Evals).