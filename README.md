# DocPulse — Plataforma Inteligente de Análise de Documentos

Sistema distribuído de nível produção para upload, indexação semântica (RAG) e consulta inteligente de documentos, construído para demonstrar práticas modernas de **Engenharia Full-Stack, Cloud, Segurança (DevSecOps), Observabilidade e IA Aplicada**.

## Arquitetura

```mermaid
flowchart LR
    U[Usuário] --> W[Web App<br/>React/Angular + TS]
    W -->|HTTPS / OAuth2 JWT| J[Core API<br/>Java + Spring Boot]
    J --> PG[(PostgreSQL + pgvector)]
    J --> S3[(S3 / MinIO)]
    J -->|Evento: DocumentUploaded| MQ[[RabbitMQ / AWS SQS]]
    MQ --> P[AI Service<br/>Python + FastAPI]
    P --> S3
    P --> R[(Redis Cache)]
    P --> PG
    P -->|Structured Output| LLM[LLM Provider]
    J -.-> OTEL[OpenTelemetry -> Prometheus + Grafana]
    P -.-> OTEL

## Stack Tecnológica

- **Front-end:** TypeScript, React (ou Angular com Signals)
- **Core API:** Java 21+, Spring Boot, Spring Security (OAuth2/JWT), Testcontainers
- **Serviço de IA:** Python 3.12+, FastAPI, Pydantic v2, uv, ruff, pytest, RAG com pgvector
- **Dados & Mensageria:** PostgreSQL (pgvector), Redis, RabbitMQ (local) / AWS SQS (cloud)
- **Infraestrutura & Cloud:** Docker (multi-stage), Terraform, AWS (ECS/EKS, RDS, S3, Secrets Manager), GitHub Actions
- **Segurança & Observabilidade:** OWASP API Top 10, Trivy, SonarQube, OpenTelemetry, Prometheus, Grafana, k6

## Como rodar localmente

> **Nota (Fase atual):** este repositório hoje contém apenas a **infraestrutura
> local** (PostgreSQL/pgvector, Redis, RabbitMQ e MinIO). Os serviços de
> aplicação (Web, Core API, AI Service) **ainda não foram implementados**.

O guia completo de setup da infraestrutura local está em:

👉 **[docs/LOCAL_SETUP.md](docs/LOCAL_SETUP.md)**

Quick start (mais detalhes no guia):

```bash
cp -n .env.example .env   # `-n` não sobrescreve um `.env` existente
docker compose up -d
docker compose ps         # status e healthchecks
docker compose logs -f    # acompanhar logs
```

## Documentação do Projeto

- [Roadmap de Evolução (4 Fases)](docs/ROADMAP.md)
- Arquitetura e Fluxos
- Checklist de Segurança (AppSec / DevSecOps)
- Decisões de Arquitetura (ADRs)
- Benchmarks e Resultados (atualizar conforme evoluir)

| Métrica | Antes | Depois | Otimização aplicada |
|---|---:|---:|---|
| Tamanho imagem Docker (core-api) | — | — | Multi-stage build + imagem Distroless/Alpine |
| Latência p95 de consulta (k6) | — | — | Cache em Redis + índice vetorial HNSW |
| CVEs críticos nas imagens | — | 0 | Scan automatizado com Trivy no CI |




</details>

---

## 3. Documentos da pasta `docs/`

### `docs/ROADMAP.md` (seu guia de execução)

<details>
<summary><strong>Abrir <code>docs/ROADMAP.md</code></strong></summary>

```markdown
# Roadmap de Construção — DocPulse

Marque cada item concluído, crie uma PR para cada entrega relevante e registre os aprendizados no README/LinkedIn.

## Fase 1 — Core Full-Stack + Base Local (Meses 1–2)
- [ ] Inicializar monorepo, `.gitignore`, `.env.example` e `docker-compose.yml` (PostgreSQL com `pgvector`, Redis, RabbitMQ, MinIO).
- [ ] Criar `apps/core-api` (Java 21 + Spring Boot): cadastro/login, CRUD de documentos, upload para MinIO/S3.
- [ ] Adicionar testes de integração com Testcontainers.
- [ ] Criar `apps/web` (React ou Angular + TypeScript): login, listagem e upload de documentos.
- [ ] Escrever ADR 0001 e publicar a primeira versão funcional.

## Fase 2 — Docker, CI/CD e Cloud na AWS (Meses 3–4)
- [ ] Criar `Dockerfile` multi-stage, usuário não-root e `HEALTHCHECK` para cada app.
- [ ] Configurar pipelines no `.github/workflows/` (lint, testes, build de imagem).
- [ ] Escrever módulos Terraform em `infra/terraform/` (VPC, IAM menor privilégio, S3, RDS, ECS Fargate ou EKS).
- [ ] Configurar deploy automatizado para ambiente `dev`.
- [ ] Medir e registrar redução de tamanho das imagens Docker no `README.md`.

## Fase 3 — Segurança (DevSecOps) e Observabilidade (Meses 5–6)
- [ ] Implementar autenticação robusta (JWT com expiração curta + refresh token + RBAC).
- [ ] Adicionar validação de tipo/tamanho de arquivo no upload e *rate limiting*.
- [ ] Integrar **Trivy** (scan de imagens) e **SonarQube** bloqueando PRs com falhas críticas.
- [ ] Instrumentar `core-api` com **OpenTelemetry** (logs JSON, correlation ID, métricas e traces).
- [ ] Subir Prometheus + Grafana com dashboard de latência (p95), taxa de erro e consumo de CPU/memória.

## Fase 4 — Python, FastAPI e Engenharia de IA (Meses 7–9)
- [ ] Criar `apps/ai-service` com `uv`, `ruff`, `mypy`, `FastAPI`, `Pydantic v2` e `pytest`.
- [ ] Consumir eventos da fila (`DocumentUploaded`) para extrair texto, dividir em chunks e salvar embeddings no `pgvector`.
- [ ] Criar endpoint de perguntas com **RAG**, *Structured Outputs* (resposta + trechos citados) e cache semântico no Redis.
- [ ] Adicionar guardrails contra *prompt injection* e registro de custo/tokens por requisição no Grafana.
- [ ] Criar suíte básica de **evals** (conjunto de perguntas de teste para validar qualidade das respostas).
- [ ] Rodar teste de carga com `scripts/load-test-k6.js`, atualizar a tabela de benchmarks no `README.md` e gravar vídeo demo de 3 min.