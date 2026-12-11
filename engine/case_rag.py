# -*- coding: utf-8 -*-
"""判罚案例 RAG：TF-IDF 检索公开来源登记的案例，不编造具体处罚案例。"""
from __future__ import annotations

import json
import math
import os
from dataclasses import dataclass, field

from .retrieval_baseline import tokenize


@dataclass
class CaseDocument:
    case_id: str
    title: str
    category: str
    summary: str
    source: str
    source_url: str
    status: str
    text: str = ""
    tokens: list[str] = field(default_factory=list)
    vector: dict[str, float] = field(default_factory=dict)


def default_cases_path() -> str:
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "cases.json")


def load_cases(path: str | None = None) -> list[CaseDocument]:
    path = path or default_cases_path()
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    cases = []
    for item in data:
        text = " ".join([
            str(item.get("title", "")), str(item.get("category", "")),
            str(item.get("summary", "")), str(item.get("source", "")),
        ])
        cases.append(CaseDocument(
            case_id=str(item.get("case_id", "")),
            title=str(item.get("title", "")),
            category=str(item.get("category", "")),
            summary=str(item.get("summary", "")),
            source=str(item.get("source", "")),
            source_url=str(item.get("source_url", "")),
            status=str(item.get("status", "")),
            text=text,
            tokens=tokenize(text),
        ))
    return cases


class CaseIndex:
    def __init__(self, cases: list[CaseDocument]):
        self.cases = cases
        self.df: dict[str, int] = {}
        for case in cases:
            for token in set(case.tokens):
                self.df[token] = self.df.get(token, 0) + 1
        self.idf = {
            t: math.log((len(cases) + 1) / (df + 1)) + 1.0
            for t, df in self.df.items()
        }
        for case in cases:
            case.vector = self._vector(case.tokens)

    def _vector(self, tokens: list[str]) -> dict[str, float]:
        if not tokens:
            return {}
        counts: dict[str, int] = {}
        for t in tokens:
            counts[t] = counts.get(t, 0) + 1
        raw = {t: (c / len(tokens)) * self.idf.get(t, 0.0) for t, c in counts.items()}
        norm = math.sqrt(sum(v * v for v in raw.values()))
        return {t: v / norm for t, v in raw.items()} if norm else {}

    def search(self, text: str, top_k: int = 3, min_score: float = 0.02) -> list[dict]:
        q = self._vector(tokenize(text))
        if not q:
            return []
        scored = []
        for case in self.cases:
            score = sum(v * case.vector.get(t, 0.0) for t, v in q.items())
            if score >= min_score:
                scored.append((case, score))
        scored.sort(key=lambda x: x[1], reverse=True)
        return [
            {
                "case_id": c.case_id,
                "title": c.title,
                "summary": c.summary,
                "source": c.source,
                "source_url": c.source_url,
                "status": c.status,
                "score": round(s, 4),
            }
            for c, s in scored[:top_k]
        ]


def retrieve_cases(text: str, top_k: int = 3, path: str | None = None) -> list[dict]:
    cases = load_cases(path)
    if not cases:
        return []
    return CaseIndex(cases).search(text, top_k=top_k)