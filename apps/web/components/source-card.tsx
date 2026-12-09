// 官方出处小卡片：可点击打开，并完整展示来源机构与网址
export function getSourceMeta(url: string) {
  const u = (url || '').toLowerCase();
  if (u.includes('eur-lex.europa.eu')) return { org: 'EUR-Lex · 欧盟法律数据库', title: '欧盟法规官方文本' };
  if (u.includes('sellercentral.amazon.com')) return { org: 'Amazon Seller Central', title: '平台政策与审核规则' };
  if (u.includes('lucid.verpackungsregister.org')) return { org: 'LUCID · 德国包装登记处', title: '包装 EPR 注册官方入口' };
  if (u.includes('ademe.fr')) return { org: 'ADEME · 法国环境署', title: '法国包装与 Triman 指南' };
  if (u.includes('mase.gov.it')) return { org: 'MASE · 意大利环境与能源安全部', title: '意大利包装标签规定' };
  if (u.includes('safety-gate-alerts')) return { org: 'EU Safety Gate', title: '欧盟产品安全警报数据库' };
  if (u.includes('publications.europa.eu')) return { org: 'EU Publications Office', title: '欧盟官方出版物' };
  return { org: '官方来源', title: '法规 / 政策出处' };
}

export default function SourceCard({ url }: { url?: string }) {
  if (!url) {
    return (
      <div className="mt-3 rounded-lg border border-dashed border-slate-300 p-3 text-xs text-slate-400">
        官方出处：待补充
      </div>
    );
  }
  const meta = getSourceMeta(url);
  return (
    <a
      href={url}
      target="_blank"
      rel="noreferrer"
      className="group mt-3 block rounded-lg border border-slate-200 bg-slate-50 p-3 transition hover:border-blue-300 hover:bg-blue-50"
    >
      <div className="flex items-start justify-between gap-3">
        <div>
          <p className="text-xs font-medium text-slate-500">{meta.org}</p>
          <p className="mt-0.5 text-sm font-medium text-slate-800">{meta.title}</p>
        </div>
        <span className="shrink-0 text-xs font-medium text-blue-700 group-hover:underline">打开官方出处 ↗</span>
      </div>
      <p className="mt-2 break-all font-mono text-[11px] leading-5 text-slate-500">{url}</p>
    </a>
  );
}