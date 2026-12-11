# -*- coding: utf-8 -*-
"""判定引擎主流程：route → detectors → findings/report"""
from __future__ import annotations

import datetime
import uuid
from typing import Iterable

from .ai_judge import judge_listing
from .detectors import run_detector
from .loader import RuleSet
from .retrieval_baseline import retrieve
from .router import route_rules

PRIORITY_ORDER = {"blocker": 0, "high": 1, "hint": 2}
ENGINE_VERSION = "0.1.0"


def _now_iso() -> str:
    tz = datetime.timezone(datetime.timedelta(hours=8))
    return datetime.datetime.now(tz).isoformat(timespec="seconds")


def _check_id() -> str:
    return "CHK-" + datetime.datetime.now().strftime("%Y%m%d") + "-" + uuid.uuid4().hex[:6].upper()


def inspect(payload: dict, ruleset: RuleSet,
            include_statuses: Iterable[str] | None = None) -> dict:
    """执行一次检查。

    payload 必填：sku / category / market / platform
    include_statuses：只使用指定状态的规则，如 {"verified"}；None 表示全部
    """
    for field in ("sku", "category", "market", "platform"):
        if not payload.get(field):
            raise ValueError(f"payload 缺少必填字段: {field}")

    attrs = payload.get("attrs") or {}
    ocr_meta: dict = {"enabled": False}
    if payload.get("enable_ocr", False):
        from .ocr_adapter import enrich_payload_images
        ocr_meta = {"enabled": True, "images": enrich_payload_images(payload)}
    route = route_rules(ruleset, payload["category"], payload["market"],
                        payload["platform"], attrs)

    statuses = set(include_statuses) if include_statuses is not None else None
    findings: list[dict] = []
    skipped: list[dict] = []
    considered: list[str] = []

    for rule in route.matched:
        if statuses is not None and rule.status not in statuses:
            continue
        considered.append(rule.rule_id)
        result = run_detector(rule, payload)
        findings.extend(result.findings)
        skipped.extend(result.skipped)

    ai_findings: list[dict] = []
    ai_meta: dict = {"enabled": False, "mode": "disabled"}
    if payload.get("enable_ai", True):
        ai_findings, ai_meta = judge_listing(payload)
        findings.extend(ai_findings)

    retrieval_findings: list[dict] = []
    retrieval_meta: dict = {"enabled": False}
    if payload.get("enable_retrieval", False):
        listing = payload.get("listing") or {}
        text = "\n".join([
            str(listing.get("title") or ""),
            "\n".join(listing.get("bullet_points") or []),
            str(listing.get("description") or ""),
        ])
        retrieval_report = retrieve(ruleset, text, top_k=int(payload.get("retrieval_top_k") or 5))
        retrieval_findings = retrieval_report["findings"]
        findings.extend(retrieval_findings)
        retrieval_meta = {
            "enabled": True,
            "mode": retrieval_report["mode"],
            "hits": retrieval_report["stats"]["hits"],
            "top_score": retrieval_report["stats"]["top_score"],
        }

    selfcheck_findings: list[dict] = []
    selfcheck_meta: dict = {"enabled": False}
    if payload.get("enable_selfcheck", False):
        from .selfcheck.analyzer import analyze as selfcheck_analyze
        sc_report = selfcheck_analyze(payload, ruleset)
        selfcheck_findings = sc_report["findings"]
        findings.extend(selfcheck_findings)
        selfcheck_meta = {
            "enabled": True,
            "engine": sc_report["engine"],
            "model_version": sc_report["model_version"],
            "labels": sc_report["stats"]["labels"],
            "label_list": [x["label"] for x in (sc_report.get("context") or {}).get("labels", [])],
            "cases": (sc_report.get("context") or {}).get("cases", []),
            "summary": sc_report["summary"],
        }

    findings.sort(key=lambda f: (PRIORITY_ORDER.get(f.get("level"), 9), f.get("rule_id", "")))

    stats = {
        "findings_total": len(findings),
        "blocker": sum(1 for f in findings if f["level"] == "blocker"),
        "high": sum(1 for f in findings if f["level"] == "high"),
        "hint": sum(1 for f in findings if f["level"] == "hint"),
        "need_human_review": sum(1 for f in findings if f.get("need_human_review")),
        "skipped": len(skipped),
        "ai_findings": len(ai_findings),
        "retrieval_findings": len(retrieval_findings),
        "selfcheck_findings": len(selfcheck_findings),
        "ocr_images": len(ocr_meta.get("images", [])),
    }

    return {
        "engine_version": ENGINE_VERSION,
        "check_id": _check_id(),
        "checked_at": _now_iso(),
        "ruleset": ruleset.ruleset_version,
        "input_summary": {
            "sku": payload.get("sku"),
            "category": payload.get("category"),
            "market": payload.get("market"),
            "platform": payload.get("platform"),
            "attrs": attrs,
        },
        "route": route.summary(),
        "rules_considered": considered,
        "findings": findings,
        "skipped": skipped,
        "stats": stats,
        "ai": ai_meta,
        "retrieval": retrieval_meta,
        "selfcheck": selfcheck_meta,
        "ocr": ocr_meta,
    }