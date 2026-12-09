# -*- coding: utf-8 -*-
"""检索基线测试：python -m unittest discover -s engine/tests -v"""
import json
import os
import unittest

from engine.loader import default_rules_path, load_ruleset
from engine.retrieval_baseline import TfidfIndex, build_documents, retrieve, tokenize

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAMPLE = os.path.join(ROOT, "engine", "samples", "wlc_pro_001.json")


class TestRetrievalBaseline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ruleset = load_ruleset()
        cls.payload = json.load(open(SAMPLE, encoding="utf-8"))

    def test_index_builds_60_documents(self):
        docs = build_documents(self.ruleset)
        self.assertEqual(len(docs), 60)
        index = TfidfIndex(docs)
        self.assertGreater(len(index.idf), 50)

    def test_tokenize_mixed_chinese_english(self):
        tokens = tokenize("最安全 100% 15W wireless charger")
        self.assertIn("100%", tokens)
        self.assertIn("wireless", tokens)
        self.assertTrue(any(len(t) == 2 for t in tokens))

    def test_retrieve_sample_listing(self):
        listing = self.payload["listing"]
        text = "\n".join([
            listing["title"], "\n".join(listing["bullet_points"]), listing["description"]
        ])
        report = retrieve(self.ruleset, text, top_k=5)
        self.assertGreaterEqual(report["stats"]["hits"], 3)
        self.assertGreater(report["stats"]["top_score"], 0)
        ids = [r["rule_id"] for r in report["results"]]
        self.assertTrue(any(x in ids for x in ["AMZ-EU-001", "EU-GPSR-001", "EU-GPSR-003"]))
        for f in report["findings"]:
            self.assertEqual(f["source"], "retrieval")
            self.assertTrue(f["need_human_review"])
            self.assertIn("evidence", f)

    def test_empty_text_returns_no_results(self):
        report = retrieve(self.ruleset, "", top_k=5)
        self.assertEqual(report["results"], [])
        self.assertEqual(report["findings"], [])

    def test_ruleset_file_not_modified(self):
        path = default_rules_path()
        before = os.path.getsize(path)
        retrieve(self.ruleset, "最安全 100% 充电器")
        after = os.path.getsize(path)
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()