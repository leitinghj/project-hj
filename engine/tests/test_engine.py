# -*- coding: utf-8 -*-
"""最小回归测试：python -m unittest discover -s engine/tests -v"""
from __future__ import annotations

import json
import os
import unittest

from engine.engine import inspect
from engine.loader import load_ruleset, validate_ruleset
from engine.router import route_rules

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAMPLE = os.path.join(ROOT, "engine", "samples", "wlc_pro_001.json")


class TestEngine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ruleset = load_ruleset()
        with open(SAMPLE, "r", encoding="utf-8") as f:
            cls.payload = json.load(f)

    def test_load_60_rules(self):
        self.assertEqual(len(self.ruleset.rules), 60)
        summary = validate_ruleset(self.ruleset)
        self.assertEqual(summary["status_counts"].get("verified"), 26)

    def test_route_eu_de_amazon(self):
        route = route_rules(self.ruleset, "3C_ACCESSORY", "DE", "amazon",
                            {"battery": True, "wireless": True})
        ids = route.matched_ids
        self.assertIn("EU-GPSR-001", ids)
        self.assertIn("EU-BAT-001", ids)
        self.assertIn("AMZ-EU-001", ids)
        self.assertNotIn("EU-PKG-003", ids)  # 法国规则不应路由到 DE
        self.assertNotIn("EU-PKG-004", ids)  # 意大利规则

    def test_route_without_battery(self):
        route = route_rules(self.ruleset, "3C_ACCESSORY", "DE", "amazon",
                            {"battery": False, "wireless": True})
        self.assertNotIn("EU-BAT-001", route.matched_ids)

    def test_inspect_findings(self):
        report = inspect(self.payload, self.ruleset)
        ids = {f["rule_id"] for f in report["findings"]}
        for rid in ("EU-GPSR-001", "EU-GPSR-004", "EU-WEEE-001", "AMZ-EU-001", "AMZ-EU-007"):
            self.assertIn(rid, ids)
        self.assertGreaterEqual(report["stats"]["findings_total"], 15)
        self.assertGreaterEqual(report["stats"]["blocker"], 5)

    def test_finding_schema(self):
        report = inspect(self.payload, self.ruleset)
        for f in report["findings"]:
            for key in ("rule_id", "level", "evidence", "confidence", "need_human_review"):
                self.assertIn(key, f)
            self.assertIsInstance(f["evidence"], dict)
            self.assertGreaterEqual(f["confidence"], 0)
            self.assertLessEqual(f["confidence"], 1)

    def test_verified_only_filter(self):
        report = inspect(self.payload, self.ruleset, include_statuses={"verified"})
        self.assertFalse(any(f["rule_id"].startswith("AMZ-") for f in report["findings"]))

    def test_output_has_route_and_stats(self):
        report = inspect(self.payload, self.ruleset)
        self.assertIn("route", report)
        self.assertIn("stats", report)
        self.assertIn("check_id", report)
        self.assertTrue(report["check_id"].startswith("CHK-"))


if __name__ == "__main__":
    unittest.main()