# -*- coding: utf-8 -*-
"""规则路由：类目 × 市场 × 平台 × 属性 → 适用规则集"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .loader import Rule, RuleSet

EU_COUNTRIES = {
    "DE", "FR", "IT", "ES", "NL", "BE", "PL", "SE", "AT", "PT", "IE", "DK",
    "FI", "CZ", "SK", "HU", "RO", "BG", "HR", "SI", "LT", "LV", "EE", "LU",
    "MT", "CY", "EL", "GR",
}
MARKET_LANGUAGE = {
    "DE": "DE", "FR": "FR", "IT": "IT", "ES": "ES", "NL": "NL", "PL": "PL",
    "PT": "PT", "SE": "SV", "DK": "DA", "FI": "FI", "CZ": "CS", "AT": "DE",
    "BE": "NL", "IE": "EN", "LU": "FR",
}


def _tokens(s: str) -> set[str]:
    return {t.strip() for t in re.split(r"[/、,，;；\s]+", s or "") if t.strip()}


def market_matches(rule_market: str, market: str) -> bool:
    m = (market or "").strip().upper()
    tokens = {t.upper() for t in _tokens(rule_market)}
    if m in tokens:
        return True
    if "欧盟" in tokens and m in EU_COUNTRIES:
        return True
    return False


def platform_matches(rule_platform: str, platform: str) -> bool:
    p = (platform or "").strip().lower()
    tokens = {t.lower() for t in _tokens(rule_platform)}
    return "全平台" in tokens or p in tokens


CATEGORY_ALIASES = {
    "3C_ACCESSORY": ["3C 电子配件", "3C电子配件", "电子配件"],
    "3C 电子配件": ["3C 电子配件", "3C电子配件"],
    "TOY": ["玩具"],
    "COSMETIC": ["化妆品", "美妆"],
    "FOOD_CONTACT": ["食品接触"],
    "TEXTILE": ["纺织"],
}


def category_matches(rule_category: str, category: str, attrs: dict) -> bool:
    aliases = CATEGORY_ALIASES.get(category, [category])
    if not any(a and a in rule_category for a in aliases):
        return False
    if "含电池" in rule_category and not attrs.get("battery"):
        return False
    if "无线" in rule_category and not attrs.get("wireless"):
        return False
    if "儿童" in rule_category and not attrs.get("children"):
        return False
    return True


@dataclass
class RouteResult:
    matched: list[Rule] = field(default_factory=list)
    excluded: list[dict] = field(default_factory=list)

    @property
    def matched_ids(self) -> list[str]:
        return [r.rule_id for r in self.matched]

    def summary(self) -> dict:
        return {
            "matched_count": len(self.matched),
            "excluded_count": len(self.excluded),
            "matched_rules": [
                {"rule_id": r.rule_id, "name": r.name, "priority": r.priority,
                 "status": r.status, "detector": r.detector_type}
                for r in self.matched
            ],
            "excluded": self.excluded[:50],
        }


def route_rules(ruleset: RuleSet, category: str, market: str, platform: str,
                attrs: dict | None = None) -> RouteResult:
    attrs = attrs or {}
    result = RouteResult()
    for rule in ruleset.rules:
        reasons = []
        if not market_matches(rule.market, market):
            reasons.append(f"market={rule.market!r} 不匹配 {market!r}")
        if not platform_matches(rule.platform, platform):
            reasons.append(f"platform={rule.platform!r} 不匹配 {platform!r}")
        if not category_matches(rule.category, category, attrs):
            reasons.append(f"category/attrs={rule.category!r} 不匹配")
        if reasons:
            result.excluded.append({"rule_id": rule.rule_id, "reasons": reasons})
        else:
            result.matched.append(rule)
    result.matched.sort(key=lambda r: (r.priority_rank, r.rule_id))
    return result