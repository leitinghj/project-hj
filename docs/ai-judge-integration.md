# CrossCheck AI 判断层接入说明

日期：2026-12-05　|　版本：v0.1

## 1. 设计原则

- **规则库不变**：`CrossCheck_欧盟3C规则库_v0.2_核验版.yaml` 不做任何修改。
- **AI 是叠加层**：在规则路由与检测器之外，新增独立 AI 语义判断；AI 结果不写成正式规则。
- **AI 结果默认需人工复核**：`source=ai`、`rule_status=ai-draft`、`need_human_review=true`。
- **默认离线可用**：无模型 Key 时使用语义启发式；配置后可调用华为云 MaaS 或 OpenAI 兼容接口。
- **全类目/全市场可用**：规则包未覆盖时，AI 判断仍可对 listing 文案做语义风险识别。

## 2. 判断能力

当前离线层覆盖三类语义风险：

| 类别 | 示例 | 输出 |
|---|---|---|
| 绝对化 / 误导性宣称 | best、100%、最安全、第一、No.1 | AI-CLAIM-001（high） |
| 医疗 / 功效宣称 | cure、treat、clinically proven、医生推荐、治疗 | AI-CLAIM-002（blocker） |
| 保证性承诺 | guarantee、money back、无条件、终身 | AI-CLAIM-003（high） |

在线模式可扩展为任意类目/市场的语义合规判断，由 Prompt 约束输出 JSON。

## 3. 接入方式

引擎 `inspect()` 在规则检测后调用 AI 判断层：

```python
if payload.get("enable_ai", True):
    ai_findings, ai_meta = judge_listing(payload)
    findings.extend(ai_findings)
```

报告新增：

```json
"ai": {"enabled": true, "mode": "offline", "provider": "offline-heuristic", "findings": 3},
"stats": {"ai_findings": 3}
```

前端可通过 `enable_ai` 开关控制；AI finding 卡片显示「AI 判断」标签与人工复核提示。

## 4. 在线模式配置

支持 OpenAI 兼容的 `chat/completions` 接口：

| 环境变量 | 用途 |
|---|---|
| `AI_JUDGE_MODE` | `offline`（默认）/ `maas` / `openai` |
| `AI_JUDGE_ENABLED` | `true` / `false` |
| `MAAS_API_URL` / `MAAS_API_KEY` / `MAAS_MODEL` | 华为云 MaaS / 盘古接口 |
| `OPENAI_BASE_URL` / `OPENAI_API_KEY` / `OPENAI_MODEL` | OpenAI 兼容接口 |

例如（DeepSeek 模型，MaaS 调用）：

```bash
set AI_JUDGE_MODE=maas
set MAAS_API_URL=https://<你的MaaS地址>/v1
set MAAS_API_KEY=<你的MaaS Key>
set MAAS_MODEL=DeepSeek-V4.1-Flash-1017
python -m engine.api_server --port 8090
```

模型名也可通过 `MAAS_MODEL` 覆盖；当前默认示例模型为 `DeepSeek-V4.1-Flash-1017`。

在线调用失败时自动回退离线启发式，并在 `ai.error` 中记录原因。

## 5. 类目与市场扩展

前端目录已扩展为：

- **10 类产品**：3C、玩具、化妆品、食品接触、纺织、家居、母婴、宠物、运动户外、汽车配件。
- **15 个市场**：德/法/意/西、欧盟、英、美、日、东南亚、中东、澳、加、韩、巴西、印度。
- **6 个平台**：Amazon、TikTok Shop、Temu、Shopee、速卖通、独立站。

未覆盖规则包的组合仍可运行 AI 语义判断；规则包待扩展，AI 结果只作为辅助提示。

## 6. 验证

```bash
python -m unittest discover -s engine/tests -v
python -m engine.cli --input engine/samples/wlc_pro_001.json --out engine/out/sample_report_ai.json
```

## 7. 生产注意事项

- AI 结果不是法规裁定，必须人工复核。
- 在线模型需设置超时、JSON 解析失败兜底、调用量与成本监控。
- 规则库升级仍走「草案 → 双人复核 → verified」流程，AI 发现不能直接入库。
- 语义模型输出需约束 JSON Schema，禁止编造法规出处。