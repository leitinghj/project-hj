'use client';

import Link from 'next/link';
import { useEffect, useState } from 'react';
import { apiGet } from '@/lib/api';

export default function ChecksPage() {
  const [items, setItems] = useState<any[]>([]);
  const [error, setError] = useState('');

  useEffect(() => {
    apiGet('/checks').then((r) => setItems(r.items || [])).catch((e) => setError(e.message));
  }, []);

  return (
    <div>
      <div className="mb-5 flex items-center justify-between">
        <h1 className="text-2xl font-bold">检查历史</h1>
        <Link href="/" className="text-sm text-blue-700 hover:underline">新建检查</Link>
      </div>
      {error && <p className="text-sm text-red-600">{error}</p>}
      <div className="overflow-hidden rounded-xl border border-slate-200 bg-white">
        <table className="w-full text-left text-sm">
          <thead className="bg-slate-50 text-slate-600">
            <tr>
              <th className="px-4 py-3">检查编号</th>
              <th className="px-4 py-3">SKU</th>
              <th className="px-4 py-3">市场 / 平台</th>
              <th className="px-4 py-3">时间</th>
              <th className="px-4 py-3">问题数</th>
            </tr>
          </thead>
          <tbody>
            {items.map((c) => (
              <tr key={c.id} className="border-t border-slate-100 hover:bg-slate-50">
                <td className="px-4 py-3">
                  <Link className="text-blue-700 hover:underline" href={`/checks/${c.id}`}>{c.id}</Link>
                </td>
                <td className="px-4 py-3">{c.sku}</td>
                <td className="px-4 py-3">{c.market} / {c.platform}</td>
                <td className="px-4 py-3">{new Date(c.created_at).toLocaleString('zh-CN')}</td>
                <td className="px-4 py-3">{c.stats?.findings_total ?? '-'}</td>
              </tr>
            ))}
            {!items.length && (
              <tr><td colSpan={5} className="px-4 py-8 text-center text-slate-500">暂无检查记录，请先在首页发起体检。</td></tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}