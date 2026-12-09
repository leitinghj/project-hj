import { formatEvidence } from '@/lib/evidence';
import SourceCard from '@/components/source-card';

export const LEVEL_STYLE: Record<string, { label: string; badge: string; border: string }> = {
  blocker: { label: '高风险', badge: 'bg-red-100 text-red-700', border: 'border-l-red-500' },
  high: { label: '需整改', badge: 'bg-amber-100 text-amber-700', border: 'border-l-amber-500' },
  hint: { label: '提示', badge: 'bg-slate-100 text-slate-600', border: 'border-l-slate-400' },
};

export function LevelBadge({ level }: { level: string }) {
  const s = LEVEL_STYLE[level] || LEVEL_STYLE.hint;
  return <span className={`rounded px-2 py-0.5 text-xs font-medium ${s.badge}`}>{s.label}</span>;
}

export function FindingKnowledgeCard({ finding }: { finding: any }) {
  const evidence = formatEvidence(finding);
  const style = LEVEL_STYLE[finding.level] || LEVEL_STYLE.hint;
  return (
    <article className={`rounded-xl border border-slate-200 border-l-4 bg-white p-4 ${style.border}`}>
      <div className="flex flex-wrap items-center gap-2">
        <LevelBadge level={finding.level} />
        {finding.source === 'ai' && <span className="rounded bg-purple-100 px-2 py-0.5 text-xs font-medium text-purple-700">AI 判断</span>}
        {finding.source === 'retrieval' && <span className="rounded bg-teal-100 px-2 py-0.5 text-xs font-medium text-teal-700">检索辅助</span>}
        {finding.source === 'selfcheck' && <span className="rounded bg-indigo-100 px-2 py-0.5 text-xs font-medium text-indigo-700">SelfCheck</span>}
        <span className="font-mono text-xs text-slate-500">{finding.rule_id}</span>
        {finding.need_human_review && <span className="text-xs text-amber-600">需人工复核</span>}
      </div>
      <h3 className="mt-2 text-base font-semibold text-slate-900">{finding.rule_name}</h3>

      <div className="mt-2 rounded-lg bg-slate-50 p-3">
        <p className="text-xs font-medium text-slate-500">{evidence.title}</p>
        <p className="mt-1 text-sm text-slate-700">{evidence.summary}</p>
        {evidence.chips.filter(Boolean).length > 0 && (
          <div className="mt-2 flex flex-wrap gap-2">
            {evidence.chips.filter(Boolean).map((chip: string, i: number) => (
              <span key={i} className="rounded-md border border-slate-200 bg-white px-2 py-1 text-xs text-slate-700">{chip}</span>
            ))}
          </div>
        )}
      </div>

      <div className="mt-2 rounded-lg bg-blue-50 p-3">
        <p className="text-xs font-medium text-blue-700">怎么改</p>
        <p className="mt-1 text-sm text-blue-900">{finding.fix_hint}</p>
      </div>

      <div className="mt-3 flex flex-wrap items-center gap-x-3 gap-y-1 text-[11px] text-slate-500">
        <span>依据：{finding.clause || '见规则卡片'}</span>
        <span>置信度：{finding.confidence}</span>
        <span>状态：{finding.rule_status}</span>
      </div>
      {finding.source === 'ai' ? (
        <div className="mt-3 rounded-lg border border-purple-200 bg-purple-50 p-3 text-xs text-purple-800">
          AI 语义辅助判断：该结论不是法规条款裁定，默认需要人工复核；原有规则库未被修改。
        </div>
      ) : (
        <SourceCard url={finding.source_url} />
      )}
    </article>
  );
}

export function RuleKnowledgeCard({ rule }: { rule: any }) {
  return (
    <article className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
      <div className="flex flex-wrap items-center gap-2">
        <LevelBadge level={rule.priority} />
        <span className="font-mono text-xs text-slate-500">{rule.rule_id}</span>
        <span className="text-xs text-slate-400">{rule.status}</span>
      </div>
      <h3 className="mt-2 text-base font-semibold">{rule.name}</h3>
      <p className="mt-1 line-clamp-2 text-sm text-slate-600">{rule.clause_text}</p>
      <div className="mt-2 rounded-lg bg-blue-50 p-3">
        <p className="text-xs font-medium text-blue-700">一句话改法</p>
        <p className="mt-1 text-sm text-blue-900">{rule.fix_template}</p>
      </div>
      <details className="mt-3 text-xs text-slate-600">
        <summary className="cursor-pointer text-blue-700">查看条款与判定逻辑</summary>
        <div className="mt-2 space-y-1">
          <p>分组：{rule.group}</p>
          <p>法规：{rule.regulation}</p>
          <p>条款：{rule.clause}</p>
          <p>生效：{rule.effective_from}</p>
          <p>判定逻辑：<code>{JSON.stringify(rule.detect_logic)}</code></p>
        </div>
      </details>
      <SourceCard url={rule.source_url} />
    </article>
  );
}