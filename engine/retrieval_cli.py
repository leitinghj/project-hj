# -*- coding: utf-8 -*-
"""检索基线 CLI：
python -m engine.retrieval_cli --input engine/samples/wlc_pro_001.json
"""
from __future__ import annotations

import argparse
import json
import os

from .loader import default_rules_path, load_ruleset
from .retrieval_baseline import retrieve


def main() -> int:
    parser = argparse.ArgumentParser(description="CrossCheck 不训练检索基线")
    parser.add_argument("--rules", default=default_rules_path())
    parser.add_argument("--input", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "samples", "wlc_pro_001.json"))
    parser.add_argument("--out", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out", "retrieval_baseline_report.json"))
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()

    ruleset = load_ruleset(args.rules)
    payload = json.load(open(args.input, encoding="utf-8"))
    listing = payload.get("listing") or {}
    text = "\n".join([
        str(listing.get("title") or ""),
        "\n".join(listing.get("bullet_points") or []),
        str(listing.get("description") or ""),
    ])
    report = retrieve(ruleset, text, top_k=args.top_k)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print("=" * 62)
    print("CrossCheck 不训练检索基线（TF-IDF）")
    print("规则库:", report["ruleset"], "| 文档数:", report["stats"]["documents"])
    print("命中:", report["stats"]["hits"], "| 最高分:", report["stats"]["top_score"])
    print("-" * 62)
    for r in report["results"]:
        print(f"{r['score']:.3f}  {r['rule_id']:<14} {r['name']}")
        print("       匹配词:", ", ".join(r["matched_terms"][:8]))
    print("报告已写入:", args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())