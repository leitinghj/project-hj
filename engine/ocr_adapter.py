# -*- coding: utf-8 -*-
"""OCR 多模态适配器：mock（旁路 JSON）或华为云 OCR 接口
输出统一结构：{text, detected_symbols, image_meta, provider, need_human_review}
"""
from __future__ import annotations

import base64
import json
import os
import urllib.error
import urllib.request
from pathlib import Path


def _normalize(data: dict, provider: str) -> dict:
    text = str(data.get("text") or "")
    symbols = data.get("detected_symbols") or data.get("symbols") or []
    image_meta = data.get("image_meta") or {}
    if not isinstance(symbols, list):
        symbols = []
    return {
        "text": text,
        "detected_symbols": symbols,
        "image_meta": image_meta if isinstance(image_meta, dict) else {},
        "provider": provider,
        "need_human_review": bool(data.get("need_human_review", False)),
    }


def _mock(path: str) -> dict:
    candidates = [Path(path + ".ocr.json"), Path(path).with_suffix(".ocr.json")]
    for c in candidates:
        if c.exists():
            with open(c, encoding="utf-8") as f:
                return _normalize(json.load(f), "mock")
    return {"text": "", "detected_symbols": [], "image_meta": {}, "provider": "mock", "need_human_review": True}


def _huawei(path: str) -> dict:
    url = os.getenv("HUAWEI_OCR_URL")
    token = os.getenv("HUAWEI_OCR_TOKEN")
    if not url or not token:
        data = _mock(path)
        data["provider"] = "fallback-no-config"
        data["need_human_review"] = True
        return data
    raw = Path(path).read_bytes()
    body = json.dumps({"image": base64.b64encode(raw).decode("ascii")}).encode("utf-8")
    req = urllib.request.Request(
        url, data=body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {token}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        result = _normalize(data, "huawei")
        return result
    except Exception as e:
        data = _mock(path)
        data["provider"] = f"fallback-error:{type(e).__name__}"
        data["need_human_review"] = True
        return data


def extract_image(path: str, mode: str | None = None) -> dict:
    mode = (mode or os.getenv("OCR_MODE", "mock")).lower()
    if mode == "huawei":
        if not os.path.exists(path):
            return {"text": "", "detected_symbols": [], "image_meta": {},
                    "provider": "missing-image", "need_human_review": True}
        return _huawei(path)
    # mock 模式允许只有旁路 JSON、没有原始图片（用于本地演示）
    return _mock(path)


def enrich_payload_images(payload: dict, mode: str | None = None) -> list[dict]:
    """把 OCR 结果合并进 images，供规则引擎的 image_logo/image_meta 检测使用"""
    results = []
    for image in payload.get("images") or []:
        if not isinstance(image, dict) or not image.get("path"):
            continue
        result = extract_image(str(image["path"]), mode)
        results.append({"image": image.get("id"), **result})
        symbols = set(image.get("detected_symbols") or [])
        symbols.update(result.get("detected_symbols") or [])
        image["detected_symbols"] = sorted(symbols)
        current_meta = image.get("image_meta") or {}
        current_meta.update(result.get("image_meta") or {})
        image["image_meta"] = current_meta
    return results