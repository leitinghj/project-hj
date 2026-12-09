'use client';

import { useEffect, useMemo, useState } from 'react';
import { apiGet } from '@/lib/api';
import { RuleKnowledgeCard } from '@/components/knowledge-card';

export default function RulesPage() {
  const [rules, setRules] = useState<any[]>([]);
  const [error, setError] = useState('');
  const [group, setGroup] = useState('');
  const [priority, setPriority] = useState('');
  const [status, setStatus] = useState('');
  const [query, setQuery] = useState('');

  useEffect(() => {
    apiGet('/rules').then((r) => setRules(r.rules || r.items || [])).catch((e) => setError(e.message));
  }, []);

  const groups = useMemo(() => [...new Set(rules.map((r) => r.group))].sort(), [rules]);
  const filtered = rules.filter((r) => {
    const text = `${r.rule_id} ${r.name} ${r.clause_text} ${r.fix_template}`.toLowerCase();
    return (!group || r.group === group) && (!priority || r.priority === priority) &&
      (!status || r.status === status) && (!query || text.includes(query.toLowerCase()));
  });

  return (
    <div>
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold">规则库</h1>
          <p className="mt-1 text-sm text-slate-600">60 条规则卡片：条款摘要、改法、判定逻辑与官方出处。</p>
        </div>
        <span className="text-sm text-slate-500">当前 {filtered.length} 条</span>
      </div>
      {error && <p className="mt-3 text-sm text-red-600">{error}</p>}

      <div className="mt-4 flex flex-wrap gap-3 rounded-xl border border-slate-200 bg-white p-3 text-sm">
        <input className="min-w-56 flex-1 rounded-lg border border-slate-300 px-3 py-2" placeholder="搜索规则名称、ID 或条款"
          value={query} onChange={(e) => setQuery(e.target.value)} />
        <select className="rounded-lg border border-slate-300 px-2 py-2" value={group} onChange={(e) => setGroup(e.target.value)}>
          <option value="">全部分组</option>
          {groups.map((g) => <option key={g} value={g}>{g}</option>)}
        </select>
        <select className="rounded-lg border border-slate-300 px-2 py-2" value={priority} onChange={(e) => setPriority(e.target.value)}>
          <option value="">全部优先级</option>
          <option value="blocker">高风险</option>
          <option value="high">需整改</option>
          <option value="hint">提示</option>
        </select>
        <select className="rounded-lg border border-slate-300 px-2 py-2" value={status} onChange={(e) => setStatus(e.target.value)}>
          <option value="">全部状态</option>
          <option value="verified">已核验</option>
          <option value="draft">草案</option>
        </select>
      </div>

      <div className="mt-5 grid gap-4 md:grid-cols-2">
        {filtered.map((r) => <RuleKnowledgeCard key={r.rule_id} rule={r} />)}
        {!filtered.length && <p className="text-sm text-slate-500">没有匹配的规则。</p>}
      </div>
    </div>
  );
}