# -*- coding: utf-8 -*-
"""OCR 与 20 SKU 评测测试"""
import os
import unittest

from engine.engine import inspect
from engine.evaluate import build_eval_set, evaluate
from engine.loader import load_ruleset
from engine.ocr_adapter import enrich_payload_images, extract_image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAMPLE_OCR = os.path.join(ROOT, "engine", "samples", "wlc_main.jpg")


class TestOCRAndEval(unittest.TestCase):
    def test_ocr_mock_sidecar(self):
        result = extract_image(SAMPLE_OCR)
        self.assertEqual(result["provider"], "mock")
        self.assertIn("ce_mark", result["detected_symbols"])
        self.assertIn("CE", result["text"])

    def test_enrich_payload_images(self):
        payload = {"images": [{"id": "main", "path": SAMPLE_OCR}]}
        results = enrich_payload_images(payload)
        self.assertEqual(len(results), 1)
        self.assertIn("ce_mark", payload["images"][0]["detected_symbols"])

    def test_engine_enable_ocr(self):
        payload = {
            "sku": "OCR-1", "category": "3C_ACCESSORY", "market": "DE",
            "platform": "amazon", "attrs": {"battery": True, "wireless": True},
            "listing": {"title": "测试充电器", "bullet_points": [], "description": ""},
            "product": {"model_no": "OCR-1"},
            "images": [{"id": "main", "path": SAMPLE_OCR}],
            "enable_ocr": True,
        }
        report = inspect(payload, load_ruleset())
        self.assertTrue(report["ocr"]["enabled"])
        self.assertGreaterEqual(len(report["ocr"]["images"]), 1)

    def test_eval_set_has_20_cases(self):
        self.assertEqual(len(build_eval_set()), 20)

    def test_evaluate_metrics(self):
        report = evaluate()
        self.assertEqual(report["total_cases"], 20)
        self.assertGreaterEqual(report["label_coverage"], 0)
        self.assertLessEqual(report["label_coverage"], 1)
        self.assertGreater(report["avg_latency_ms"], 0)


if __name__ == "__main__":
    unittest.main()