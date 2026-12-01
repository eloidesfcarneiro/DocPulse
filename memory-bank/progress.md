# Progress

## Concluído
- [x] Estrutura inicial do monorepo, README, docs e ADRs 0001/0002.
- [x] CI base em `.github/workflows/` (core-api, ai-service, web).
- [x] Ambiente local de infra (PR #1): PostgreSQL/pgvector (extensão `vector` confirmada), Redis (senha), RabbitMQ (credenciais + painel) e MinIO (Chainguard, digest-pinned). Serviços validados com `docker compose up`.

## Em Andamento
- [ ] Criar o bucket privado `docpulse-documents` no MinIO (manual).
- [ ] `apps/core-api` (Fase 1): Flyway, JWT, upload seguro.

## Próximas Fases
- [ ] Fase 2: validação dos Dockerfiles multi-stage, Terraform na AWS.
- [ ] Fase 3: DevSecOps (Trivy/Sonar) e Observabilidade (OTel/Grafana).
- [ ] Fase 4: `apps/ai-service` (Python/FastAPI/RAG/Evals).
