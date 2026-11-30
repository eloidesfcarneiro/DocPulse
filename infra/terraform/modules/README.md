# Módulos Terraform

Módulos reutilizáveis previstos para a infraestrutura em nuvem (AWS):

- `vpc/` — VPC, subnets (públicas/privadas), rotas e gateways
- `rds/` — banco PostgreSQL (compgvector)
- `s3/` — buckets para armazenamento de documentos e artefatos
- `ecs/` — orquestração de containers (ECS Fargate ou EKS)
- `secrets-manager/` — segredos e credenciais gerenciados

> Esta é a estrutura inicial. Cada módulo será implementado nas fases de infraestrutura.
