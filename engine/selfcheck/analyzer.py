# -*- coding: utf-8 -*-
"""SelfCheck 小模型分析器：标签分流结果 → 风险判断与总结"""
from __future__ import annotations

from .label_router import build_context, load_or_train
from .labels import LABELS
from ..case_rag import retrieve_cases


def _listing_text(payload: dict) -> str:
    listing = payload.get("listing") or {}
    return "\n".join([
        str(listing.get("title") or ""),
        "\n".join(listing.get("bullet_points") or []),
        str(listing.get("description") or ""),
    ])


def _finding(label: str, confidence: float, context: dict, ruleset) -> dict:
    info = LABELS.get(label, {"name": label, "level": "high", "fix": "请人工复核该风险。"})
    related = context.get("related_rules") or []
    cases = context.get("cases") or []
    fix = info["fix"]
    if related:
        try:
            fix = ruleset.get(related[0]).fix_template or fix
        except Exception:
            pass
    return {
        "rule_id": f"SC-{label.upper()}-001",
        "rule_name": f"SelfCheck：{info['name']}",
        "rule_group": "SelfCheck 小模型分析",
        "level": info["level"],
        "rule_status": "selfcheck-draft",
        "source": "selfcheck",
        "clause": "SelfCheck 标签分流与语义分析（非条款裁定）",
        "source_url": "",
        "fix_hint": fix,
        "case_refs": [c["case_id"] for c in cases],
        "evidence": {
            "type": "selfcheck",
            "label": label,
            "confidence": confidence,
            "category": context.get("category"),
            "market": context.get("market"),
            "platform": context.get("platform"),
            "related_rules": related,
            "matched_terms": context.get("matched_terms", [])[:8],
            "cases": cases,
        },
        "confidence": round(min(confidence, 0.95), 3),
        "need_human_review": True,
    }


def analyze(payload: dict, ruleset, model=None) -> dict:
    model = model or load_or_train(ruleset)
    context = build_context(payload, ruleset, model)
    context["cases"] = retrieve_cases(_listing_text(payload), top_k=2)
    labels = context.get("labels") or []
    findings = [
        _finding(item["label"], item["confidence"], context, ruleset)
        for item in labels
    ]
    if labels:
        names = [LABELS.get(x["label"], {}).get("name", x["label"]) for x in labels[:4]]
        case_text = ""
        if context["cases"]:
            case_text = "参考案例：" + "、".join(c["case_id"] for c in context["cases"]) + "。"
        summary = (
            "SelfCheck 标签分流识别出 " + str(len(labels)) + " 类风险：" + "、".join(names) + "。"
            + case_text +
            "建议优先处理高风险与证书/认证一致性问题，再按规则卡片逐项整改；所有结果需人工复核。"
        )
    else:
        summary = "SelfCheck 未从当前文案中识别出明确风险标签；请补充 listing、说明书或图片证据后再检查。"
    return {
        "engine": "SelfCheck",
        "model_version": "selfcheck-label-router-v0.1",
        "context": context,
        "findings": findings,
        "summary": summary,
        "stats": {"labels": len(labels), "findings": len(findings), "cases": len(context["cases"])},
    }