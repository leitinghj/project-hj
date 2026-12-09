# -*- coding: utf-8 -*-
"""检索基线接入引擎的集成测试"""
import json
import os
import unittest

from engine.engine import inspect
from engine.loader import load_ruleset

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAMPLE = os.path.join(ROOT, "engine", "samples", "wlc_pro_001.json")


class TestRetrievalIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ruleset = load_ruleset()
        with open(SAMPLE, encoding="utf-8") as f:
            cls.payload = json.load(f)

    def test_default_disabled(self):
        report = inspect(self.payload, self.ruleset)
        self.assertFalse(report["retrieval"]["enabled"])
        self.assertFalse(any(f.get("source") == "retrieval" for f in report["findings"]))

    def test_enable_retrieval(self):
        payload = dict(self.payload)
        payload["enable_retrieval"] = True
        report = inspect(payload, self.ruleset)
        self.assertTrue(report["retrieval"]["enabled"])
        self.assertGreater(report["retrieval"]["hits"], 0)
        self.assertTrue(any(f.get("source") == "retrieval" for f in report["findings"]))
        self.assertEqual(report["stats"]["retrieval_findings"],
                         sum(1 for f in report["findings"] if f.get("source") == "retrieval"))

    def test_ai_and_retrieval_coexist(self):
        payload = dict(self.payload)
        payload["enable_retrieval"] = True
        payload["enable_ai"] = True
        report = inspect(payload, self.ruleset)
        self.assertTrue(any(f.get("source") == "ai" for f in report["findings"]))
        self.assertTrue(any(f.get("source") == "retrieval" for f in report["findings"]))


if __name__ == "__main__":
    unittest.main()