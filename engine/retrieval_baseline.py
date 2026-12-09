# -*- coding: utf-8 -*-
"""不训练的检索基线：TF-IDF（字符 n-gram + 英文词）→ 规则/风险 Top-K

目标：在不训练模型、不依赖外部 API 的情况下，验证 listing 文案能否检索到相关合规规则。
后续可将 TfidfIndex 替换为预训练 embedding，接口保持不变。
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from dataclasses import dataclass
from typing import Any

from .loader import Rule, RuleSet

TOKEN_RE = re.compile(r"[a-z0-9]+(?:[._\-][a-z0-9]+)*%?")
CJK_RE = re.compile(r"[一-鿿]+")


def tokenize(text: str) -> list[str]:
    """英文/数字按词，中文连续段按 2-gram，避免依赖分词模型"""
    text = (text or "").lower()
    tokens = TOKEN_RE.findall(text)
    for seg in CJK_RE.findall(text):
        if len(seg) == 1:
            tokens.append(seg)
        else:
            tokens.extend(seg[i:i + 2] for i in range(len(seg) - 1))
    return tokens


@dataclass
class RuleDocument:
    rule: Rule
    text: str
    tokens: list[str]
    vector: dict[str, float]


def _rule_text(rule: Rule) -> str:
    logic = json.dumps(rule.detect_logic or {}, ensure_ascii=False)
    return " ".join([
        rule.name, rule.group, rule.regulation, rule.clause, rule.clause_text,
        rule.fix_template, rule.market, rule.platform, rule.category, logic,
    ])


def build_documents(ruleset: RuleSet) -> list[RuleDocument]:
    docs = []
    for rule in ruleset.rules:
        text = _rule_text(rule)
        docs.append(RuleDocument(rule=rule, text=text, tokens=tokenize(text), vector={}))
    return docs


class TfidfIndex:
    def __init__(self, documents: list[RuleDocument]):
        self.documents = documents
        self.n_docs = len(documents)
        self.df: dict[str, int] = {}
        for doc in documents:
            for token in set(doc.tokens):
                self.df[token] = self.df.get(token, 0) + 1
        self.idf = {
            token: math.log((self.n_docs + 1) / (df + 1)) + 1.0
            for token, df in self.df.items()
        }
        for doc in self.documents:
            doc.vector = self._vectorize(doc.tokens)

    def _vectorize(self, tokens: list[str]) -> dict[str, float]:
        if not tokens:
            return {}
        counts: dict[str, int] = {}
        for token in tokens:
            counts[token] = counts.get(token, 0) + 1
        total = float(len(tokens))
        raw = {
            token: (count / total) * self.idf.get(token, 0.0)
            for token, count in counts.items()
        }
        norm = math.sqrt(sum(v * v for v in raw.values()))
        if norm == 0:
            return {}
        return {token: value / norm for token, value in raw.items() if value > 0}

    def search(self, text: str, top_k: int = 5, min_score: float = 0.02) -> list[dict]:
        query = self._vectorize(tokenize(text))
        if not query:
            return []
        results = []
        for doc in self.documents:
            score = sum(value * doc.vector.get(token, 0.0) for token, value in query.items())
            if score >= min_score:
                results.append((doc, score))
        results.sort(key=lambda x: x[1], reverse=True)
        return [
            {
                "rule": doc.rule,
                "score": round(score, 4),
                "document": doc,
            }
            for doc, score in results[:top_k]
        ]


def to_finding(rule: Rule, score: float, query_text: str, matched_terms: list[str]) -> dict:
    return {
        "rule_id": rule.rule_id,
        "rule_name": rule.name,
        "rule_group": rule.group,
        "level": rule.priority,
        "rule_status": rule.status,
        "source": "retrieval",
        "clause": rule.clause,
        "source_url": rule.source_url,
        "fix_hint": rule.fix_template,
        "case_refs": rule.case_refs,
        "evidence": {
            "type": "retrieval",
            "score": score,
            "matched_text": query_text[:240],
            "matched_terms": matched_terms[:12],
        },
        "confidence": round(score, 3),
        "need_human_review": True,
    }


def retrieve(ruleset: RuleSet, text: str, top_k: int = 5,
             min_score: float = 0.02) -> dict:
    """检索入口：返回 Top-K 结果与 finding 结构"""
    documents = build_documents(ruleset)
    index = TfidfIndex(documents)
    hits = index.search(text, top_k=top_k, min_score=min_score)
    query_tokens = set(tokenize(text))
    findings = []
    results = []
    for hit in hits:
        rule: Rule = hit["rule"]
        doc: RuleDocument = hit["document"]
        matched_terms = sorted(query_tokens.intersection(doc.tokens))[:12]
        finding = to_finding(rule, hit["score"], text, matched_terms)
        findings.append(finding)
        results.append({
            "rule_id": rule.rule_id,
            "name": rule.name,
            "group": rule.group,
            "priority": rule.priority,
            "status": rule.status,
            "score": hit["score"],
            "matched_terms": matched_terms,
            "source_url": rule.source_url,
        })
    return {
        "mode": "tfidf-baseline",
        "ruleset": ruleset.ruleset_version,
        "query": text,
        "results": results,
        "findings": findings,
        "stats": {
            "documents": len(documents),
            "hits": len(results),
            "top_score": results[0]["score"] if results else 0,
        },
    }


def file_sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()