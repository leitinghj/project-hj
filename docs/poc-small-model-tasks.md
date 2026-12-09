# CrossCheck 专用小模型 PoC 任务清单（V1.0）

| 编号 | 任务 | 产出 | 验收 | 状态 |
|---|---|---|---|---|
| T01 | 需求规格基线 | poc-small-model-spec.md | 范围、标签、指标明确 | 已完成 |
| T02 | 技术设计基线 | poc-small-model-design.md | 架构、模块、接口明确 | 已完成 |
| T03 | 规则检索文档抽取 | retrieval_baseline.py | 60 条规则可转文档 | 已完成 |
| T04 | TF-IDF 向量器与索引 | retrieval_baseline.py | 可构建、可归一化 | 已完成 |
| T05 | Top-K 检索接口 | retrieval_baseline.py | 返回规则+分数+证据 | 已完成 |
| T06 | 结果转 finding 结构 | retrieval_baseline.py | 可复用知识点卡片 | 已完成 |
| T07 | 示例 CLI 与报告 | retrieval_cli.py | 可运行并生成 JSON | 已完成 |
| T08 | 单元测试 | test_retrieval.py | 全部通过 | 已完成 |
| T09 | 基线验证记录 | poc-small-model-evaluation.md | 有实际结果与截图/日志 | 已完成 |
| T10 | 引擎可选集成 | engine.py provider 配置 | 不影响现有规则与测试 | 已完成 |
| T11 | 标注规范与评测集 | 数据卡 + 评测集 | 可复用 20 SKU | 待开始 |
| T12 | 预训练 embedding 对照 | MiniLM/bge-m3 评估 | 与 TF-IDF 对比 | 待开始 |
| T13 | 小模型训练数据准备 | 训练集/验证集 | 标签与质量达标 | 待开始 |
| T14 | 轻量分类器训练与评测 | 模型 + 报告 | 优于基线才接入 | 待开始 |
| T15 | 答辩材料 | 模型卡、评测、演示 | 可用于答辩 | 待开始 |

## 里程碑

- **M0**：T01–T02 完成（本次）。
- **M1**：T03–T09 完成，不训练检索基线可用。
- **M2**：T10–T12 完成，预训练 embedding 对照。
- **M3**：T13–T15 完成，小模型 PoC 与答辩材料。

## 执行原则

- 先基线后训练；不达标不进入训练。
- 规则库不变；结果默认人工复核。
- 本机 CPU、零额外服务、低成本。