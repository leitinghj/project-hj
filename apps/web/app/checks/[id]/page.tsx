'use client';

import Link from 'next/link';
import { useEffect, useMemo, useState } from 'react';
import { useParams } from 'next/navigation';
import { apiGet } from '@/lib/api';
import { FindingKnowledgeCard } from '@/components/knowledge-card';
import FixpackView from '@/components/fixpack-view';

const LEVELS: Record<string, { label: string; rank: number }> = {
  blocker: { label: '高风险', rank: 0 },
  high: { label: '需整改', rank: 1 },
  hint: { label: '提示', rank: 2 },
};

export default function CheckDetailPage() {
  const params = useParams();
  const id = String(params.id);
  const [check, setCheck] = useState<any>(null);
  const [error, setError] = useState('');
  const [fixpack, setFixpack] = useState<any>(null);
  const [copied, setCopied] = useState(false);
  const [level, setLevel] = useState('all');
  const [source, setSource] = useState('all');

  useEffect(() => {
    apiGet(`/checks/${id}`).then(setCheck).catch((e) => setError(e.message));
  }, [id]);

  useEffect(() => {
    if (check && new URLSearchParams(window.location.search).get('fixpack') === '1') {
      void makeFixpack();
    }
  }, [check]);

  async function makeFixpack() {
    const r = await apiGet(`/checks/${id}/fixpack`);
    setFixpack(r);
  }

  async function copyFixpack() {
    await navigator.clipboard.writeText(fixpack);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  }

  const report = check?.report || {};
  const stats = report.stats || {};
  const findings = useMemo(() => {
    const all = [...(report.findings || [])].sort(
      (a, b) => (LEVELS[a.level]?.rank ?? 9) - (LEVELS[b.level]?.rank ?? 9),
    );
    return all.filter((f) =>
      (level === 'all' || f.level === level) &&
      (source === 'all' || (f.source || 'rule') === source),
    );
  }, [report, level, source]);

  if (error) return <div className="rounded-lg border border-red-200 bg-red-50 p-5 text-sm text-red-700">{error}</div>;
  if (!check) return <p className="text-slate-500">正在加载检查报告…</p>;

  return (
    <div>
      <div className="mb-5 flex flex-wrap items-start justify-between gap-3">
        <div>
          <Link href="/checks" className="text-sm text-blue-700 hover:underline">← 检查历史</Link>
          <h1 className="mt-2 text-2xl font-bold">体检单：{check.sku}</h1>
          <p className="mt-1 text-sm text-slate-500">
            {check.id} · {check.market} / {check.platform} · {check.ruleset}
          </p>
        </div>
        <button onClick={makeFixpack}
          className="rounded-lg bg-blue-700 px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-blue-800">
          生成整改包
        </button>
      </div>

      <div className="grid gap-3 md:grid-cols-4">
        {[
          ['全部问题', stats.findings_total ?? 0, 'text-slate-900'],
          ['高风险', stats.blocker ?? 0, 'text-red-600'],
          ['需整改', stats.high ?? 0, 'text-amber-600'],
          ['提示', stats.hint ?? 0, 'text-slate-600'],
        ].map(([label, value, color]) => (
          <div key={label as string} className="rounded-xl border border-slate-200 bg-white px-4 py-3">
            <p className="text-xs text-slate-500">{label}</p>
            <p className={`mt-1 text-2xl font-bold ${color}`}>{value as number}</p>
          </div>
        ))}
      </div>

      <div className="mt-4 flex flex-wrap items-center gap-3 rounded-xl border border-slate-200 bg-white p-3 text-sm">
        <div className="flex gap-1">
          {[
            ['all', '全部'], ['blocker', '高风险'], ['high', '需整改'], ['hint', '提示'],
          ].map(([value, label]) => (
            <button key={value} onClick={() => setLevel(value)}
              className={`rounded-md px-3 py-1.5 text-xs ${level === value ? 'bg-blue-700 text-white' : 'text-slate-600 hover:bg-slate-100'}`}>
              {label}
            </button>
          ))}
        </div>
        <select className="rounded-md border border-slate-300 px-2 py-1.5 text-xs"
          value={source} onChange={(e) => setSource(e.target.value)}>
          <option value="all">全部来源</option>
          <option value="rule">规则检测</option>
          <option value="ai">AI 判断</option>
          <option value="retrieval">检索辅助</option>
          <option value="selfcheck">SelfCheck</option>
        </select>
        <span className="text-xs text-slate-500">当前 {findings.length} 条</span>
        <span className="ml-auto text-xs text-slate-400">
          需人工复核 {stats.need_human_review ?? 0} 条 · {report.checked_at || check.created_at}
        </span>
      </div>

      <div className="mt-5 grid gap-4 md:grid-cols-2">
        {findings.map((f: any) => (
          <FindingKnowledgeCard key={`${f.rule_id}-${f.rule_name}-${f.source}`} finding={f} />
        ))}
        {!findings.length && <p className="text-sm text-slate-500">当前筛选下没有问题。</p>}
      </div>

      {fixpack && <FixpackView fixpack={fixpack} />}
    </div>
  );
}