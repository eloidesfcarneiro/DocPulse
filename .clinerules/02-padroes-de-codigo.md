# Padrões de Código por Linguagem

## Java (`apps/core-api`)
- Use Java 21+: prefira `record` para DTOs, Virtual Threads habilitadas e injeção de dependência via construtor (nunca `@Autowired` em campo).
- Nunca exponha entidades JPA diretamente nos controllers; sempre use DTOs de entrada/saída com Bean Validation (`@Valid`).
- Logs devem ser estruturados e nunca registrar senhas, tokens JWT ou conteúdo sensível de documentos.

## Python (`apps/ai-service`)
- Use `uv` para gerenciar dependências, `ruff` para lint/formatação e `mypy` para tipagem.
- Use Type Hints em todas as funções e **Pydantic v2** para validação de schemas e *Structured Outputs*.
- Prefira código assíncrono (`async`/`await`) nas rotas FastAPI e chamadas I/O.

## TypeScript (`apps/web`)
- `strict: true` obrigatório; evite `any` (use `unknown` com *type narrowing*).
- Centralize chamadas HTTP em uma camada de serviços tipada; valide respostas externas.

## Docker & Infra
- Todo `Dockerfile` deve usar **multi-stage build**, imagem enxuta, **usuário não-root** e `HEALTHCHECK`.
- Commits seguem Conventional Commits (`feat:`, `fix:`, `test:`, `docs:`, `chore:`).