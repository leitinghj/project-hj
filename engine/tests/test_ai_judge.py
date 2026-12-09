# -*- coding: utf-8 -*-
"""AI 判断层测试：python -m unittest discover -s engine/tests -v"""
import json
import os
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import patch

from engine.ai_judge import judge_listing
from engine.engine import inspect
from engine.loader import load_ruleset

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAMPLE = os.path.join(ROOT, "engine", "samples", "wlc_pro_001.json")


class TestAIJudge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ruleset = load_ruleset()
        with open(SAMPLE, "r", encoding="utf-8") as f:
            cls.payload = json.load(f)

    def test_offline_semantic_judge(self):
        payload = {
            "listing": {
                "title": "Best 100% 无线充电器，治疗颈椎疼痛",
                "description": "Clinically proven and doctor recommended. 30-day money back guarantee.",
                "bullet_points": ["最安全 第一"],
            }
        }
        findings, meta = judge_listing(payload)
        self.assertTrue(meta["enabled"])
        self.assertGreaterEqual(len(findings), 3)
        self.assertTrue(any(f["rule_id"] == "AI-CLAIM-001" for f in findings))
        self.assertTrue(any(f["rule_id"] == "AI-CLAIM-002" for f in findings))
        self.assertTrue(all(f["source"] == "ai" and f["need_human_review"] for f in findings))

    def test_engine_includes_ai_layer(self):
        report = inspect(self.payload, self.ruleset)
        self.assertTrue(report["ai"]["enabled"])
        self.assertTrue(any(f.get("source") == "ai" for f in report["findings"]))
        self.assertEqual(report["stats"]["ai_findings"],
                         sum(1 for f in report["findings"] if f.get("source") == "ai"))

    def test_disable_ai(self):
        payload = dict(self.payload)
        payload["enable_ai"] = False
        report = inspect(payload, self.ruleset)
        self.assertFalse(any(f.get("source") == "ai" for f in report["findings"]))
        self.assertFalse(report["ai"]["enabled"])

    def test_new_category_and_market(self):
        payload = dict(self.payload)
        payload["category"] = "HOME"
        payload["market"] = "US"
        payload["platform"] = "temu"
        report = inspect(payload, self.ruleset)
        self.assertIn("check_id", report)
        self.assertTrue(report["ai"]["enabled"])
    def test_maas_online_with_mock(self):
        class Handler(BaseHTTPRequestHandler):
            received = {}

            def do_POST(self):
                length = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(length).decode("utf-8"))
                Handler.received = {
                    "path": self.path,
                    "body": body,
                    "auth": self.headers.get("Authorization"),
                }
                content = json.dumps({
                    "choices": [{"message": {"content": json.dumps([{
                        "category": "absolute_claim", "severity": "high",
                        "evidence": "最安全 100%", "fix": "改为可验证描述", "confidence": 0.8,
                    }], ensure_ascii=False)}}]
                }, ensure_ascii=False).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)

            def log_message(self, *args):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        env = {
            "AI_JUDGE_MODE": "maas",
            "MAAS_API_URL": f"http://127.0.0.1:{server.server_port}/v1",
            "MAAS_API_KEY": "dummy-key",
            "MAAS_MODEL": "DeepSeek-V4.1-Flash-1017",
        }
        try:
            with patch.dict(os.environ, env, clear=False):
                findings, meta = judge_listing(self.payload)
            self.assertTrue(meta.get("online"))
            self.assertEqual(meta.get("provider"), "maas")
            self.assertEqual(meta.get("model"), "DeepSeek-V4.1-Flash-1017")
            self.assertEqual(len(findings), 1)
            self.assertEqual(Handler.received["path"], "/v1/chat/completions")
            self.assertEqual(Handler.received["body"]["model"], "DeepSeek-V4.1-Flash-1017")
            self.assertEqual(Handler.received["auth"], "Bearer dummy-key")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main()