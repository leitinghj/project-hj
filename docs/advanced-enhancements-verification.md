# CrossCheck 三项技术增强验证记录

日期：2026-12-09　|　状态：本地部分通过，云上/真实模型待外部资源

## 1. 案例 RAG

- `engine/case_rag.py` + `data/cases.json`（10 条公开来源登记案例）。
- 示例检索：
  - `CASE-EU-GPSR-001`（欧盟负责人）
  - `CASE-EU-CE-001`（CE/DoC）
  - `CASE-EU-BAT-001`（电池标签）
- SelfCheck 输出已带 `case_refs` 与案例摘要；`python -m engine.selfcheck.cli` 可见「参考案例」。

## 2. OCR 多模态

- `engine/ocr_adapter.py`：`mock` 模式读取旁路 JSON；`huawei` 模式预留 `HUAWEI_OCR_URL` / `HUAWEI_OCR_TOKEN`。
- 示例：`python -m engine.ocr_cli --image engine/samples/wlc_main.jpg` 输出 `ce_mark`、`image_meta`。
- 引擎 `enable_ocr=true` 时可自动补充 `images[].detected_symbols` / `image_meta`。
- 真实华为云 OCR 未配置，不声称已调用云端。

## 3. 20 SKU 评测

- `data/eval_set.json`：20 条**合成演示** SKU（非真实卖家样本）。
- 命令：`python -m engine.evaluate`
- 最新结果：
  - 标签覆盖率：100%
  - 误报率：0%
  - 平均时延：约 25 ms
- 说明：这是在小规模合成集上的回归基线，不代表生产准确率；需要真实 SKU 复核。

## 4. 测试

- `python -m unittest discover -s engine/tests`：31 个测试通过。
- 规则库 YAML 未修改。

## 5. 外部阻塞

- MaaS 真实调用：缺 `MAAS_API_URL` 与轮换后的 Key；本地 mock 在线测试已通过。
- 华为云 OCR：缺 OCR 服务地址/Token。
- 公网 Demo：缺 ECS/RDS/Redis/OBS/SWR 与公网 IP；部署文档与 Docker 配置已准备。