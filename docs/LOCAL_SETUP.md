# DocPulse — Setup do Ambiente Local (Infraestrutura)

Guia para subir a infraestrutura de desenvolvimento **local**:

- **PostgreSQL** com extensão **pgvector**
- **Redis**
- **RabbitMQ** (com painel de administração)
- **MinIO** (armazenamento compatível com S3)

> ⚠️ **Atenção:** esta configuração é **exclusivamente para desenvolvimento local**.
> As credenciais são fictícias e não devem ser usadas em produção.
> Nenhuma aplicação (Java, Python ou front-end) faz parte desta etapa — estes
> serviços são apenas a base de infraestrutura.

---

## 1. Pré-requisitos

- Docker Engine + Docker Compose (v2). Confira:
  ```bash
  docker --version
  docker compose version
  ```
- Portas livres: `5432`, `6379`, `5672`, `15672`, `9000` e `9001`
  (veja a seção de portas caso precise trocá-las).

## 2. Configurar o `.env` (sem sobrescrever um existente)

O `.env.example` contém variáveis de exemplo (credenciais **fictícias**).

Para criar o `.env` **sem sobrescrever** um arquivo já existente:

```bash
cp -n .env.example .env
```

- O `-n` (no-clobber) copia somente se `.env` ainda não existir.
- Se já existir um `.env`, compare com o `.env.example` e ajuste manualmente.
- O `.env` está no `.gitignore` e **nunca** deve ser commitado.

## 3. Iniciar os serviços

```bash
docker compose up -d
```

O `-d` inicia em segundo plano. Na primeira execução as imagens são baixadas.

## 4. Verificar status e logs

```bash
docker compose ps              # status geral + healthchecks
docker compose logs -f         # acompanhar todos os logs
docker compose logs -f postgres
docker compose logs -f rabbitmq
```

Healthchecks configurados para `postgres`, `redis` e `rabbitmq`. Aguarde a
coluna `STATUS` exibir `healthy`.

## 5. Endereços locais (RabbitMQ e MinIO)

Acessíveis somente via `localhost`:

| Serviço | URL | Credenciais |
|---|---|---|
| RabbitMQ — painel de admin | http://localhost:15672 | `RABBITMQ_USER` / `RABBITMQ_PASS` (do `.env`) |
| RabbitMQ — AMQP (apps) | `amqp://localhost:5672` | idem |
| MinIO — console web | http://localhost:9001 | `MINIO_ROOT_USER` / `MINIO_ROOT_PASSWORD` |
| MinIO — API S3 | http://localhost:9000 | idem (via SDK/cliente S3) |

## 6. Criar o bucket privado `docpulse-documents`

O bucket **não é criado automaticamente**. Crie-o manualmente:

1. Acesse o console do MinIO: http://localhost:9001
2. Faça login com `MINIO_ROOT_USER` e `MINIO_ROOT_PASSWORD` (do seu `.env`).
3. Em **Buckets → Create Bucket**, informe o nome `docpulse-documents`.
4. **Não** ative acesso público — mantenha o bucket **privado** (padrão).

> Alternativa via CLI oficial `mc` (instalado na máquina host):
> ```bash
> mc alias set docpulse http://localhost:9000 <MINIO_ROOT_USER> <MINIO_ROOT_PASSWORD>
> mc mb docpulse/docpulse-documents   # cria o bucket (privado por padrão)
> ```

## 7. Parar sem apagar os dados

```bash
docker compose stop   # para os containers, mantém os volumes
docker compose down   # para e remove os containers, mantém os volumes
```

> ⚠️ **NÃO** use `docker compose down -v` — isso apaga os volumes
> (`postgres_data`, `minio_data`) e, com eles, todos os dados persistidos.

## 8. Portas usadas e como resolver conflitos

| Serviço | Porta (host→container) | Variável no `.env` |
|---|---|---|
| PostgreSQL | `5432` | `POSTGRES_PORT` |
| Redis | `6379` | `REDIS_PORT` |
| RabbitMQ AMQP | `5672` | `RABBITMQ_PORT` |
| RabbitMQ painel | `15672` | `RABBITMQ_MANAGEMENT_PORT` |
| MinIO API S3 | `9000` | `MINIO_API_PORT` |
| MinIO console | `9001` | `MINIO_CONSOLE_PORT` |

Todas as portas são publicadas apenas em `127.0.0.1` — **não** ficam expostas
na rede local.

Se alguma porta já estiver em uso, altere a variável correspondente no `.env`
(ex.: `POSTGRES_PORT=5433`) e rode `docker compose up -d` novamente.

## 9. Aplicação no host vs. aplicação em container

**Aplicação rodando na MÁQUINA HOST** (ex.: `./mvnw spring-boot:run`) conecta via
`localhost`:

- PostgreSQL: `localhost:5432`
- Redis: `localhost:6379`
- RabbitMQ: `localhost:5672` (painel `localhost:15672`)
- MinIO S3: `http://localhost:9000`

**Aplicação rodando DENTRO da rede do Docker Compose** conecta pelos **nomes de
serviço** (DNS interno do compose):

- PostgreSQL: `postgres:5432`
- Redis: `redis:6379`
- RabbitMQ: `rabbitmq:5672`
- MinIO S3: `http://minio:9000`

Esses nomes (`postgres`, `redis`, `rabbitmq`, `minio`) são os `container_name`
definidos no `docker-compose.yml`.

## 10. Observação sobre o bucket nesta etapa

O bucket `docpulse-documents` **ainda não é utilizado por nenhuma aplicação**.
Ele foi documentado apenas para deixar a infraestrutura pronta para a futura
funcionalidade de upload de documentos (a ser implementada no `core-api`).

## Extensão `pgvector` (PostgreSQL)

A extensão `vector` é ativada automaticamente pelo script
`infra/docker/postgres/init.sql`, montado em `/docker-entrypoint-initdb.d/`.

> ⚠️ Scripts em `/docker-entrypoint-initdb.d/` rodam **apenas na primeira
> inicialização de um volume de dados novo**. Se o volume `postgres_data` já
> existir, o `init.sql` **não será executado novamente**.
>
> Nesse caso, ative a extensão manualmente:
> ```bash
> docker compose exec postgres psql -U docpulse -d docpulse \
>   -c "CREATE EXTENSION IF NOT EXISTS vector;"
> ```

Para confirmar que a extensão está ativa:
```bash
docker compose exec postgres psql -U docpulse -d docpulse -c "SELECT extname FROM pg_extension;"
```