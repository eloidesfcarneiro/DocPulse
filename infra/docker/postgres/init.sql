-- Habilita a extensão pgvector (vetores para embeddings/RAG).
-- Este script é montado em /docker-entrypoint-initdb.d/ e executado
-- automaticamente pelo Postgres APENAS no primeiro boot do container
-- (quando o volume de dados está vazio). O IF NOT EXISTS torna-o idempotente.
CREATE EXTENSION IF NOT EXISTS vector;