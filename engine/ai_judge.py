# -*- coding: utf-8 -*-
"""AI 判断层（独立于规则库）：
- 默认 offline：用语义启发式识别绝对化、医疗宣称、保证性承诺等；
- 可选 maas/openai：调用 OpenAI 兼容的 chat/completions 接口；
- 结果统一标记 source=ai、rule_status=ai-draft、need_human_review=True；
- 不修改、不写入规则库 YAML。
"""
from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from typing import Any

AI_VERSION = "0.1.0"


def _listing_text(payload: dict) -> tuple[str, list[str]]:
    listing = payload.get("listing") or {}
    parts = []
    fields = []
    for key in ("title", "description"):
        text = str(listing.get(key) or "")
        if text:
            parts.append(text)
            fields.append(key)
    bullets = listing.get("bullet_points") or []
    if isinstance(bullets, list) and bullets:
        parts.append("\n".join(str(x) for x in bullets))
        fields.append("bullet_points")
    return "\n".join(parts), fields


def _finding(rule_id: str, name: str, level: str, category: str,
             field: str, snippet: str, fix: str, confidence: float = 0.74) -> dict:
    return {
        "rule_id": rule_id,
        "rule_name": name,
        "rule_group": "AI 语义判断",
        "level": level,
        "rule_status": "ai-draft",
        "source": "ai",
        "clause": "AI 语义判定（非条款裁定）",
        "source_url": "",
        "fix_hint": fix,
        "case_refs": [],
        "evidence": {
            "type": "ai_semantic",
            "category": category,
            "field": field,
            "matched_text": snippet,
        },
        "confidence": confidence,
        "need_human_review": True,
    }


# 离线启发式：用于没有模型 Key 的本地演示，也作为在线失败时的兜底
OFFLINE_PATTERNS = [
    {
        "category": "absolute_claim",
        "rule_id": "AI-CLAIM-001",
        "name": "AI 判断：绝对化或误导性宣称",
        "level": "high",
        "confidence": 0.78,
        "fix": "将绝对化表述改为可验证的事实描述（如参数、认证、测试条件），避免 best/100%/最安全/第一 等表述。",
        "patterns": [
            r"\bbest\b", r"\bsafest\b", r"\b100\s*%", r"\bperfect\b",
            r"\bNo\.?\s*1\b", r"最安全", r"最畅销", r"第一", r"最佳", r"顶级", r"绝对",
        ],
    },
    {
        "category": "medical_claim",
        "rule_id": "AI-CLAIM-002",
        "name": "AI 判断：医疗或功效宣称风险",
        "level": "blocker",
        "confidence": 0.8,
        "fix": "删除或改写疾病治疗、预防、医学功效等表述；如确需使用，须具备目标市场要求的资质与证据，并转人工复核。",
        "patterns": [
            r"\bcure[sd]?\b", r"\btreat(?:ment|s|ing)?\b", r"\bdiagnose\b",
            r"\bprevent(?:s|ion)?\b", r"\bheal(?:s|ing)?\b", r"\btherapy\b",
            r"\bFDA\s+approved\b", r"\bclinically\s+proven\b", r"\bdoctor\s+recommended\b",
            r"治疗", r"治愈", r"医疗", r"医生推荐", r"临床证明", r"抗癌", r"减肥",
        ],
    },
    {
        "category": "guarantee_claim",
        "rule_id": "AI-CLAIM-003",
        "name": "AI 判断：无法证实的保证或承诺",
        "level": "high",
        "confidence": 0.72,
        "fix": "将保证性承诺改为有明确条件、期限与售后政策的描述，避免无条件保证效果或结果。",
        "patterns": [
            r"\bguarantee[sd]?\b", r"\bmoney\s+back\b", r"\bworry[-\s]?free\b",
            r"保证", r"无条件", r"永久", r"终身", r"百分百",
        ],
    },
]


