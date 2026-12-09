# -*- coding: utf-8 -*-
"""SelfCheck 示例：python -m engine.selfcheck.cli"""
from __future__ import annotations

import argparse
import json
import os

from ..loader import default_rules_path, load_ruleset
from .analyzer import analyze


def main():
    parser = argparse.ArgumentParser(description="SelfCheck 小模型示例")
    parser.add_argument("--input", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "samples", "wlc_pro_001.json"))
    parser.add_argument("--out", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "out", "selfcheck_report.json"))
    args = parser.parse_args()
    ruleset = load_ruleset(default_rules_path())
    payload = json.load(open(args.input, encoding="utf-8"))
    report = analyze(payload, ruleset)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("=" * 60)
    print("SelfCheck 小模型分析")
    print("标签数:", report["stats"]["labels"], "findings:", report["stats"]["findings"])
    print("总结:", report["summary"])
    print("-" * 60)
    for f in report["findings"]:
        print(f"[{f['level'].upper()}] {f['rule_name']} | 置信度 {f['confidence']}")
    print("报告:", args.out)


if __name__ == "__main__":
    main()