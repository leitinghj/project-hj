# -*- coding: utf-8 -*-
"""SelfCheck 分流器与分析器测试"""
import json
import os
import unittest

from engine.engine import inspect
from engine.loader import load_ruleset
from engine.selfcheck.analyzer import analyze
from engine.selfcheck.label_router import load_or_train, train_router

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAMPLE = os.path.join(ROOT, "engine", "samples", "wlc_pro_001.json")


class TestSelfCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ruleset = load_ruleset()
        with open(SAMPLE, encoding="utf-8") as f:
            cls.payload = json.load(f)

    def test_train_and_predict(self):
        model, report = train_router(self.ruleset)
        self.assertEqual(report["samples"] > 40, True)
        self.assertEqual(len(report["labels"]), 8)
        labels = model.predict("Best 100% 最安全 无线充电器")
        self.assertTrue(any(x["label"] == "absolute_claim" for x in labels))

    def test_load_saved_model(self):
        model = load_or_train(self.ruleset)
        self.assertEqual(len(model.labels), 8)
        self.assertTrue(model.scores("best 100%"))

    def test_selfcheck_analysis(self):
        report = analyze(self.payload, self.ruleset)
        self.assertEqual(report["engine"], "SelfCheck")
        self.assertIn("summary", report)
        for f in report["findings"]:
            self.assertEqual(f["source"], "selfcheck")
            self.assertTrue(f["need_human_review"])
            self.assertIn("evidence", f)

    def test_engine_default_disabled(self):
        report = inspect(self.payload, self.ruleset)
        self.assertFalse(report["selfcheck"]["enabled"])

    def test_engine_enable_selfcheck(self):
        payload = dict(self.payload)
        payload["enable_selfcheck"] = True
        report = inspect(payload, self.ruleset)
        self.assertTrue(report["selfcheck"]["enabled"])
        self.assertTrue(any(f.get("source") == "selfcheck" for f in report["findings"]))

    def test_custom_category_market_platform(self):
        payload = dict(self.payload)
        payload["category"] = "智能水杯"
        payload["market"] = "荷兰"
        payload["platform"] = "自建站"
        payload["enable_selfcheck"] = True
        report = inspect(payload, self.ruleset)
        context = report["selfcheck"]
        self.assertTrue(context["enabled"])
        self.assertIn("summary", context)


if __name__ == "__main__":
    unittest.main()