# -*- coding: utf-8 -*-
"""轻量标签分流器：Multinomial Naive Bayes + 规则/检索关联"""
from __future__ import annotations

import json
import math
import os
import re
from collections import Counter, defaultdict
from typing import Iterable

from ..loader import RuleSet
from ..retrieval_baseline import retrieve, tokenize
from .labels import get_synthetic_samples, label_for_rule

MODEL_VERSION = "selfcheck-label-router-v0.1"


class LabelRouter:
    def __init__(self):
        self.labels: list[str] = []
        self.log_priors: dict[str, float] = {}
        self.log_likelihood: dict[str, dict[str, float]] = {}
        self.vocab_size = 0
        self.total_docs = 0

    def fit(self, samples: Iterable[tuple[str, str]]) -> "LabelRouter":
        samples = list(samples)
        self.total_docs = len(samples)
        label_counts = Counter(label for _, label in samples)
        self.labels = sorted(label_counts)
        self.log_priors = {
            label: math.log((count + 1) / (self.total_docs + len(self.labels)))
            for label, count in label_counts.items()
        }
        word_counts = defaultdict(Counter)
        totals = Counter()
        vocab = set()
        for text, label in samples:
            tokens = tokenize(text)
            for token in tokens:
                word_counts[label][token] += 1
                totals[label] += 1
                vocab.add(token)
        self.vocab_size = max(1, len(vocab))
        self.log_likelihood = {}
        for label in self.labels:
            denom = totals[label] + self.vocab_size
            self.log_likelihood[label] = defaultdict(
                lambda: math.log(1.0 / denom),
                {token: math.log((word_counts[label][token] + 1) / denom)
                 for token in word_counts[label]},
            )
        return self

    def scores(self, text: str) -> dict[str, float]:
        tokens = tokenize(text)
        if not tokens or not self.labels:
            return {}
        log_scores = {}
        for label in self.labels:
            score = self.log_priors.get(label, -20.0)
            likelihood = self.log_likelihood[label]
            for token in tokens:
                score += likelihood[token]
            log_scores[label] = score
        max_score = max(log_scores.values())
        exp = {k: math.exp(v - max_score) for k, v in log_scores.items()}
        total = sum(exp.values())
        return {k: v / total for k, v in exp.items()}

    def predict(self, text: str, threshold: float = 0.28) -> list[dict]:
        scores = self.scores(text)
        model_items = [
            {"label": label, "confidence": score}
            for label, score in scores.items()
            if score >= threshold
        ]
        # NB 模型 + 关键词规则合并，避免小样本训练漏掉明显风险
        merged = {}
        for item in model_items + keyword_label_hints(text):
            label = item["label"]
            merged[label] = max(merged.get(label, 0), item["confidence"])
        return [
            {"label": label, "confidence": round(confidence, 4)}
            for label, confidence in sorted(merged.items(), key=lambda x: x[1], reverse=True)
        ]

    def to_dict(self) -> dict:
        return {
            "version": MODEL_VERSION,
            "labels": self.labels,
            "log_priors": self.log_priors,
            "log_likelihood": {k: dict(v) for k, v in self.log_likelihood.items()},
            "vocab_size": self.vocab_size,
            "total_docs": self.total_docs,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "LabelRouter":
        model = cls()
        model.labels = data["labels"]
        model.log_priors = data["log_priors"]
        model.log_likelihood = {
            label: defaultdict(lambda: -20.0, values)
            for label, values in data["log_likelihood"].items()
        }
        model.vocab_size = data.get("vocab_size", 0)
        model.total_docs = data.get("total_docs", 0)
        return model

    def save(self, path: str):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, path: str) -> "LabelRouter":
        with open(path, encoding="utf-8") as f:
            return cls.from_dict(json.load(f))


def training_samples(ruleset: RuleSet) -> list[tuple[str, str]]:
    samples = []
    for rule in ruleset.rules:
        label = label_for_rule(rule)
        if label:
            text = " ".join([
                rule.name, rule.clause_text, rule.fix_template,
                json.dumps(rule.detect_logic, ensure_ascii=False),
            ])
            samples.append((text, label))
    samples.extend(get_synthetic_samples())
    return samples


def train_router(ruleset: RuleSet) -> tuple[LabelRouter, dict]:
    samples = training_samples(ruleset)
    model = LabelRouter().fit(samples)
    report = {
        "version": MODEL_VERSION,
        "samples": len(samples),
        "labels": model.labels,
        "label_counts": dict(Counter(label for _, label in samples)),
    }
    return model, report


def default_model_path() -> str:
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models", "label_router.json")


def load_or_train(ruleset: RuleSet, model_path: str | None = None) -> LabelRouter:
    path = model_path or default_model_path()
    if os.path.exists(path):
        return LabelRouter.load(path)
    model, _ = train_router(ruleset)
    model.save(path)
    return model


KEYWORD_HINTS = {
    "absolute_claim": [r"\bbest\b", r"\bsafest\b", r"\b100\s*%", r"\bperfect\b", r"最安全", r"第一", r"最畅销", r"最佳", r"顶级", r"绝对"],
    "medical_claim": [r"\bcure", r"\btreat", r"\bdiagnose", r"\bprevent", r"\bheal", r"\btherapy", r"clinically\s+proven", r"doctor\s+recommended", r"治疗", r"治愈", r"医疗", r"医生推荐", r"抗癌", r"减肥"],
    "guarantee_claim": [r"guarantee", r"money\s+back", r"worry[-\s]?free", r"保证", r"无条件", r"永久", r"终身", r"百分百"],
    "certification_misleading": [r"\bCE\b", r"\bFCC\b", r"\bFDA\b", r"认证", r"伪造"],
    "safety_info_missing": [r"说明书", r"警示", r"警告", r"注意事项"],
    "language_mismatch": [r"语言", r"本地化", r"说明书语言"],
    "certificate_inconsistency": [r"型号", r"证书", r"检测报告"],
    "symbol_missing": [r"标志", r"标签", r"回收"],
}


def keyword_label_hints(text: str) -> list[dict]:
    """规则关键词兜底：避免小样本 NB 模型漏掉明显风险"""
    hints = []
    for label, patterns in KEYWORD_HINTS.items():
        for pattern in patterns:
            if re.search(pattern, text or "", re.IGNORECASE):
                hints.append({"label": label, "confidence": 0.82})
                break
    return hints


def build_context(payload: dict, ruleset: RuleSet, model: LabelRouter) -> dict:
    listing = payload.get("listing") or {}
    text = "\n".join([
        str(listing.get("title") or ""),
        "\n".join(listing.get("bullet_points") or []),
        str(listing.get("description") or ""),
    ])
    labels = model.predict(text)
    retrieval = retrieve(ruleset, text, top_k=3)
    related = [r["rule_id"] for r in retrieval["results"]]
    return {
        "category": payload.get("category"),
        "market": payload.get("market"),
        "platform": payload.get("platform"),
        "text_length": len(text),
        "labels": labels,
        "related_rules": related,
        "retrieval_top_score": retrieval["stats"]["top_score"],
        "matched_terms": sorted(set(
            term for r in retrieval["results"] for term in r.get("matched_terms", [])
        ))[:16],
    }