def _offline_judge(payload: dict) -> list[dict]:
    text, _ = _listing_text(payload)
    if not text.strip():
        return []
    findings: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for group in OFFLINE_PATTERNS:
        for pattern in group["patterns"]:
            try:
                matches = list(re.finditer(pattern, text, re.IGNORECASE))
            except re.error:
                continue
            for m in matches[:2]:
                snippet = text[max(0, m.start() - 20): m.end() + 20].replace("\n", " ")
                key = (group["category"], snippet)
                if key in seen:
                    continue
                seen.add(key)
                findings.append(_finding(
                    group["rule_id"], group["name"], group["level"], group["category"],
                    "listing", snippet, group["fix"], group["confidence"],
                ))
    return findings


def _online_judge(payload: dict, mode: str) -> tuple[list[dict], dict]:
    text, _ = _listing_text(payload)
    base_url = os.getenv("MAAS_API_URL") if mode == "maas" else os.getenv("OPENAI_BASE_URL")
    api_key = os.getenv("MAAS_API_KEY") if mode == "maas" else os.getenv("OPENAI_API_KEY")
    model = os.getenv("MAAS_MODEL") if mode == "maas" else os.getenv("OPENAI_MODEL")
    if not base_url or not api_key:
        return [], {"error": f"{mode} 未配置 API URL/Key，已回退离线判断"}
    model = model or ("DeepSeek-V4.1-Flash-1017" if mode == "maas" else "default")

    prompt = (
        "你是跨境电商合规审核助手。请审查以下 listing 文案，识别绝对化、医疗/功效、保证性承诺、误导性认证等问题。"
        "只输出 JSON 数组，每项字段：category（absolute_claim/medical_claim/guarantee_claim/other）、"
        "severity（blocker/high/hint）、evidence（命中的原文片段）、fix（中文整改建议）、confidence（0-1）。"
        "没有发现问题则输出 []。文案如下：\n" + text[:12000]
    )
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.1,
    }).encode("utf-8")
    endpoint = base_url if base_url.rstrip("/").endswith("/chat/completions") else base_url.rstrip("/") + "/chat/completions"
    req = urllib.request.Request(
        endpoint,
        data=body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
        content = raw["choices"][0]["message"]["content"]
        content = re.sub(r"^```(?:json)?\s*|\s*```$", "", content.strip())
        items = json.loads(content)
        findings = []
        for item in items if isinstance(items, list) else []:
            if not isinstance(item, dict):
                continue
            category = str(item.get("category") or "other")
            severity = str(item.get("severity") or "high")
            if severity not in ("blocker", "high", "hint"):
                severity = "high"
            findings.append(_finding(
                "AI-ONLINE-001", f"AI 判断：{category}", severity, category,
                "listing", str(item.get("evidence") or "")[:300],
                str(item.get("fix") or "请人工复核该表述"),
                float(item.get("confidence") or 0.7),
            ))
        return findings, {"provider": mode, "model": model, "online": True}
    except Exception as e:
        return [], {"error": f"在线调用失败：{type(e).__name__}: {e}；已回退离线判断"}


def judge_listing(payload: dict) -> tuple[list[dict], dict]:
    mode = os.getenv("AI_JUDGE_MODE", "offline").lower()
    enabled = os.getenv("AI_JUDGE_ENABLED", "true").lower() not in ("0", "false", "off")
    if not enabled:
        return [], {"enabled": False, "mode": "disabled", "version": AI_VERSION}

    meta: dict[str, Any] = {"enabled": True, "mode": mode, "version": AI_VERSION}
    findings: list[dict] = []
    if mode in ("maas", "openai"):
        online_findings, online_meta = _online_judge(payload, mode)
        meta.update(online_meta)
        findings = online_findings
        if not online_findings:
            findings = _offline_judge(payload)
            meta["fallback"] = "offline"
    else:
        findings = _offline_judge(payload)
        meta["provider"] = "offline-heuristic"
    meta["findings"] = len(findings)
    return findings, meta