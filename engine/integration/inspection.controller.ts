import { Body, Controller, Post } from '@nestjs/common';
import type { InspectRequest } from './inspection.types';
import { InspectionService } from './inspection.service';

/**
 * 接入示例：POST /api/checks 接收商品输入，调用规则引擎并返回 findings。
 * 生产环境应将返回的 findings 写入 checks / findings 表，保留 check_id、ruleset、checked_at 证据链。
 */
@Controller('api/checks')
export class InspectionController {
  constructor(private readonly inspection: InspectionService) {}

  @Post()
  async create(@Body() payload: InspectRequest) {
    return this.inspection.inspect(payload);
  }
}