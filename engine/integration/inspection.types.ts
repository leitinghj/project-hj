// CrossCheck 判定引擎请求类型（与 engine/samples/wlc_pro_001.json 对齐）
export interface InspectRequest {
  sku: string;
  category: string;
  market: string;
  platform: string;
  attrs?: Record<string, boolean>;
  listing?: {
    title?: string;
    bullet_points?: string[];
    description?: string;
    language?: string;
    [key: string]: unknown;
  };
  product?: Record<string, unknown>;
  supplier_docs?: Record<string, unknown>;
  images?: Array<Record<string, unknown>>;
  certificates?: Array<Record<string, unknown>>;
  [key: string]: unknown;
}

export interface Finding {
  rule_id: string;
  rule_name: string;
  rule_group: string;
  level: 'blocker' | 'high' | 'hint';
  rule_status: 'verified' | 'draft';
  clause: string;
  source_url: string;
  fix_hint: string;
  case_refs: string[];
  evidence: Record<string, unknown>;
  confidence: number;
  need_human_review: boolean;
}

export interface InspectionReport {
  engine_version: string;
  check_id: string;
  checked_at: string;
  ruleset: string;
  input_summary: Record<string, unknown>;
  route: {
    matched_count: number;
    excluded_count: number;
    matched_rules: Array<Record<string, unknown>>;
    excluded: Array<Record<string, unknown>>;
  };
  rules_considered: string[];
  findings: Finding[];
  skipped: Array<{ rule_id: string; rule_name: string; reason: string }>;
  stats: {
    findings_total: number;
    blocker: number;
    high: number;
    hint: number;
    need_human_review: number;
    skipped: number;
  };
}