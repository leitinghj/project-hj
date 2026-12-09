# -*- coding: utf-8 -*-
"""最小 HTTP 服务示例：给 NestJS 后端调用
启动：python -m engine.api_server --port 8090
接口：
  GET  /health
  POST /inspect   body = 检查输入 JSON
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from .engine import inspect
from .loader import default_rules_path, load_ruleset

RULESET = None


class Handler(BaseHTTPRequestHandler):
    server_version = "CrossCheckEngine/0.1"

    def _send(self, code: int, body: dict):
        raw = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {
                "status": "ok",
                "ruleset": RULESET.ruleset_version,
                "rules": len(RULESET.rules),
            })
            return

        parsed = urlparse(self.path)
        if parsed.path == "/rules":
            qs = parse_qs(parsed.query)
            items = []
            for r in RULESET.rules:
                if qs.get("group") and r.group != qs["group"][0]:
                    continue
                if qs.get("priority") and r.priority != qs["priority"][0]:
                    continue
                if qs.get("status") and r.status != qs["status"][0]:
                    continue
                items.append({
                    "rule_id": r.rule_id, "name": r.name, "group": r.group,
                    "regulation": r.regulation, "clause": r.clause,
                    "clause_text": r.clause_text, "source_url": r.source_url,
                    "version": r.version, "effective_from": r.effective_from,
                    "market": r.market, "platform": r.platform, "category": r.category,
                    "priority": r.priority, "status": r.status,
                    "detect_logic": r.detect_logic, "fix_template": r.fix_template,
                    "case_refs": r.case_refs, "verification": r.verification,
                })
            self._send(200, {"ruleset": RULESET.ruleset_version, "total": len(items), "rules": items})
            return

        if parsed.path.startswith("/rules/"):
            rule_id = parsed.path.rsplit("/", 1)[-1]
            r = RULESET.by_id.get(rule_id)
            if not r:
                self._send(404, {"error": "rule_not_found", "rule_id": rule_id})
            else:
                self._send(200, asdict(r))
            return

        self._send(404, {"error": "not_found"})

    def do_POST(self):
        if self.path != "/inspect":
            self._send(404, {"error": "not_found"})
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            report = inspect(payload, RULESET)
            self._send(200, report)
        except ValueError as e:
            self._send(400, {"error": "invalid_input", "message": str(e)})
        except Exception as e:
            self._send(500, {"error": "engine_error", "message": f"{type(e).__name__}: {e}"})

    def log_message(self, fmt, *args):
        print("[engine]", self.address_string(), fmt % args)


def main():
    global RULESET
    parser = argparse.ArgumentParser()
    parser.add_argument("--rules", default=default_rules_path())
    parser.add_argument("--port", type=int, default=8090)
    args = parser.parse_args()
    RULESET = load_ruleset(args.rules)
    print("ruleset:", RULESET.ruleset_version, "rules:", len(RULESET.rules))
    print("listening: http://127.0.0.1:%d" % args.port)
    ThreadingHTTPServer(("0.0.0.0", args.port), Handler).serve_forever()


if __name__ == "__main__":
    main()