import type { Metadata } from 'next';
import Link from 'next/link';
import './globals.css';

export const metadata: Metadata = {
  title: 'CrossCheck · 跨境电商合规体检',
  description: '上架前体检 · 整改包生成 · 规则可溯源',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="zh-CN">
      <body className="min-h-screen text-slate-900">
        <header className="sticky top-0 z-20 border-b border-slate-200/80 bg-white/95 backdrop-blur">
          <div className="mx-auto flex max-w-6xl items-center justify-between px-5 py-3">
            <Link href="/" className="flex items-center gap-2">
              <span className="flex h-7 w-7 items-center justify-center rounded-lg bg-blue-700 text-sm font-bold text-white">C</span>
              <span className="text-lg font-bold text-blue-700">CrossCheck</span>
              <span className="hidden text-xs text-slate-400 sm:inline">海外电商合规工作台</span>
            </Link>
            <nav className="flex gap-5 text-sm text-slate-600">
              <Link href="/" className="hover:text-blue-700">开始体检</Link>
              <Link href="/checks" className="hover:text-blue-700">检查历史</Link>
              <Link href="/rules" className="hover:text-blue-700">规则库</Link>
            </nav>
          </div>
        </header>
        <main className="mx-auto max-w-6xl px-5 py-7">{children}</main>
        <footer className="border-t border-slate-200 bg-white/70 py-4 text-center text-xs text-slate-500">
          CrossCheck MVP · 风险提示与整改建议，不构成合规裁定
        </footer>
      </body>
    </html>
  );
}