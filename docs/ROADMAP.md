# DocPulse — Roadmap

Guia passo a passo organizado em 4 fases. Cada fase entrega valor
incremental e prepara o terreno para a seguinte.

---

## Fase 1 — Fundação e Estrutura Inicial

**Objetivo:** consolidar a base do repositório, tooling e ambiente local.

- [ ] Estrutura de pastas (apps, infra, docs, scripts).
- [ ] CI base: `ci-core-api.yml`, `ci-ai-service.yml`, `ci-web.yml`.
- [ ] `docker-compose.yml` com Postgres (pgvector), Redis, RabbitMQ e observabilidade.
- [ ] `.env.example`, `.gitignore` e `README.md`.
- [ ] Documentação inicial: `ARCHITECTURE.md`, `ROADMAP.md`, `SECURITY_CHECKLIST.md`, ADRs.
- [ ] Skeletons dos três serviços (web, core-api, ai-service).

## Fase 2 — Plataforma Mínima Viável (MVP)

**Objetivo:** fluxo básico de upload → análise → resultado.

- [ ] Core API: autenticação (JWT), CRUD de documentos e filas (RabbitMQ).
- [ ] AI Service: upload de documentos, extração de texto (pypdf) e embeddings (pgvector).
- [ ] Web: UI de login, upload e listagem de documentos.
- [ ] Integração entre os serviços via mensageria assíncrona.
- [ ] Observabilidade: métricas (Prometheus), traces (OTel) e logs estruturados.

## Fase 3 — Inteligência e RAG

**Objetivo:** enriquecer a análise com LLM e busca semântica.

- [ ] Pipeline RAG (recuperação + geração) sobre documentos indexados.
- [ ] Serviço de embeddings e armazenamento vetorial (pgvector).
- [ ] Evals do RAG (métricas de qualidade/retrieval).
- [ ] Integração com LLM local (Ollama) via cliente OpenAI-compatible.
- [ ] Testes de carga (`scripts/load-test-k6.js`) para gerar métricas reais.

## Fase 4 — Hardening, Segurança e Escala

**Objetivo:** produção, segurança e infraestrutura como código.

- [ ] Implantação em cloud via Terraform (`infra/terraform`).
- [ ] Orquestração com ECS/EKS e manifests Kubernetes (`infra/k8s`).
- [ ] Secrets Manager e gestão segura de credenciais.
- [ ] Checklist OWASP / DevSecOps completo (`SECURITY_CHECKLIST.md`).
- [ ] Scans de segurança no CI (Trivy, SonarQube, dependabot).
- [ ] Observabilidade completa (Grafana, alertas, dashboards).
