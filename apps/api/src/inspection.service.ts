import { BadGatewayException, Injectable } from '@nestjs/common';

const ENGINE = process.env.RULE_ENGINE_URL || 'http://127.0.0.1:8090';

async function callEngine(path: string, init?: RequestInit) {
  const res = await fetch(`${ENGINE}${path}`, init);
  if (!res.ok) {
    const text = await res.text();
    throw new BadGatewayException(`rule engine ${res.status}: ${text}`);
  }
  return res.json();
}

@Injectable()
export class InspectionService {
  async inspect(payload: any) {
    return callEngine('/inspect', {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify(payload),
    });
  }

  async rules(query: Record<string, string>) {
    const qs = new URLSearchParams(query || {}).toString();
    return callEngine(`/rules${qs ? `?${qs}` : ''}`);
  }

  async rule(ruleId: string) {
    return callEngine(`/rules/${encodeURIComponent(ruleId)}`);
  }

  async health() {
    try {
      const engine = await callEngine('/health');
      return { status: 'ok', engine, db: 'json-demo-store' };
    } catch (error: any) {
      return {
        status: 'degraded',
        engine: 'unavailable',
        db: 'json-demo-store',
        hint: '请先启动规则引擎：python -m engine.api_server --port 8090',
      };
    }
  }
}