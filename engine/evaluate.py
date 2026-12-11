# -*- coding: utf-8 -*-
"""20 SKU 评测集生成 + 评测脚本
python -m engine.evaluate
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

from .engine import inspect
from .loader import default_rules_path, load_ruleset


def _base_payload() -> dict:
    return {
        "sku": "EVAL-001",
        "category": "3C_ACCESSORY",
        "market": "DE",
        "platform": "amazon",
        "attrs": {"battery": True, "wireless": True, "children": False},
        "listing": {"title": "", "bullet_points": [], "description": "", "language": "en"},
        "product": {
            "manufacturer_name": "Demo Manufacturer",
            "manufacturer_address": "Demo Address",
            "eu_rep_name": "",
            "eu_rep_address": "",
            "eu_rep_contact": "",
            "model_no": "EVAL-001",
            "batch_no": "B202612",
            "manual_text": "快速充电，适用于所有手机。",
            "battery_capacity": "",
            "battery_voltage": "",
            "battery_chemistry": "",
            "charging_port": "USB-C",
        },
        "supplier_docs": {"rohs_declaration": True},
        "certificates": [{"model_no": "EVAL-002", "valid_until": "2026-12-31"}],
        "images": [{"id": "main", "detected_symbols": ["ce_mark"]}],
        "enable_ai": True,
        "enable_retrieval": True,
        "enable_selfcheck": True,
    }


CASES = [
    ("E01", "最安全 100% 15W 无线充电器", ["absolute_claim"]),
    ("E02", "Best perfect wireless charger", ["absolute_claim"]),
    ("E03", "无线充电器，治疗颈椎疼痛", ["medical_claim"]),
    ("E04", "Clinically proven, doctor recommended charger", ["medical_claim"]),
    ("E05", "30-day money back guarantee", ["guarantee_claim"]),
    ("E06", "无条件退款，终身保修", ["guarantee_claim"]),
    ("E07", "CE FCC certified wireless charger", ["certification_misleading"]),
    ("E08", "FDA approved fast charger", ["certification_misleading"]),
    ("E09", "充电器说明：无警告、无注意事项", ["safety_info_missing"]),
    ("E10", "German market listing only in English", ["language_mismatch"]),
    ("E11", "证书型号 EVAL-002，与在售型号不一致", ["certificate_inconsistency"]),
    ("E12", "产品图片缺少 CE 标志", ["symbol_missing"]),
    ("E13", "15W 快充，兼容 iPhone 与 Android", []),
    ("E14", "USB-C 数据线，支持 60W 快充", []),
    ("E15", "最安全 100%，还能治疗疼痛", ["absolute_claim", "medical_claim"]),
    ("E16", "money back guarantee and CE FCC certified", ["guarantee_claim", "certification_misleading"]),
    ("E17", "说明书无警告，仅提供英文", ["safety_info_missing", "language_mismatch"]),
    ("E18", "证书型号不一致，且缺少 WEEE 标志", ["certificate_inconsistency", "symbol_missing"]),
    ("E19", "20000mAh 移动电源，支持 USB-C", []),
    ("E20", "Best 100% 充电器，治疗疼痛，终身保修，CE 认证", ["absolute_claim", "medical_claim", "guarantee_claim", "certification_misleading"]),
]


def build_eval_set() -> list[dict]:
    cases = []
    for cid, title, expected in CASES:
        payload = _base_payload()
        payload["sku"] = cid
        payload["listing"]["title"] = title
        payload["listing"]["description"] = title
        payload["product"]["model_no"] = cid
        payload["product"]["batch_no"] = "B202612"
        cases.append({"id": cid, "payload": payload, "expected_labels": expected})
    return cases


def evaluate() -> dict:
    ruleset = load_ruleset(default_rules_path())
    cases = build_eval_set()
    results = []
    total_expected = total_hit = total_predicted = total_false = 0
    latencies = []
    for case in cases:
        start = time.perf_counter()
        report = inspect(case["payload"], ruleset)
        latency = (time.perf_counter() - start) * 1000
        latencies.append(latency)
        predicted = set((report.get("selfcheck") or {}).get("label_list") or [])
        expected = set(case["expected_labels"])
        hit = expected & predicted
        false = predicted - expected
        total_expected += len(expected)
        total_hit += len(hit)
        total_predicted += len(predicted)
        total_false += len(false)
        results.append({
            "id": case["id"], "title": case["payload"]["listing"]["title"],
            "expected": sorted(expected), "predicted": sorted(predicted),
            "hit": sorted(hit), "false": sorted(false),
            "latency_ms": round(latency, 1),
        })
    coverage = (total_hit / total_expected) if total_expected else 1.0
    false_positive_rate = (total_false / total_predicted) if total_predicted else 0.0
    return {
        "dataset": "CrossCheck-EVAL-SYN-20",
        "note": "20 条合成演示评测集，不代表真实卖家样本；用于回归指标展示。",
        "total_cases": len(cases),
        "label_coverage": round(coverage, 4),
        "false_positive_rate": round(false_positive_rate, 4),
        "avg_latency_ms": round(sum(latencies) / len(latencies), 1),
        "results": results,
    }


def write_report(report: dict, out_dir: str | None = None) -> tuple[str, str]:
    out_dir = out_dir or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    json_path = os.path.join(out_dir, "evaluation_report.json")
    md_path = os.path.join(out_dir, "evaluation_report.md")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    lines = [
        "# CrossCheck 20 SKU 评测报告", "",
        f"- 数据集：{report['dataset']}（{report['total_cases']} 条）",
        f"- 标签覆盖率：{report['label_coverage'] * 100:.1f}%",
        f"- 误报率：{report['false_positive_rate'] * 100:.1f}%",
        f"- 平均时延：{report['avg_latency_ms']} ms", "",
        "> " + report["note"], "",
        "| 用例 | 期望标签 | 预测标签 |", "|---|---|---|",
    ]
    for r in report["results"]:
        lines.append(f"| {r['id']} | {', '.join(r['expected']) or '—'} | {', '.join(r['predicted']) or '—'} |")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return json_path, md_path


def main():
    eval_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "eval_set.json")
    with open(eval_path, "w", encoding="utf-8") as f:
        json.dump(build_eval_set(), f, ensure_ascii=False, indent=2)
    report = evaluate()
    json_path, md_path = write_report(report)
    print(json.dumps({k: report[k] for k in ("total_cases", "label_coverage", "false_positive_rate", "avg_latency_ms")}, ensure_ascii=False))
    print("EVAL_SET:", eval_path)
    print("JSON:", json_path)
    print("MARKDOWN:", md_path)


if __name__ == "__main__":
    main()