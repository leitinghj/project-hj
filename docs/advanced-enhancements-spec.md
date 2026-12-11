# CrossCheck 三项技术增强需求规格（V1.0）

日期：2026-12-09　|　范围：真实 MaaS + 案例 RAG / 华为云 OCR 多模态 / 20 SKU 评测 + 公网 Demo

## 1. 目标

在不改动规则库、既有规则引擎与 SelfCheck 链路的前提下，补齐三项可验证的 AI 技术能力：

1. **真实 MaaS + 案例 RAG**：调用华为云 MaaS（DeepSeek-V4.1-Flash-1017），并把判罚案例检索结果注入 SelfCheck/分析提示，形成可解释的 AI 判断。
2. **华为云 OCR 多模态**：从商品图/证书提取文字与标志证据，接入现有 `image_meta` / `detected_symbols`。
3. **20 SKU 评测 + 公网 Demo**：建立 20 条评测集，输出覆盖率、误报率、时延；准备 Docker/ECS 公网部署。

## 2. 约束

- 规则库 YAML 只读；不修改 60 条规则。
- MaaS/OCR 通过适配器接入，无配置时回退离线/mock，不阻断 Demo。
- 不编造真实案例；案例库为公开来源登记，标注来源 URL 与状态。
- 公网 Demo 依赖用户开通华为云 ECS/RDS/Redis/OBS/SWR；未开通前不声称已上线。

## 3. 功能需求

### FR-1 案例 RAG
- 输入 listing 文本，检索 Top-K 判罚案例（案例 ID、来源、摘要、相似度）。
- SelfCheck 分析结果附案例引用；证据卡片可展示。
- 支持无案例时返回空，不伪造。

### FR-2 OCR 多模态
- 支持 `mock` 模式：读取图片旁路 `.ocr.json`，用于本地 Demo。
- 支持 `huawei` 模式：配置 OCR URL/Token 后调用，解析文字与标志。
- 输出统一为 `{text, detected_symbols, image_meta, provider}`。
- OCR 失败回退 mock/空证据并标记需人工复核。

### FR-3 评测
- 生成/加载 20 条 SKU 评测集（标注风险标签）。
- 运行规则 + AI + 检索 + SelfCheck，计算标签覆盖率、误报率、平均时延。
- 输出 JSON + Markdown 报告。

### FR-4 公网 Demo
- 提供 Docker Compose 部署配置与华为云 ECS 部署步骤。
- 健康检查、端口、HTTPS/安全组说明。
- 待云资源开通后执行。

## 4. 验收标准

- 案例 RAG 可检索并出现在 SelfCheck 上下文/证据中。
- OCR mock 模式可读取样例并输出标志；huawei 模式有配置文档。
- 20 条评测报告生成，指标可复现。
- Docker/ECS 部署文档与配置完整。
- 测试通过，不修改规则库。