# CrossCheck 三项技术增强任务清单（V1.0）

| 编号 | 任务 | 产出 | 验收 | 状态 |
|---|---|---|---|---|
| AE-01 | 需求规格 | advanced-enhancements-spec.md | 范围明确 | 已完成 |
| AE-02 | 技术设计 | advanced-enhancements-design.md | 方案明确 | 已完成 |
| AE-03 | 案例库与 RAG | case_rag.py / data/cases.json | Top-K 可检索 | 已完成 |
| AE-04 | SelfCheck 接入案例 RAG | analyzer.py | findings 带案例 | 已完成 |
| AE-05 | OCR 适配器 | ocr_adapter.py / ocr_cli.py | mock/huawei 可切换 | 已完成 |
| AE-06 | 引擎 OCR 可选接入 | engine.py | enable_ocr 生效 | 已完成 |
| AE-07 | 20 SKU 评测集 | data/eval_set.json | 20 条 | 已完成 |
| AE-08 | 评测脚本与报告 | evaluate.py | 覆盖率/误报率/时延 | 已完成 |
| AE-09 | 公网部署文档 | cloud-deploy.md | 步骤完整，实际部署待云资源 | 文档完成 |
| AE-10 | 全量测试与验证 | 测试/报告 | 通过 | 已完成 |

## 外部依赖

- MaaS API URL + 轮换后的 Key（用户提供，不写入代码/日志）。
- 华为云 OCR URL/Token（用户开通）。
- ECS/RDS/Redis/OBS/SWR（用户开通，公网 Demo）。