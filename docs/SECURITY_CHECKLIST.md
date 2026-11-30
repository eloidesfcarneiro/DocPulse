# DocPulse — Security Checklist (OWASP / DevSecOps)

Checklist de segurança a ser aplicado ao longo do ciclo de vida do produto.

## Aplicação (OWASP ASVS / Top 10)

- [ ] Autenticação robusta (JWT com expiração, refresh tokens, brute-force protection).
- [ ] Autorização em todos os endpoints (RBAC / ACL).
- [ ] Validação e sanitização de **todas as entradas**.
- [ ] Prevenção de Injeção (SQL, NoSQL, Command, XSS).
- [ ] Upload seguro: validação de tipo/tamanho, reescrita de conteúdo, storage isolado.
- [ ] Rate limiting e throttling em endpoints sensíveis.
- [ ] Headers de segurança (CSP, HSTS, X-Frame-Options, etc.).
- [ ] Proteção contra CSRF onde aplicável.
- [ ] Tratamento seguro de erros (sem vazamento de stack traces).

## Dependências e Build

- [ ] Scans de vulnerabilidade em imagens (Trivy).
- [ ] Análise estática de qualidade/segurança (SonarQube / CodeQL).
- [ ] Dependabot / renovate para atualização de dependências.
- [ ] Builds reproduzíveis e assinados.

## DevOps / Infra

- [ ] Segredos em Secrets Manager / vault (nunca hardcoded ou no `.env` commitado).
- [ ] Menor privilégio em IAM (roles por serviço).
- [ ] Rede segmentada (VPC, subnets privadas, security groups restritos).
- [ ] Contêineres sem root (`USER` não-root).
- [ ] Imagens base mínimas e atualizadas.
- [ ] Criptografia em trânsito (TLS) e em repouso (KMS).
- [ ] Backups automáticos e testados.

## Observabilidade e Resposta

- [ ] Centralização de logs (Loki/ELK) com contexto de segurança.
- [ ] Alertas para eventos anômalos.
- [ ] Auditoria de ações críticas (audit log).
- [ ] Plano de resposta a incidentes.

> Referências: OWASP Top 10, OWASP ASVS, OWASP DevSecOps Guideline.
