'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { apiPost } from '@/lib/api';
import { coverageHint, MARKETS, PLATFORMS, PRODUCT_TYPES } from '@/lib/catalog';
import { buildPayload, DEMO_FORM } from '@/lib/demo-payload';

export default function HomePage() {
  const router = useRouter();
  const [form, setForm] = useState({ ...DEMO_FORM });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const set = (key: keyof typeof DEMO_FORM, value: unknown) =>
    setForm((f) => ({ ...f, [key]: value } as typeof DEMO_FORM));

  const setAiAssist = (enabled: boolean) => {
    setForm((f) => ({
      ...f,
      enableAI: enabled,
      enableRetrieval: enabled,
      enableSelfcheck: enabled,
    }));
  };

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError('');
    if (form.category === 'custom' && !form.customCategory.trim()) {
      setError('请填写自定义产品类目。');
      return;
    }
    if (form.market === 'custom' && !form.customMarket.trim()) {
      setError('请填写自定义目标市场。');
      return;
    }
    if (form.platform === 'custom' && !form.customPlatform.trim()) {
      setError('请填写自定义平台。');
      return;
    }
    setLoading(true);
    try {
      const record = await apiPost('/checks', buildPayload(form));
      router.push(`/checks/${record.id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="mx-auto max-w-4xl">
      <div className="mb-6 text-center">
        <p className="text-sm font-medium text-blue-700">CrossCheck · 海外电商合规体检</p>
        <h1 className="mt-2 text-3xl font-bold tracking-tight">粘贴商品信息，一键完成合规体检</h1>
        <p className="mx-auto mt-2 max-w-2xl text-sm leading-6 text-slate-600">
          选择类目、目标市场和平台，自动检查文案与资料风险，输出问题卡片、整改建议与官方依据。
        </p>
      </div>

      <form onSubmit={onSubmit} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <section>
          <h2 className="mb-4 text-sm font-semibold text-slate-800">1. 商品与市场</h2>
          <div className="grid gap-4 md:grid-cols-2">
            <label className="text-sm">
              <span className="mb-1 block font-medium">SKU</span>
              <input className="w-full rounded-lg border border-slate-300 px-3 py-2"
                value={form.sku} onChange={(e) => set('sku', e.target.value)} />
            </label>
            <label className="text-sm">
              <span className="mb-1 block font-medium">产品类目</span>
              <select className="w-full rounded-lg border border-slate-300 px-3 py-2"
                value={form.category} onChange={(e) => set('category', e.target.value)}>
                {PRODUCT_TYPES.map((p) => <option key={p.code} value={p.code}>{p.name}</option>)}
                <option value="custom">自定义（手动输入）</option>
              </select>
            </label>
            <label className="text-sm">
              <span className="mb-1 block font-medium">目标市场</span>
              <select className="w-full rounded-lg border border-slate-300 px-3 py-2"
                value={form.market} onChange={(e) => set('market', e.target.value)}>
                {MARKETS.map((m) => <option key={m.code} value={m.code}>{m.name}</option>)}
                <option value="custom">自定义（手动输入）</option>
              </select>
            </label>
            <label className="text-sm">
              <span className="mb-1 block font-medium">销售平台</span>
              <select className="w-full rounded-lg border border-slate-300 px-3 py-2"
                value={form.platform} onChange={(e) => set('platform', e.target.value)}>
                {PLATFORMS.map((p) => <option key={p.code} value={p.code}>{p.name}</option>)}
                <option value="custom">自定义（手动输入）</option>
              </select>
            </label>
          </div>

          {(form.category === 'custom' || form.market === 'custom' || form.platform === 'custom') && (
            <div className="mt-3 grid gap-3 rounded-lg border border-dashed border-blue-200 bg-blue-50 p-3 md:grid-cols-3">
              {form.category === 'custom' && (
                <input className="rounded-lg border border-slate-300 px-3 py-2 text-sm" placeholder="自定义产品类目（如：智能水杯）"
                  value={form.customCategory} onChange={(e) => set('customCategory', e.target.value)} />
              )}
              {form.market === 'custom' && (
                <input className="rounded-lg border border-slate-300 px-3 py-2 text-sm" placeholder="自定义目标市场（如：荷兰）"
                  value={form.customMarket} onChange={(e) => set('customMarket', e.target.value)} />
              )}
              {form.platform === 'custom' && (
                <input className="rounded-lg border border-slate-300 px-3 py-2 text-sm" placeholder="自定义平台（如：自建站）"
                  value={form.customPlatform} onChange={(e) => set('customPlatform', e.target.value)} />
              )}
            </div>
          )}

          <p className="mt-3 rounded-lg bg-slate-50 px-3 py-2 text-xs text-slate-600">
            {coverageHint(form.category, form.market, form.platform)}
          </p>
        </section>

        <section className="mt-6">
          <h2 className="mb-4 text-sm font-semibold text-slate-800">2. 商品文案</h2>
          <label className="block text-sm">
            <span className="mb-1 block font-medium">商品标题</span>
            <input className="w-full rounded-lg border border-slate-300 px-3 py-2"
              value={form.title} onChange={(e) => set('title', e.target.value)} />
          </label>
          <div className="mt-4 grid gap-4 md:grid-cols-2">
            <label className="block text-sm">
              <span className="mb-1 block font-medium">五点描述（每行一条）</span>
              <textarea rows={4} className="w-full rounded-lg border border-slate-300 px-3 py-2"
                value={form.bulletText} onChange={(e) => set('bulletText', e.target.value)} />
            </label>
            <label className="block text-sm">
              <span className="mb-1 block font-medium">详情描述</span>
              <textarea rows={4} className="w-full rounded-lg border border-slate-300 px-3 py-2"
                value={form.description} onChange={(e) => set('description', e.target.value)} />
            </label>
          </div>
        </section>

        <section className="mt-6">
          <h2 className="mb-3 text-sm font-semibold text-slate-800">3. 检查设置</h2>
          <div className="flex flex-wrap gap-x-6 gap-y-3 text-sm">
            <label className="flex items-center gap-2">
              <input type="checkbox" checked={form.battery} onChange={(e) => set('battery', e.target.checked)} />
              含电池
            </label>
            <label className="flex items-center gap-2">
              <input type="checkbox" checked={form.wireless} onChange={(e) => set('wireless', e.target.checked)} />
              无线功能
            </label>
            <label className="flex items-center gap-2">
              <span>语言</span>
              <select className="rounded-lg border border-slate-300 px-2 py-1"
                value={form.language} onChange={(e) => set('language', e.target.value)}>
                <option value="en">English</option>
                <option value="de">Deutsch</option>
                <option value="fr">Français</option>
              </select>
            </label>
            <label className="flex items-center gap-2 rounded-lg bg-blue-50 px-3 py-1.5 font-medium text-blue-800">
              <input type="checkbox" checked={form.enableAI && form.enableRetrieval && form.enableSelfcheck}
                onChange={(e) => setAiAssist(e.target.checked)} />
              AI 辅助分析（规则 + 检索 + SelfCheck）
            </label>
          </div>
          <details className="mt-3 text-xs text-slate-500">
            <summary className="cursor-pointer text-blue-700">高级：分别设置 AI 能力</summary>
            <div className="mt-2 flex flex-wrap gap-4 rounded-lg bg-slate-50 p-3">
              <label className="flex items-center gap-2">
                <input type="checkbox" checked={form.enableAI} onChange={(e) => set('enableAI', e.target.checked)} />
                AI 语义判断
              </label>
              <label className="flex items-center gap-2">
                <input type="checkbox" checked={form.enableRetrieval} onChange={(e) => set('enableRetrieval', e.target.checked)} />
                检索辅助
              </label>
              <label className="flex items-center gap-2">
                <input type="checkbox" checked={form.enableSelfcheck} onChange={(e) => set('enableSelfcheck', e.target.checked)} />
                SelfCheck 分析
              </label>
            </div>
          </details>
        </section>

        {error && (
          <div className="mt-4 rounded-lg border border-red-200 bg-red-50 p-3 text-sm text-red-700">
            <p className="font-medium">检查失败</p>
            <p className="mt-1 break-all">{error}</p>
            <p className="mt-2 text-xs">请确认规则引擎与 API 已启动。</p>
          </div>
        )}

        <div className="mt-6 flex flex-wrap items-center gap-3">
          <button type="submit" disabled={loading}
            className="rounded-lg bg-blue-700 px-6 py-2.5 text-sm font-medium text-white shadow-sm hover:bg-blue-800 disabled:opacity-50">
            {loading ? '正在检查…' : '开始体检'}
          </button>
          <button type="button" onClick={() => setForm({ ...DEMO_FORM })}
            className="rounded-lg border border-slate-300 px-4 py-2.5 text-sm text-slate-700 hover:bg-slate-50">
            填入示例
          </button>
        </div>
      </form>

      <p className="mt-4 text-center text-xs text-slate-500">
        演示使用规则库 v0.2 与结构化模拟证据；AI 判断结果默认需人工复核，不修改规则库。
      </p>
    </div>
  );
}