# CrossCheck 专用小模型 PoC：不训练检索基线验证记录

日期：2026-12-05　|　基线：TF-IDF（字符 n-gram + 英文词）　|　结果：通过

## 1. 本次交付

- 需求规格：`docs/poc-small-model-spec.md`
- 技术设计：`docs/poc-small-model-design.md`
- 任务清单：`docs/poc-small-model-tasks.md`
- 基线实现：`engine/retrieval_baseline.py`
- 示例 CLI：`engine/retrieval_cli.py`
- 测试：`engine/tests/test_retrieval.py`

## 2. 验证命令与结果

```bash
python -m unittest discover -s engine/tests -v
python -m engine.retrieval_cli --input engine/samples/wlc_pro_001.json --out engine/out/retrieval_baseline_report.json
```

- 全部 **17 个测试通过**（含引擎、AI 判断、检索基线）。
- 规则库 60 条可正常构建索引，规则库文件未修改。
- 空文本不返回伪造结果。

## 3. 示例检索结果

输入：示例无线充电器 listing（含「最安全 100%」「Fast wireless charging pad. Perfect...」等）。

| 排名 | 规则 | 分数 | 匹配词 |
|---|---|---:|---|
| 1 | EU-EMC-003 无线充电器共存与干扰信息缺失 | 0.2891 | 充电、兼容、无线、电器、线充 |
| 2 | AMZ-EU-001 标题含绝对化用语 | 0.2070 | 100%、15w、perfect、安全、快充、最安 |
| 3 | EU-UCC-003 不含充电器销售未明示 | 0.1510 | 充电、电器 |
| 4 | EU-UCC-002 充电功率/协议未标注 | 0.0970 | 充电、电器 |
| 5 | EU-RED-001 无线设备频段与最大功率未标注 | 0.0740 | 无线 |

报告：`engine/out/retrieval_baseline_report.json`

## 4. 结论

- **可用**：不训练、零额外依赖的检索基线已可运行，能返回相关规则与证据。
- **有边界**：对文案中明确出现的词（充电、无线、100%）检索效果较好；对「欧代缺失」「证书缺失」这类需要字段/图像证据的问题，检索不能替代检测器。
- **原则保持**：结果仅作风险提示，不修改规则库，默认人工复核。

## 5. 引擎集成验证（本次新增）

- `engine.engine.inspect()` 新增 `enable_retrieval` 开关，默认关闭。
- 开启后检索 finding 追加到报告，带 `source=retrieval`、匹配词与相似度分数。
- 新增 `engine/tests/test_retrieval_integration.py`：默认关闭、开启生效、与 AI 判断共存。
- 全部 **20 个测试通过**；Web 构建通过。
- 首页新增「检索辅助」开关，体检单卡片显示「检索辅助」标签。

## 6. 下一步

1. 将检索基线作为可选 provider 接入引擎（不影响现有规则与测试）。
2. 用预训练多语 embedding（MiniLM / bge-m3）做对照，评估是否明显优于 TF-IDF。
3. 建立标注评测集，记录 Top-3 命中率、误报率、覆盖率与时延。
4. 若检索基线有效，再进入轻量多标签分类器训练。