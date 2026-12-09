# SelfCheck 小模型技术设计（V1.0）

## 1. 模块

```
engine/selfcheck/
├─ labels.py          # 标签定义与规则映射
├─ label_router.py    # 轻量多标签分流器（NB + 规则/检索）
├─ analyzer.py        # SelfCheck 分析器（标签+上下文 → findings/summary）
├─ train.py           # 训练脚本，输出模型与报告
└─ cli.py             # 示例入口
```

## 2. 分流器设计

### 2.1 输入
listing 标题/五点/描述 + category/market/platform（支持自定义）。

### 2.2 两路分流
1. **规则/检索关联**：复用规则路由与 TF-IDF 检索，得到相关规则。
2. **轻量标签模型**：Multinomial Naive Bayes（词/字符 n-gram），多标签输出风险标签。

### 2.3 训练数据
- 从规则库生成弱监督样本：规则名称、条款摘要、判定逻辑关键词、改法。
- 增加合成文案样本（绝对化、医疗、保证性承诺等）。
- 标签来自规则/关键词映射，样本与标签写入训练报告。
- 模型保存为 JSON（类别先验、词似然、标签集合、版本）。

### 2.4 输出
```json
{
  "category": "CUSTOM 或目录值",
  "market": "DE 或自定义",
  "platform": "amazon 或自定义",
  "labels": [{"label": "absolute_claim", "confidence": 0.82}],
  "related_rules": ["AMZ-EU-001", "EU-GPSR-003"],
  "evidence": {"keywords": ["100%"], "top_retrieval": "AMZ-EU-001"}
}
```

## 3. SelfCheck 分析器

- 对每个标签生成一条 finding：
  - rule_id：`SC-<标签>-001`
  - rule_name：风险名称
  - level：按标签映射（医疗 blocker、绝对化 high 等）
  - evidence：标签、命中关键词、相关规则、原文片段
  - fix_hint：优先使用关联规则的 fix_template，否则使用标签通用建议
  - confidence：分流置信度（ capped，低分需人工复核）
- 汇总 `summary`：主要风险、优先整改顺序、建议动作。
- 输出与原引擎 finding 结构一致，前端复用知识点卡片。

## 4. 引擎接入

`engine.py` 新增：

```python
if payload.get("enable_selfcheck", False):
    sc = selfcheck_analyze(payload, ruleset)
    findings.extend(sc["findings"])
```

报告新增 `selfcheck` 元信息与 `stats.selfcheck_findings`。默认关闭。

## 5. 前端改动

- 类目/市场/平台增加「自定义（手动输入）」选项与输入框。
- 新增「SelfCheck 分析」开关。
- 体检单卡片显示「SelfCheck」标签，证据区展示标签与依据。

## 6. 测试与验收

- 分流器训练、保存、加载、预测。
- SelfCheck 输出结构、总结与建议。
- 引擎开关、原规则不变、AI/检索不受影响。
- 前端构建与截图验收。

## 7. 约束

- 不从零训练生成式大模型；SelfCheck 是轻量分析器/小模型层。
- 不修改规则库；结果默认人工复核。
- 自定义输入仅作为上下文，不自动写入目录。