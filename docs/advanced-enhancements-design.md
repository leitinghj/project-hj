# CrossCheck 三项技术增强技术设计（V1.0）

## 1. 案例 RAG

```
listing text → tokenize/TF-IDF → 案例索引 → Top-K 案例
                                ↓
                       SelfCheck context
                                ↓
                    findings.evidence.case_refs
```

- `engine/case_rag.py`：复用 `retrieval_baseline.tokenize`，构建案例 TF-IDF 索引。
- `data/cases.json`：案例登记（ID/标题/类别/摘要/来源 URL/状态）。
- `engine/selfcheck/analyzer.py`：调用 `retrieve_cases`，写入 context 与 findings。
- 不修改规则库；案例只作为解释证据，不作为规则裁定。

## 2. OCR 多模态

- `engine/ocr_adapter.py`：
  - `mock`：读取 `<image>.ocr.json`（示例/人工标注）。
  - `huawei`：POST `HUAWEI_OCR_URL`，Bearer `HUAWEI_OCR_TOKEN`，解析 `text`、`detected_symbols`、`image_meta`。
  - 失败返回 `provider=fallback`、空证据、`need_human_review=true`。
- `engine/ocr_cli.py`：本地验证入口。
- 引擎可选：`payload.enable_ocr=true` 时从 `images[].path` 调 OCR，补全 `detected_symbols`。

## 3. 评测

- `engine/evaluate.py`：读取 `data/eval_set.json`（20 条合成演示 SKU，明确标注合成）。
- 每条运行 `inspect(payload, ruleset)`（enable_ai/retrieval/selfcheck）。
- 指标：
  - 标签覆盖率 = 命中的期望标签数 / 期望标签总数
  - 误报率 = 未在期望中的预测标签数 / 全部预测标签数
  - 平均时延
- 输出 `output/evaluation_report.json` 与 `.md`。

## 4. 公网 Demo

- `deploy/docker-compose.yml`：engine/api/web 三服务。
- `deploy/Dockerfile.*`：构建镜像。
- `deploy/nginx.conf`：反向代理。
- `docs/cloud-deploy.md`：ECS + RDS/Redis/OBS/SWR 步骤与端口/安全组说明。
- 未开通云资源前只做本地验证。

## 5. 与现有代码关系

- 不修改规则库与既有检测器。
- 新增模块均为可选 provider；默认关闭，失败回退。
- SelfCheck/AI/检索输出统一 finding 结构，前端知识点卡片复用。