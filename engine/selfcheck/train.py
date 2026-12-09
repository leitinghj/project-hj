# -*- coding: utf-8 -*-
"""SelfCheck 标签分流器训练入口：python -m engine.selfcheck.train"""
from __future__ import annotations

import json
import os

from ..loader import default_rules_path, load_ruleset
from .label_router import default_model_path, train_router


def main():
    ruleset = load_ruleset(default_rules_path())
    model, report = train_router(ruleset)
    path = default_model_path()
    model.save(path)
    out = os.path.join(os.path.dirname(path), "label_router_report.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("model:", path)
    print("report:", out)
    print("samples:", report["samples"], "labels:", len(report["labels"]))
    print("label counts:", report["label_counts"])


if __name__ == "__main__":
    main()