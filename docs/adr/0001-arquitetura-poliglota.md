# 0001 — Arquitetura Poliglota

- **Status:** Aceito
- **Data:** 2026-11-29
- **Decisores:** Equipe DocPulse

## Contexto

O DocPulse precisa de:
- Um backend principal robusto para domínio de negócio (documentos, usuários, filas).
- Um serviço especializado em IA (NLP, embeddings, RAG) com ecossistema Python maduro.
- Um front-end moderno com TypeScript.

## Decisão

Adotar uma **arquitetura poliglota** com três serviços:

1. **core-api** — Java 21 + Spring Boot (maturidade, tipagem, ecossistema enterprise).
2. **ai-service** — Python 3.12 + FastAPI (ecossistema de ML/LLM, `uv` para gestão).
3. **web** — React + TypeScript (SPA).

## Consequências

- **Prós:** cada domínio usa a ferramenta certa; independência de deploy; escalabilidade.
- **Contras:** mais complexidade operacional, CI e observabilidade multi-linguagem.
- **Mitigação:** estrutura de CI compartilhada, OTel para observabilidade unificada e
  documentação clara neste repositório.
