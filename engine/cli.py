# -*- coding: utf-8 -*-
"""命令行示例：
python -m engine.cli --input engine/samples/wlc_pro_001.json
python -m engine.cli --verified-only --out engine/out/verified_only_report.json
"""
from __future__ import annotations

import argparse
import json
import os

from .engine import inspect
from .loader import default_rules_path, load_ruleset, validate_ruleset


def main() -> int:
    parser = argparse.ArgumentParser(description="CrossCheck 规则判定引擎示例")
    parser.add_argument("--rules", default=default_rules_path(), help="规则库 YAML 路径")
    parser.add_argument("--input", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "samples", "wlc_pro_001.json"),
        help="检查输入 JSON")
    parser.add_argument("--out", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out", "sample_report.json"),
        help="输出报告路径")
    parser.add_argument("--verified-only", action="store_true", help="只使用 verified 规则")
    parser.add_argument("--retrieval", action="store_true", help="额外启用不训练检索基线")
    args = parser.parse_args()

    ruleset = load_ruleset(args.rules)
    summary = validate_ruleset(ruleset)
    with open(args.input, "r", encoding="utf-8") as f:
        payload = json.load(f)
    if args.retrieval:
        payload["enable_retrieval"] = True

    include = {"verified"} if args.verified_only else None
    report = inspect(payload, ruleset, include_statuses=include)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    s = report["stats"]
    print("=" * 62)
    print("CrossCheck 规则引擎示例")
    print("规则库:", ruleset.ruleset_version, "| 规则数:", summary["total"],
          "| 状态:", summary["status_counts"])
    print("本次检查:", report["check_id"], "| SKU:", report["input_summary"]["sku"])
    print("路由:", report["route"]["matched_count"], "条规则匹配，",
          report["route"]["excluded_count"], "条被排除")
    print("结果: findings=%d (blocker=%d, high=%d, hint=%d), skipped=%d" %
          (s["findings_total"], s["blocker"], s["high"], s["hint"], s["skipped"]))
    print("-" * 62)
    for f in report["findings"][:12]:
        print("[%s] %-12s %s" % (f["level"].upper(), f["rule_id"], f["rule_name"]))
        print("       证据:", json.dumps(f["evidence"], ensure_ascii=False)[:120])
    print("..." if len(report["findings"]) > 12 else "")
    print("报告已写入:", args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())