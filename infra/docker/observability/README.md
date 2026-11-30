# Configs de Observabilidade

Diretório destinado às configurações de observabilidade local (via Docker Compose):

- `prometheus/prometheus.yml` — scrape de métricas (apps + OTel Collector)
- `grafana/provisioning/datasources/datasource.yml` — datasources padrão (Prometheus, Loki)
- `otel-collector/otel-collector-config.yml` — recepção OTLP e exportação (Prometheus/Jaeger)
