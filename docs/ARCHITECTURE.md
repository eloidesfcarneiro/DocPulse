# DocPulse — Arquitetura

Visão técnica da plataforma **DocPulse**, SaaS de análise inteligente de documentos.

## Visão Geral

Arquitetura **poliglota** e orientada a microsserviços:

| Serviço     | Tecnologia                          | Responsabilidade                                       |
|-------------|-------------------------------------|--------------------------------------------------------|
| `web`       | React + TypeScript (Vite)           | Interface do usuário (SPA)                             |
| `core-api`  | Java 21 / Spring Boot               | Autenticação, CRUD de documentos, orquestração, filas  |
| `ai-service`| Python 3.12 / FastAPI (uv)          | Extração, embeddings, RAG e evals                     |

## Componentes de Infraestrutura

- **PostgreSQL + pgvector** — dados relacionais e busca vetorial.
- **Redis** — cache e estruturas temporárias.
- **RabbitMQ** — processamento assíncrono (documentos → análise).
- **Observabilidade** — Prometheus (métricas), OTel Collector (traces), Grafana (dashboards).

## Fluxo Principal

```
[Web] --HTTP--> [core-api] --evento--> [RabbitMQ] --consumo--> [ai-service]
                                                                    |
                                            [pgvector] <-- embeddings
                                                    <-- resposta (async)
```

1. Usuário faz login no **web** e envia um documento.
2. O **core-api** recebe, persiste metadados e publica um evento de processamento.
3. O **ai-service** consome o evento, extrai o texto e gera embeddings.
4. Os vetores são persistidos no **pgvector** (busca semântica/RAG).
5. O resultado é publicado de volta para o **core-api** e exibido ao usuário.

## Segurança

- Autenticação via **JWT** no core-api.
- Segredos gerenciados via variáveis de ambiente / Secrets Manager (NUNCA no código).
- Execução de containers como usuário não-root.
- Scans de dependências e imagem no CI (Trivy, SonarQube).
- Checklist completo em [`SECURITY_CHECKLIST.md`](SECURITY_CHECKLIST.md).

## Decisões Arquiteturais

- [`adr/0001-arquitetura-poliglota.md`](adr/0001-arquitetura-poliglota.md)
- [`adr/0002-processamento-assincrono-ia.md`](adr/0002-processamento-assincrono-ia.md)
