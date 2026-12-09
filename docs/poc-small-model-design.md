# CrossCheck 专用小模型 PoC 技术设计（V1.0）

对应需求：`docs/poc-small-model-spec.md`

## 1. 总体架构

```
listing 文案
   │
   ├─ 文本预处理（清洗、分词、字符 n-gram）
   ▼
向量化（可插拔）
   ├─ M0：TF-IDF（纯 Python，零依赖）
   └─ M1：预训练多语 embedding（可替换）
   ▼
规则/案例向量索引（只读）
   ▼
Top-K 检索 + 分数 + 证据片段
   ▼
风险卡片（source=retrieval，默认人工复核）
   ▼
可选接入 CrossCheck 引擎
```

## 2. 技术选型

| 方案 | 用途 | 选择理由 |
|---|---|---|
| TF-IDF + 字符 n-gram | M0 基线 | 不训练、零依赖、可快速验证、中文无需分词模型 |
| 预训练多语 embedding | M1 对照 | 语义更强，可与基线对比 |
| 轻量多标签分类器 | M2 | 如果检索基线有效，再训练 |
| 规则引擎 | 最终条款与证据 | 保持权威性与可审计性 |

## 3. 模块设计

### 3.1 `engine/retrieval_baseline.py`
- `tokenize(text)`：英文/数字词 + 中文连续段 2-gram。
- `TfidfIndex`：文档频率、IDF、向量归一化、余弦检索。
- `build_rule_documents(ruleset)`：规则卡片 → 检索文档。
- `retrieve(text, top_k)`：返回规则、分数、证据片段。
- `to_findings(...)`：转换为引擎 finding 结构。

### 3.2 `engine/retrieval_cli.py`
- 加载规则库与示例 listing；
- 输出 Top-K 检索结果；
- 保存 JSON 报告到 `engine/out/`。

### 3.3 测试 `engine/tests/test_retrieval.py`
- 索引构建、空文本、Top-K、字段结构、规则库不变。

## 4. 数据结构

### 检索文档
```json
{
  "rule_id": "AMZ-EU-001",
  "title": "标题含绝对化用语",
  "group": "K. Amazon 平台规则",
  "text": "规则名称 + 条款摘要 + 改法 + 法规 + 分组",
  "priority": "blocker",
  "status": "draft",
  "source_url": "..."
}
```

### 检索结果
```json
{
  "rule_id": "AMZ-EU-001",
  "rule_name": "标题含绝对化用语",
  "level": "blocker",
  "rule_status": "draft",
  "source": "retrieval",
  "clause": "Amazon 商品详情页政策（标题与宣称）",
  "fix_hint": "替换绝对化用语为可验证描述",
  "evidence": {
    "type": "retrieval",
    "score": 0.42,
    "matched_text": "最安全 100% 15W 无线充电器",
    "matched_terms": ["绝对化", "用语", "标题"]
  },
  "confidence": 0.42,
  "need_human_review": true
}
```

## 5. 与现有引擎的关系

- 规则引擎、检测器、AI 判断层保持不变。
- 检索基线作为独立模块，输出同样 finding 结构，前端可复用知识点卡片。
- **已完成可选接入**：`payload.enable_retrieval=true` 时启用，默认关闭；不影响现有规则、AI 判断与测试。
- 报告新增 `retrieval` 元信息（mode/hits/top_score）与 `stats.retrieval_findings`。
- CLI 新增 `--retrieval` 开关；前端首页新增「检索辅助」开关。
- 规则库 YAML 只读，检索结果不直接写成正式规则。

## 6. 评测设计

- 对照组：纯关键词/规则、离线语义启发式、TF-IDF 检索、后续 embedding/小模型。
- 指标：Top-3 命中率、误报率、覆盖率、时延。
- 评测集：沿用 20 个 SKU 的金标准；标注规范与 Kappa 要求沿用方案书。
- 结果写入 `docs/poc-small-model-evaluation.md`。

## 7. 成本与部署

- 本机 CPU 即可；无训练、无 GPU、无外部 API。
- 索引进程启动时构建，规则库 60 条规模下毫秒级。
- 后续预训练模型可量化后用 ONNX Runtime 部署到 ECS。

## 8. 风险与应对

| 风险 | 应对 |
|---|---|
| TF-IDF 语义能力弱 | 仅作基线，M1 替换预训练 embedding |
| 跨语言/跨类目泛化弱 | 扩充数据与规则包，低置信度转人工 |
| 误报过多 | 阈值 + 人工复核 + 不直接裁定 |
| 规则库被误改 | 索引只读，测试校验文件 hash |