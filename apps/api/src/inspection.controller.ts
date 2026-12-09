import {
  Body,
  Controller,
  Get,
  NotFoundException,
  Param,
  Post,
  Query,
} from '@nestjs/common';
import { InspectionService } from './inspection.service';
import { getCheck, listChecks, saveCheck } from './store';

const LEVEL_LABEL: Record<string, string> = {
  blocker: '高风险',
  high: '需整改',
  hint: '提示',
};

function evidenceText(f: any): string {
  const ev = f.evidence || {};
  const type = ev.type || '';
  if (type === 'field_missing') return `缺少字段：${(ev.missing_fields || []).join('、')}`;
  if (type === 'keyword_regex') return `命中宣传用语：${(ev.matches || []).map((m: any) => m.snippet || m.pattern).slice(0, 3).join('；')}`;
  if (type === 'keyword_missing') return `未检出应出现的关键词：${(ev.missing_keywords || []).join('、')}`;
  if (type === 'document_language') return `当前语言 ${ev.language || '未提供'}，目标市场要求 ${ev.target_language || (ev.required || []).join('/')}`;
  if (type === 'document_missing') return `缺少文件：${(ev.missing_documents || []).join('、')}`;
  if (type === 'document_fields') return `${ev.document || '文件'} 缺少要素：${(ev.missing_fields || []).join('、')}`;
  if (type === 'document_consistency') return `${ev.field_a}=${ev.value_a}，${ev.field_b}=${ev.value_b}`;
  if (type === 'image_logo') return `图片未检出目标标志：${ev.target}`;
  if (type === 'image_logo_size') return `标志高度 ${ev.height_mm}mm，低于 5mm 要求`;
  if (type === 'image_quality' || type === 'image_check') return `图片未通过检查：${(ev.failed_checks || []).join('、')}`;
  if (type === 'retrieval') return `相似规则检索命中（分数 ${ev.score}）：${(ev.matched_terms || []).join('、')}`;
  if (type === 'selfcheck') return `SelfCheck 标签：${ev.label}，关联规则：${(ev.related_rules || []).join('、')}`;
  if (type === 'ai_semantic') return `AI 语义命中：${ev.matched_text || ev.category || ''}`;
  return JSON.stringify(ev).slice(0, 240);
}

function buildFixpack(check: any) {
  const report = check.report || {};
  const findings = [...(report.findings || [])].sort((a, b) =>
    ({ blocker: 0, high: 1, hint: 2 }[a.level] ?? 9) - ({ blocker: 0, high: 1, hint: 2 }[b.level] ?? 9));
  const groups = ['blocker', 'high', 'hint'].map((level) => ({
    level,
    label: LEVEL_LABEL[level],
    items: findings.filter((f) => f.level === level).map((f, i) => ({
      no: i + 1,
      rule_id: f.rule_id,
      title: f.rule_name,
      level,
      source: f.source || 'rule',
      evidence: evidenceText(f),
      fix_hint: f.fix_hint || '请参考规则卡片',
      clause: f.clause || '见规则卡片',
      source_url: f.source_url || '',
      need_human_review: !!f.need_human_review,
      confidence: f.confidence,
    })),
  })).filter((g) => g.items.length > 0);

  const stats = report.stats || {};
  const summary = `共 ${stats.findings_total ?? findings.length} 条问题：高风险 ${stats.blocker ?? 0} 条、需整改 ${stats.high ?? 0} 条、提示 ${stats.hint ?? 0} 条。建议先处理高风险，再按规则卡片逐项整改。`;

  const lines: string[] = [
    '# CrossCheck 整改包',
    `检查编号：${check.id}`,
    `SKU：${check.sku}`,
    `市场/平台：${check.market} / ${check.platform}`,
    `规则版本：${check.ruleset}`,
    `生成时间：${new Date().toISOString()}`,
    '',
    `## 整改概览\n${summary}`,
    '使用说明：AI/SelfCheck 结果默认需人工复核；涉及检测/认证的项目请送专业机构。',
  ];
  groups.forEach((group) => {
    lines.push('', `## ${group.label}（${group.items.length} 条）`);
    group.items.forEach((item) => {
      lines.push(`### ${item.no}. ${item.title}（${item.rule_id}）`);
      lines.push(`- 证据：${item.evidence}`);
      lines.push(`- 改法：${item.fix_hint}`);
      lines.push(`- 依据：${item.clause}`);
      if (item.source_url) lines.push(`- 官方出处：${item.source_url}`);
      if (item.need_human_review) lines.push('- 复核：需人工复核后执行');
    });
  });
  lines.push('', '说明：本整改包为风险提示与修改建议，不构成合规裁定。');
  return {
    filename: `fixpack_${check.id}.md`,
    text: lines.join('\n'),
    summary,
    groups,
    stats: {
      total: stats.findings_total ?? findings.length,
      blocker: stats.blocker ?? 0,
      high: stats.high ?? 0,
      hint: stats.hint ?? 0,
    },
  };
}

@Controller()
export class InspectionController {
  constructor(private readonly service: InspectionService) {}

  @Get('health')
  health() {
    return this.service.health();
  }

  @Post('checks')
  async create(@Body() payload: any) {
    const report = await this.service.inspect(payload);
    return saveCheck(payload, report);
  }

  @Get('checks')
  list() {
    return { items: listChecks() };
  }

  @Get('checks/:id')
  detail(@Param('id') id: string) {
    const check = getCheck(id);
    if (!check) throw new NotFoundException(`check not found: ${id}`);
    return check;
  }

  @Get('checks/:id/fixpack')
  fixpack(@Param('id') id: string) {
    const check = getCheck(id);
    if (!check) throw new NotFoundException(`check not found: ${id}`);
    return buildFixpack(check);
  }

  @Get('rules')
  rules(@Query() query: Record<string, string>) {
    return this.service.rules(query);
  }

  @Get('rules/:ruleId')
  rule(@Param('ruleId') ruleId: string) {
    return this.service.rule(ruleId);
  }
}