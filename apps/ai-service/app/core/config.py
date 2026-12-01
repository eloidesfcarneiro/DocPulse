"""Configurações da aplicação carregadas de variáveis de ambiente."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "DocPulse AI Service"
    app_version: str = "0.1.0"

    # Banco de dados (PostgreSQL + pgvector)
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "docpulse"
    postgres_user: str = "docpulse"
    postgres_password: str = "change-me"

    # Redis
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_password: str = "redis_dev_pass"

    # RabbitMQ
    rabbitmq_host: str = "localhost"
    rabbitmq_port: int = 5672
    rabbitmq_user: str = "docpulse"
    rabbitmq_pass: str = "rabbit_dev_pass"

    # LLM (OpenAI-compatible, ex.: Ollama)
    llm_base_url: str = "http://localhost:11434/v1"
    llm_model: str = "llama3.2"

    # Observabilidade (OTLP)
    otel_exporter_otlp_endpoint: str = "http://localhost:4317"


settings = Settings()
