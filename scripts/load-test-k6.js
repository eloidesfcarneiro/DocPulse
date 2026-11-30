// DocPulse - Teste de Carga (k6)
//
// Uso:
//   k6 run scripts/load-test-k6.js
//
// Gera métricas reais para calibrar a infraestrutura e os dashboards de observabilidade.

import http from 'k6/http';
import { check, sleep } from 'k6';

// Base URLs (ajuste conforme o ambiente)
const CORE_API = __ENV.CORE_API_URL || 'http://localhost:8080';
const AI_SERVICE = __ENV.AI_SERVICE_URL || 'http://localhost:8000';

export const options = {
  // Cenários: tráfego leve constante + pico
  scenarios: {
    constant_load: {
      executor: 'constant-vus',
      vus: 10,
      duration: '1m',
    },
    spike: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: '20s', target: 50 },
        { duration: '20s', target: 0 },
      ],
      startTime: '1m',
    },
  },
  thresholds: {
    http_req_duration: ['p(95)<500'], // 95% das requisições < 500ms
    http_req_failed: ['rate<0.01'],   // < 1% de falhas
  },
};

export default function () {
  // 1) Health check do core-api
  const coreHealth = http.get(`${CORE_API}/actuator/health`);
  check(coreHealth, {
    'core-api health 200': (r) => r.status === 200,
  });

  // 2) Health check do ai-service
  const aiHealth = http.get(`${AI_SERVICE}/health`);
  check(aiHealth, {
    'ai-service health 200': (r) => r.status === 200,
  });

  // 3) Listar documentos (exemplo de endpoint de negócio)
  const docs = http.get(`${CORE_API}/api/v1/documents`);
  check(docs, {
    'documents ok (200/401/404)': (r) => [200, 401, 404].includes(r.status),
  });

  sleep(1);
}
