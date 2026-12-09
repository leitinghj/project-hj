'use client';

import { useState } from 'react';

export default function FixpackView({ fixpack }: { fixpack: any }) {
  const [copied, setCopied] = useState(false);
  const [showText, setShowText] = useState(false);

  async function copyText() {
    await navigator.clipboard.writeText(fixpack.text || '');
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  }

  function download() {
    const blob = new Blob([fixpack.text || ''], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = fixpack.filename || 'fixpack.md';
    a.click();
    URL.revokeObjectURL(url);
  }

  return (
    <div className="mt-6 rounded-xl border border-slate-200 bg-white p-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="font-semibold">整改包</h2>
          <p className="mt-1 text-sm text-slate-600">{fixpack.summary}</p>
        </div>
        <div className="flex gap-2 text-xs">
          <button onClick={copyText} className="rounded-md border border-slate-300 px-3 py-1.5 hover:bg-slate-50">
            {copied ? '已复制' : '复制文本'}
          </button>
          <button onClick={download} className="rounded-md border border-slate-300 px-3 py-1.5 hover:bg-slate-50">下载 Markdown</button>
          <button onClick={() => setShowText(!showText)} className="rounded-md border border-slate-300 px-3 py-1.5 hover:bg-slate-50">
            {showText ? '收起文本' : '文本预览'}
          </button>
        </div>
      </div>

      <div className="mt-4 space-y-4">
        {(fixpack.groups || []).map((group: any) => (
          <section key={group.level}>
            <h3 className="mb-2 text-sm font-semibold text-slate-800">{group.label}（{group.items.length} 条）</h3>
            <div className="space-y-3">
              {group.items.map((item: any) => (
                <div key={`${item.rule_id}-${item.no}`} className="rounded-lg border border-slate-200 bg-slate-50 p-3">
                  <p className="text-sm font-medium">{item.no}. {item.title}</p>
                  <p className="mt-1 text-xs text-slate-500">{item.rule_id} · 置信度 {item.confidence}</p>
                  <p className="mt-2 text-sm text-slate-700"><span className="font-medium">证据：</span>{item.evidence}</p>
                  <p className="mt-1 text-sm text-blue-900"><span className="font-medium">改法：</span>{item.fix_hint}</p>
                  <p className="mt-1 text-xs text-slate-500">依据：{item.clause}</p>
                  {item.source_url && (
                    <a className="mt-1 block break-all text-xs text-blue-700 hover:underline" href={item.source_url} target="_blank" rel="noreferrer">
                      官方出处：{item.source_url}
                    </a>
                  )}
                  {item.need_human_review && <p className="mt-1 text-xs text-amber-600">需人工复核后执行</p>}
                </div>
              ))}
            </div>
          </section>
        ))}
      </div>

      {showText && (
        <textarea readOnly value={fixpack.text || ''} rows={16}
          className="code mt-4 w-full rounded-lg border border-slate-200 bg-slate-50 p-3 text-xs" />
      )}
    </div>
  );
}