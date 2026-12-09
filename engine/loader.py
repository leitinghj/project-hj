# -*- coding: utf-8 -*-
"""规则库加载与校验：把 v0.2 核验版 YAML 转成 Rule / RuleSet"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Any

import yaml

PRIORITY_ORDER = {"blocker": 0, "high": 1, "hint": 2}
SUPPORTED_DETECTORS = {
    "field_missing", "field_check", "keyword_regex", "keyword_missing",
    "document_language", "text_language", "document_missing", "document_fields",
    "document_consistency", "image_logo", "image_logo_size", "image_logo_spec",
    "image_quality", "image_check", "logic_check",
}
REQUIRED_FIELDS = [
    "rule_id", "group", "name", "regulation", "clause", "detect_logic",
    "fix_template", "status", "priority",
]


class RuleValidationError(ValueError):
    """规则库结构或字段不合法"""


@dataclass(frozen=True)
class Rule:
    rule_id: str
    group: str
    name: str
    regulation: str
    clause: str
    clause_text: str
    source_url: str
    version: str
    effective_from: str
    market: str
    platform: str
    category: str
    priority: str
    detect_logic: dict
    fix_template: str
    case_refs: list
    status: str
    owner: str
    note: str
    verification: dict

    @property
    def priority_rank(self) -> int:
        return PRIORITY_ORDER.get(self.priority, 9)

    @property
    def detector_type(self) -> str:
        return str(self.detect_logic.get("type", ""))


@dataclass
class RuleSet:
    ruleset_version: str
    generated_at: str
    rules: list[Rule]
    by_id: dict[str, Rule]
    warnings: list[str] = field(default_factory=list)

    def get(self, rule_id: str) -> Rule:
        return self.by_id[rule_id]


def default_rules_path() -> str:
    return os.path.normpath(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                     "CrossCheck_欧盟3C规则库_v0.2_核验版.yaml")
    )


def load_ruleset(path: str | None = None, strict: bool = True) -> RuleSet:
    path = path or default_rules_path()
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    if not isinstance(data, dict) or "rules" not in data:
        raise RuleValidationError("YAML 顶层必须包含 rules 数组")

    warnings: list[str] = []
    rules: list[Rule] = []
    seen: set[str] = set()

    for i, item in enumerate(data.get("rules") or []):
        if not isinstance(item, dict):
            warnings.append(f"rules[{i}] 不是对象，已跳过")
            continue
        missing = [k for k in REQUIRED_FIELDS if not item.get(k)]
        if missing:
            warnings.append(f"rules[{i}] 缺少字段 {missing}，已跳过")
            continue
        rule_id = str(item["rule_id"]).strip()
        if rule_id in seen:
            warnings.append(f"重复 rule_id: {rule_id}，已跳过")
            continue
        seen.add(rule_id)

        detect = item.get("detect_logic")
        if not isinstance(detect, dict):
            warnings.append(f"{rule_id}: detect_logic 不是对象")
            if strict:
                continue
            detect = {}
        dtype = str(detect.get("type", ""))
        if dtype not in SUPPORTED_DETECTORS:
            warnings.append(f"{rule_id}: 未支持的 detector type={dtype!r}（保留为 skipped）")

        rules.append(Rule(
            rule_id=rule_id,
            group=str(item.get("group", "")),
            name=str(item.get("name", "")),
            regulation=str(item.get("regulation", "")),
            clause=str(item.get("clause", "")),
            clause_text=str(item.get("clause_text", "")),
            source_url=str(item.get("source_url", "")),
            version=str(item.get("version", "")),
            effective_from=str(item.get("effective_from", "")),
            market=str(item.get("market", "")),
            platform=str(item.get("platform", "")),
            category=str(item.get("category", "")),
            priority=str(item.get("priority", "hint")),
            detect_logic=detect,
            fix_template=str(item.get("fix_template", "")),
            case_refs=list(item.get("case_refs") or []),
            status=str(item.get("status", "draft")),
            owner=str(item.get("owner", "")),
            note=str(item.get("note", "")),
            verification=dict(item.get("verification") or {}),
        ))

    if strict and warnings:
        # 只对结构错误抛异常；未知 detector 保留为 skipped 并在报告中体现
        structural = [w for w in warnings if "缺少字段" in w or "不是对象" in w or "重复" in w]
        if structural:
            raise RuleValidationError("规则库存在结构错误：\n" + "\n".join(structural))

    return RuleSet(
        ruleset_version=str(data.get("ruleset", "unknown")),
        generated_at=str(data.get("generated_at", "")),
        rules=rules,
        by_id={r.rule_id: r for r in rules},
        warnings=warnings,
    )


def validate_ruleset(ruleset: RuleSet) -> dict:
    """返回可直接用于报告/CI 的校验摘要"""
    status_counts: dict[str, int] = {}
    detector_counts: dict[str, int] = {}
    for r in ruleset.rules:
        status_counts[r.status] = status_counts.get(r.status, 0) + 1
        detector_counts[r.detector_type] = detector_counts.get(r.detector_type, 0) + 1
    return {
        "ruleset": ruleset.ruleset_version,
        "total": len(ruleset.rules),
        "status_counts": status_counts,
        "detector_counts": detector_counts,
        "warnings": ruleset.warnings,
    }