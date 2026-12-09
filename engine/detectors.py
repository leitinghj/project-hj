# -*- coding: utf-8 -*-
"""判定器：按规则卡片 detect_logic 执行检查，输出 findings + evidence"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from .loader import Rule
from .router import MARKET_LANGUAGE

MISSING = object()


@dataclass
class DetectorResult:
    findings: list[dict] = field(default_factory=list)
    skipped: list[dict] = field(default_factory=list)


def _containers(req: dict) -> list[dict]:
    keys = ["product", "listing", "seller_central", "supplier_docs", "documents",
            "packaging", "manual", "certificates_data", "image_analysis"]
    out = []
    for k in keys:
        v = req.get(k)
        if isinstance(v, dict):
            out.append(v)
    return out


def find_value(req: dict, field_name: str) -> tuple[Any, bool]:
    """在 product / listing / seller_central / supplier_docs / documents 中查找字段"""
    for c in _containers(req):
        if field_name in c:
            v = c[field_name]
            if v not in (None, "", [], {}):
                return v, True
    return None, False


def _listing_text(listing: dict, scope: str) -> str:
    if scope == "title":
        return str(listing.get("title") or "")
    if scope == "bullet_points":
        v = listing.get("bullet_points") or []
        return "\n".join(v) if isinstance(v, list) else str(v)
    if scope == "description":
        return str(listing.get("description") or "")
    if scope in ("listing", "listing_text"):
        parts = [str(listing.get("title") or "")]
        bp = listing.get("bullet_points") or []
        parts.extend(bp if isinstance(bp, list) else [str(bp)])
        parts.append(str(listing.get("description") or ""))
        return "\n".join([p for p in parts if p])
    return ""


def scope_text(req: dict, scope: str) -> str:
    listing = req.get("listing") if isinstance(req.get("listing"), dict) else {}
    product = req.get("product") if isinstance(req.get("product"), dict) else {}
    packaging = req.get("packaging") if isinstance(req.get("packaging"), dict) else {}
    manual = req.get("manual") if isinstance(req.get("manual"), dict) else {}

    if scope in ("title", "bullet_points", "description", "listing", "listing_text"):
        return _listing_text(listing, scope)
    if scope == "manual":
        return str(product.get("manual_text") or manual.get("text") or req.get("manual_text") or "")
    if scope == "packaging":
        return str(product.get("packaging_text") or packaging.get("text") or req.get("packaging_text") or "")
    if scope in ("product_label", "product"):
        return str(product.get("label_text") or req.get("product_label_text") or "")
    if scope in ("battery_label",):
        return str(product.get("battery_label_text") or "")
    if scope in ("supplier_docs",):
        docs = req.get("supplier_docs") or req.get("documents") or {}
        return " ".join(str(k) for k, v in docs.items() if v) if isinstance(docs, dict) else ""
    if scope == "seller_central":
        sc = req.get("seller_central") or {}
        return " ".join(str(v) for v in sc.values() if isinstance(v, str))
    return ""


def _new_finding(rule: Rule, evidence: dict, confidence: float,
                 need_human_review: bool = False) -> dict:
    return {
        "rule_id": rule.rule_id,
        "rule_name": rule.name,
        "rule_group": rule.group,
        "level": rule.priority,
        "rule_status": rule.status,
        "clause": rule.clause,
        "source_url": rule.source_url,
        "fix_hint": rule.fix_template,
        "case_refs": rule.case_refs,
        "evidence": evidence,
        "confidence": round(float(confidence), 3),
        "need_human_review": bool(need_human_review),
    }


def _skipped(rule: Rule, reason: str) -> dict:
    return {"rule_id": rule.rule_id, "rule_name": rule.name, "reason": reason}


def detect_field_missing(rule: Rule, req: dict) -> DetectorResult:
    fields = rule.detect_logic.get("fields") or []
    missing = []
    for f in fields:
        _, ok = find_value(req, str(f))
        if not ok:
            missing.append(str(f))
    if not missing:
        return DetectorResult()
    return DetectorResult(findings=[_new_finding(rule, {
        "type": "field_missing",
        "missing_fields": missing,
        "checked_in": ["product", "listing", "seller_central", "supplier_docs", "documents"],
    }, 1.0)])


def detect_field_check(rule: Rule, req: dict) -> DetectorResult:
    fields = rule.detect_logic.get("fields") or []
    expected = rule.detect_logic.get("expected")
    actual = None
    for f in fields:
        v, ok = find_value(req, str(f))
        if ok:
            actual = v
            break
    if actual is None:
        return DetectorResult(skipped=[_skipped(rule, "字段不存在，无法判定")])
    if str(actual).lower() != str(expected).lower():
        return DetectorResult(findings=[_new_finding(rule, {
            "type": "field_check", "field": fields, "expected": expected, "actual": actual,
        }, 0.9)])
    return DetectorResult()


def detect_keyword_regex(rule: Rule, req: dict) -> DetectorResult:
    patterns = rule.detect_logic.get("patterns") or []
    scopes = rule.detect_logic.get("scope") or rule.detect_logic.get("scopes") or []
    matches = []
    searched = []
    for scope in scopes:
        text = scope_text(req, str(scope))
        if not text:
            continue
        searched.append(scope)
        for p in patterns:
            try:
                for m in re.finditer(str(p), text, re.IGNORECASE):
                    matches.append({
                        "pattern": str(p),
                        "field": str(scope),
                        "snippet": text[max(0, m.start() - 12): m.end() + 12].replace("\n", " "),
                    })
                    break
            except re.error:
                continue
    if not searched:
        return DetectorResult(skipped=[_skipped(rule, "范围内无文本可检查")])
    if matches:
        return DetectorResult(findings=[_new_finding(rule, {
            "type": "keyword_regex", "matches": matches[:5], "searched_fields": searched,
        }, 1.0)])
    return DetectorResult()


def detect_keyword_missing(rule: Rule, req: dict) -> DetectorResult:
    keywords = [str(k) for k in (rule.detect_logic.get("keywords") or [])]
    scopes = rule.detect_logic.get("scope") or rule.detect_logic.get("scopes") or []
    combined = []
    searched = []
    for scope in scopes:
        text = scope_text(req, str(scope))
        if text:
            searched.append(str(scope))
            combined.append(text)
    if not combined:
        return DetectorResult(skipped=[_skipped(rule, "范围内无文本可检查（可能缺少说明书/包装文本）")])
    haystack = "\n".join(combined)
    missing = [k for k in keywords if k not in haystack]
    if missing:
        confidence = 0.75 if "manual" in searched else 0.6
        return DetectorResult(findings=[_new_finding(rule, {
            "type": "keyword_missing", "missing_keywords": missing,
            "searched_fields": searched,
        }, confidence, need_human_review=confidence < 0.8)])
    return DetectorResult()


def detect_document_language(rule: Rule, req: dict) -> DetectorResult:
    required = [str(x).upper() for x in (rule.detect_logic.get("required") or [])]
    listing = req.get("listing") if isinstance(req.get("listing"), dict) else {}
    product = req.get("product") if isinstance(req.get("product"), dict) else {}
    lang = listing.get("language") or product.get("language")
    market = str(req.get("market") or "")
    target = MARKET_LANGUAGE.get(market.upper())
    if target and target not in required:
        required.append(target)
    if not lang:
        return DetectorResult(findings=[_new_finding(rule, {
            "type": "document_language", "language": None, "required": required,
            "target_language": target,
        }, 0.6, need_human_review=True)])
    # 目标市场语言优先：在 DE 销售时 listing/说明书必须为 DE，不能因为 required 里含 EN 就放行
    if target:
        if str(lang).upper() != target:
            return DetectorResult(findings=[_new_finding(rule, {
                "type": "document_language", "language": lang, "target_language": target,
                "required": required,
            }, 0.95)])
        return DetectorResult()
    if str(lang).upper() not in required:
        return DetectorResult(findings=[_new_finding(rule, {
            "type": "document_language", "language": lang, "required": required,
        }, 0.9)])
    return DetectorResult()


def _docs(req: dict) -> dict:
    docs = req.get("supplier_docs") or req.get("documents") or {}
    return docs if isinstance(docs, dict) else {}


def detect_document_missing(rule: Rule, req: dict) -> DetectorResult:
    docs = _docs(req)
    missing = [str(d) for d in (rule.detect_logic.get("documents") or []) if not docs.get(str(d))]
    if not missing:
        return DetectorResult()
    return DetectorResult(findings=[_new_finding(rule, {
        "type": "document_missing", "missing_documents": missing,
        "available_documents": [k for k, v in docs.items() if v],
    }, 0.95)])


def detect_document_fields(rule: Rule, req: dict) -> DetectorResult:
    document = str(rule.detect_logic.get("document") or "")
    required = [str(x) for x in (rule.detect_logic.get("required") or [])]
    docs = _docs(req)
    doc = docs.get(document) or req.get(document)
    if not isinstance(doc, dict):
        return DetectorResult(findings=[_new_finding(rule, {
            "type": "document_missing", "document": document, "missing_fields": required,
        }, 0.9)])
    missing = [f for f in required if doc.get(f) in (None, "", [], {})]
    if missing:
        return DetectorResult(findings=[_new_finding(rule, {
            "type": "document_fields", "document": document, "missing_fields": missing,
        }, 0.9)])
    return DetectorResult()


def detect_document_consistency(rule: Rule, req: dict) -> DetectorResult:
    fields = [str(x) for x in (rule.detect_logic.get("fields") or [])]
    if len(fields) < 2:
        return DetectorResult(skipped=[_skipped(rule, "consistency fields 不足 2 个")])
    product = req.get("product") if isinstance(req.get("product"), dict) else {}
    certs = req.get("certificates") or []
    cert = certs[0] if certs and isinstance(certs[0], dict) else {}
    mapping = {
        "model_no": product.get("model_no"),
        "certificate_model": cert.get("model_no"),
        "energy_class": product.get("energy_class"),
        "power_consumption": product.get("power_consumption"),
    }
    left = mapping.get(fields[0], find_value(req, fields[0])[0])
    right = mapping.get(fields[1], find_value(req, fields[1])[0])
    if not left or not right:
        return DetectorResult(skipped=[_skipped(rule, f"字段缺失：{fields[0]}/{fields[1]}")])
    if str(left).strip() != str(right).strip():
        return DetectorResult(findings=[_new_finding(rule, {
            "type": "document_consistency", "field_a": fields[0], "value_a": left,
            "field_b": fields[1], "value_b": right,
        }, 0.95)])
    return DetectorResult()


def _images(req: dict) -> list[dict]:
    images = req.get("images") or []
    return [x for x in images if isinstance(x, dict)]


def detect_image_logo(rule: Rule, req: dict) -> DetectorResult:
    target = str(rule.detect_logic.get("target") or "")
    images = _images(req)
    analyzed = [img for img in images if "detected_symbols" in img or "symbols" in img or "detected" in img]
    if not analyzed:
        return DetectorResult(skipped=[_skipped(rule, "需要图像 Skill（OCR/视觉检测）提供 detected_symbols")])
    found = False
    for img in analyzed:
        symbols = img.get("detected_symbols") or img.get("symbols") or img.get("detected") or []
        if target in symbols:
            found = True
            break
    if not found:
        return DetectorResult(findings=[_new_finding(rule, {
            "type": "image_logo", "target": target, "images_analyzed": len(analyzed),
        }, 0.9)])
    return DetectorResult()


def detect_image_meta(rule: Rule, req: dict) -> DetectorResult:
    """image_logo_size / image_logo_spec / image_quality 的简化实现：
    若图像分析结果提供对应度量则判断，否则 skipped。"""
    target = str(rule.detect_logic.get("target") or "")
    dtype = rule.detector_type
    images = _images(req)
    analyzed = [img for img in images if isinstance(img.get("image_meta"), dict)]
    if not analyzed:
        return DetectorResult(skipped=[_skipped(rule, "需要图像 Skill 提供 image_meta（尺寸/清晰度）")])
    for img in analyzed:
        meta = img.get("image_meta") or {}
        if target in meta:
            m = meta[target]
            if dtype == "image_logo_size":
                h = float(m.get("height_mm") or 0)
                if h < float(rule.detect_logic.get("min_height_mm") or 0):
                    return DetectorResult(findings=[_new_finding(rule, {
                        "type": "image_logo_size", "target": target, "height_mm": h,
                    }, 0.9)])
            elif dtype == "image_logo_spec":
                if not m.get("spec_ok"):
                    return DetectorResult(findings=[_new_finding(rule, {
                        "type": "image_logo_spec", "target": target, "meta": m,
                    }, 0.8)])
            elif dtype == "image_quality":
                checks = rule.detect_logic.get("checks") or []
                failed = [c for c in checks if not m.get(c)]
                if failed:
                    return DetectorResult(findings=[_new_finding(rule, {
                        "type": "image_quality", "target": target, "failed_checks": failed,
                    }, 0.9)])
            return DetectorResult()
    return DetectorResult(skipped=[_skipped(rule, f"image_meta 中未找到 {target}")])


def detect_image_check(rule: Rule, req: dict) -> DetectorResult:
    images = _images(req)
    analyzed = [img for img in images if isinstance(img.get("image_meta"), dict)]
    if not analyzed:
        return DetectorResult(skipped=[_skipped(rule, "需要图像 Skill 提供 image_meta")])
    checks = rule.detect_logic.get("checks") or []
    for img in analyzed:
        meta = img.get("image_meta") or {}
        failed = [c for c in checks if meta.get(c) is False]
        if failed:
            return DetectorResult(findings=[_new_finding(rule, {
                "type": "image_check", "failed_checks": failed,
            }, 0.8)])
    return DetectorResult()


DISPATCH = {
    "field_missing": detect_field_missing,
    "field_check": detect_field_check,
    "keyword_regex": detect_keyword_regex,
    "keyword_missing": detect_keyword_missing,
    "document_language": detect_document_language,
    "text_language": detect_document_language,
    "document_missing": detect_document_missing,
    "document_fields": detect_document_fields,
    "document_consistency": detect_document_consistency,
    "image_logo": detect_image_logo,
    "image_logo_size": detect_image_meta,
    "image_logo_spec": detect_image_meta,
    "image_quality": detect_image_meta,
    "image_check": detect_image_check,
}


def run_detector(rule: Rule, req: dict) -> DetectorResult:
    fn = DISPATCH.get(rule.detector_type)
    if fn is None:
        return DetectorResult(skipped=[_skipped(rule, f"未实现 detector: {rule.detector_type}")])
    try:
        return fn(rule, req)
    except Exception as e:  # 单条规则失败不阻断整次检查
        return DetectorResult(skipped=[_skipped(rule, f"detector 异常: {type(e).__name__}: {e}")])