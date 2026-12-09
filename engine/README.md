# CrossCheck 判定引擎示例（YAML → findings）

把 `CrossCheck_欧盟3C规则库_v0.2_核验版.yaml` 接入判定引擎的最小可运行示例。包含：规则加载与校验、规则路由、检测器、findings 输出、CLI 与 HTTP 服务。

## 目录

```
engine/
├─ loader.py          # YAML 加载 + Schema 校验（Rule / RuleSet）
├─ router.py          # 类目 × 市场 × 平台 × 属性 路由
├─ detectors.py       # 按 detect_logic 执行 15 类检测器
├─ engine.py          # 一次检查的编排（route → detectors → report）
├─ cli.py             # 命令行入口
├─ api_server.py      # 最小 HTTP 服务（给 NestJS 调用）
├─ samples/
│  └─ wlc_pro_001.json  # 示例 SKU（无线充电器）
├─ out/               # 运行输出（自动创建）
└─ tests/test_engine.py
```

## 快速开始

```bash
cd crosscheck
python -m engine.cli --input engine/samples/wlc_pro_001.json
```

只使用已核验（verified）规则：

```bash
python -m engine.cli --verified-only
```

启动 HTTP 服务：

```bash
python -m engine.api_server --port 8090
curl -X POST http://127.0.0.1:8090/inspect \
  -H "Content-Type: application/json" \
  --data-binary "@engine/samples/wlc_pro_001.json"
```

运行测试：

```bash
python -m unittest discover -s engine/tests -v
```

## 输入结构（示例）

```json
{
  "sku": "WLC-PRO-001",
  "category": "3C_ACCESSORY",
  "market": "DE",
  "platform": "amazon",
  "attrs": {"battery": true, "wireless": true},
  "listing": {"title": "...", "bullet_points": ["..."], "description": "...", "language": "en"},
  "product": {"eu_rep_name": "", "model_no": "WLC-PRO-001", "batch_no": "B202612"},
  "supplier_docs": {"rohs_declaration": true},
  "images": [{"id": "main", "detected_symbols": ["ce_mark"], "image_meta": {"ce_mark": {"height_mm": 4.2}}}],
  "certificates": [{"model_no": "WLC-PRO-002"}]
}
```

## detect_logic → 检测器

| type | 输入字段 | 判定逻辑 |
|---|---|---|
| `field_missing` | `fields`、`scope` | 在 product/listing/seller_central/supplier_docs 中查找字段；缺失即 finding |
| `keyword_regex` | `patterns`、`scope` | 在 title/bullet_points/description 中正则匹配（如 absolute 用语） |
| `keyword_missing` | `keywords`、`scope` | 要求出现的关键词未出现即 finding（说明书/包装缺失会标记需人工复核） |
| `document_language` | `required` | 检查 listing/manual 语言；并结合 market 推导目标语言（DE→DE） |
| `document_missing` | `documents` | 检查 supplier_docs 中是否有指定文档 |
| `document_fields` | `document`、`required` | 检查 DoC 等文档的必备字段 |
| `document_consistency` | `fields` | 比对 listing 型号与证书型号等 |
| `image_logo` | `target` | 由图像 Skill 输出 `detected_symbols`，引擎判断标志是否存在 |
| `image_logo_size` / `image_logo_spec` / `image_quality` / `image_check` | `target` / `checks` | 由图像 Skill 输出 `image_meta`，引擎判断尺寸/清晰度/主图规范 |
| `logic_check` | `condition` | 预留；当前输出 skipped，待业务逻辑实现 |

> 生产环境中的 `detected_symbols` / `image_meta` 由华为云 OCR/视觉检测或人工标注提供；判定引擎只消费结构化证据，不直接读图。

## 输出

```json
{
  "engine_version": "0.1.0",
  "check_id": "CHK-20261202-XXXXXX",
  "ruleset": "EU-3C-2026.12-verified-p0",
  "route": {"matched_count": 56, "excluded_count": 4, "matched_rules": [...]},
  "findings": [
    {
      "rule_id": "EU-GPSR-001",
      "level": "blocker",
      "rule_status": "verified",
      "clause": "Art. 16(1), Art. 16(3), Art. 19(b)",
      "fix_hint": "在 listing、包装与说明书补充欧盟负责人信息块……",
      "evidence": {"type": "field_missing", "missing_fields": ["eu_rep_name", "eu_rep_address", "eu_rep_contact"]},
      "confidence": 1.0,
      "need_human_review": false
    }
  ],
  "skipped": [
    {"rule_id": "EU-CE-006", "reason": "未实现 detector: logic_check"}
  ],
  "stats": {"findings_total": 49, "blocker": 12, "high": 23, "hint": 14, "skipped": 3}
}
```

## 接入 NestJS（方案书技术栈）

推荐把引擎作为独立判定服务（Python/任意语言均可），NestJS 通过 HTTP 调用；规则库与检测器升级不影响业务 API。

`apps/api/src/modules/inspection/inspection.service.ts`：

```ts
import { BadGatewayException, Injectable } from '@nestjs/common';

export interface InspectRequest {
  sku: string;
  category: string;
  market: string;
  platform: string;
  attrs?: Record<string, boolean>;
  listing?: Record<string, unknown>;
  product?: Record<string, unknown>;
  supplier_docs?: Record<string, unknown>;
  images?: Array<Record<string, unknown>>;
  certificates?: Array<Record<string, unknown>>;
}

@Injectable()
export class InspectionService {
  private readonly engineUrl = process.env.RULE_ENGINE_URL ?? 'http://127.0.0.1:8090';

  async inspect(payload: InspectRequest) {
    const res = await fetch(`${this.engineUrl}/inspect`, {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify(payload),
    });
    if (!res.ok) {
      throw new BadGatewayException(`rule engine failed: ${res.status}`);
    }
    return res.json();
  }
}
```

控制器中 `POST /api/checks` 调用 `InspectionService.inspect()`，把返回的 `findings` 写入 `checks/findings` 表，并保留 `check_id`、`ruleset`、`checked_at` 作为证据链。

也可以直接在 Node 侧加载同一 YAML（`yaml` 包）并复用 `router.py` / `detectors.py` 的逻辑；建议先把规则引擎独立部署，后续再按团队资源合并。

## 生产化注意事项

1. **只启用已核验规则**：入口加 `include_statuses={"verified"}`；pending 规则（Amazon/国家法规）先做提示，不直接作为判定。
2. **证据必填**：每条 finding 必须带 `evidence`（字段名/条款/图片区域），没有证据不出报告。
3. **低置信度转人工**：`confidence < 0.8` 或 `need_human_review=True` 的项进入人工复核队列。
4. **规则版本**：报告保存 `ruleset` 与 `checked_at`；历史检查按当时版本解释。
5. **检测器扩展**：新增 `detect_logic.type` 时，在 `detectors.py` 注册函数，并在规则库备注中注明依赖的 Skill/数据。
6. **图像与文档**：`image_logo` / `image_meta` / DoC 解析由华为云 OCR、视觉检测或人工标注预处理，引擎不直接读图。

## 文件与命令速查

```bash
# 规则校验摘要
python -c "from engine.loader import load_ruleset, validate_ruleset; import json; print(json.dumps(validate_ruleset(load_ruleset()), ensure_ascii=False, indent=2))"

# 单次检查
python -m engine.cli --input engine/samples/wlc_pro_001.json --out engine/out/sample_report.json
```