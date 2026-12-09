import { BadGatewayException, Injectable } from '@nestjs/common';
import type { InspectionReport, InspectRequest } from './inspection.types';

/**
 * NestJS 侧适配器：调用独立部署的 Python 规则引擎（engine.api_server.py）。
 * 环境变量 RULE_ENGINE_URL 默认 http://127.0.0.1:8090。
 */
@Injectable()
export class InspectionService {
  private readonly engineUrl = process.env.RULE_ENGINE_URL ?? 'http://127.0.0.1:8090';

  async inspect(payload: InspectRequest): Promise<InspectionReport> {
    const response = await fetch(`${this.engineUrl}/inspect`, {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      const text = await response.text();
      throw new BadGatewayException(`rule engine failed: ${response.status} ${text}`);
    }
    return (await response.json()) as InspectionReport;
  }
}