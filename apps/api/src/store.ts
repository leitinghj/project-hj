import * as fs from 'node:fs';
import * as path from 'node:path';

const DATA_DIR = process.env.DATA_DIR || path.join(process.cwd(), 'data');
const FILE = path.join(DATA_DIR, 'checks.json');

function ensure() {
  if (!fs.existsSync(DATA_DIR)) fs.mkdirSync(DATA_DIR, { recursive: true });
  if (!fs.existsSync(FILE)) fs.writeFileSync(FILE, '[]', 'utf8');
}

function readAll(): any[] {
  ensure();
  try {
    const raw = fs.readFileSync(FILE, 'utf8');
    const data = JSON.parse(raw);
    return Array.isArray(data) ? data : [];
  } catch {
    return [];
  }
}

function writeAll(items: any[]) {
  ensure();
  fs.writeFileSync(FILE, JSON.stringify(items, null, 2), 'utf8');
}

export function saveCheck(payload: any, report: any) {
  const items = readAll();
  const record = {
    id: report.check_id,
    created_at: new Date().toISOString(),
    sku: payload.sku,
    category: payload.category,
    market: payload.market,
    platform: payload.platform,
    attrs: payload.attrs || {},
    ruleset: report.ruleset,
    stats: report.stats,
    payload,
    report,
  };
  const idx = items.findIndex((x) => x.id === record.id);
  if (idx >= 0) items[idx] = record;
  else items.push(record);
  writeAll(items);
  return record;
}

export function listChecks() {
  return readAll()
    .map((c) => ({
      id: c.id,
      created_at: c.created_at,
      sku: c.sku,
      category: c.category,
      market: c.market,
      platform: c.platform,
      ruleset: c.ruleset,
      stats: c.stats,
    }))
    .sort((a, b) => String(b.created_at).localeCompare(String(a.created_at)));
}

export function getCheck(id: string) {
  return readAll().find((x) => x.id === id);
}