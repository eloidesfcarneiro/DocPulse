# 0002 — Processamento Assíncrono de IA

- **Status:** Aceito
- **Data:** 2026-11-29
- **Decisores:** Equipe DocPulse

## Contexto

A extração de texto, geração de embeddings e RAG podem ser operações lentas e
custosas, inadequadas para serem executadas no caminho síncrono de uma requisição HTTP.

## Decisão

Processar documentos de forma **assíncrona** usando **RabbitMQ**:

- O `core-api` publica um evento de "documento enviado".
- O `ai-service` consome o evento e executa o pipeline de IA.
- O resultado é publicado de volta (evento "processamento concluído").

## Consequências

- **Prós:** desacoplamento, resiliência (retry/ack), escalabilidade horizontal do consumidor.
- **Contras:** operação eventualmente consistente; necessidade de lidar com duplicidade/idempotência.
- **Mitigação:** uso de fila com acknowledgement, idempotência por `document_id` e status de
  processamento persistido no `core-api`.
