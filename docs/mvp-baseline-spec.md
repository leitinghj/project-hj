# CrossCheck Demo MVP 基础需求规格（基线 V1.0）

日期：2026-12-05　|　适用：第十一届华为 ICT 大赛中国创新赛（赛题一）　|　状态：基线待评审

## 1. 目标与边界

### 1.1 目标
在 2026-12-15 18:00 初赛截止前，交付一个可运行、可演示、可留证的 MVP：

**粘贴 listing → 选择类目/市场/平台 → 规则路由 → 体检单 → 整改包 → 证据记录。**

### 1.2 本期必须做（P0）
1. 单条 SKU 输入（标题、五点描述、详情描述、语言）。
2. 类目 / 市场 / 平台 / 属性选择（默认：3C 电子配件、德国 DE、Amazon、含电池/无线）。
3. 规则路由（调用规则引擎，路由结果可追溯）。
4. 体检单（按 blocker / high / hint 排序，带规则卡片与证据）。
5. 整改包（文本，可复制）。
6. 证据链（check_id、规则版本、时间戳、检查人）。
7. 规则库浏览页。
8. 健康检查与部署配置。

### 1.3 本期不做（P1/P2，后续路线）
- 浏览器插件、微信小程序、API/ERP 正式接入。
- 华为云 OCR / MaaS 在线调用（演示用结构化模拟证据）。
- 申诉包完整生成、法规雷达自动扫描、多租户与支付。
- CSV 批量导入、图片真实 OCR。

## 2. 用户故事

| 编号 | 用户故事 | 验收要点 |
|---|---|---|
| US-01 | 运营粘贴一条 listing，点击「开始体检」 | 提交后能看到体检单 |
| US-02 | 运营查看某条红色问题 | 能看到规则卡片：条款、出处、生效日期、判定逻辑、改法 |
| US-03 | 运营点「生成整改包」 | 得到可复制文本，含每条问题的改法 |
| US-04 | 合规主管回看历史检查 | 能看到 check_id、规则版本、时间戳 |
| US-05 | 评委打开规则库页 | 能看到 60 条规则及分组、优先级、状态 |

## 3. 输入输出契约

### 3.1 检查输入（前端 → API → 引擎）

```json
{
  "sku": "WLC-PRO-001",
  "category": "3C_ACCESSORY",
  "market": "DE",
  "platform": "amazon",
  "attrs": {"battery": true, "wireless": true, "children": false},
  "listing": {
    "title": "最安全 100% 15W 无线充电器",
    "bullet_points": ["15W 快充，兼容 iPhone 与 Android"],
    "description": "Fast wireless charging pad.",
    "language": "en"
  },
  "product": {
    "manufacturer_name": "Shenzhen CrossCheck Electronics Co., Ltd.",
    "eu_rep_name": "",
    "model_no": "WLC-PRO-001",
    "batch_no": "B202612"
  },
  "supplier_docs": {"rohs_declaration": true},
  "images": [{"id": "main", "detected_symbols": ["ce_mark"]}],
  "certificates": [{"model_no": "WLC-PRO-002"}]
}
```

> 图片的 `detected_symbols` / `image_meta` 由 OCR/视觉 Skill 或人工标注预处理；演示阶段使用结构化模拟数据，不在引擎中读图。

### 3.2 检查输出（引擎 → API → 前端）

```json
{
  "check_id": "CHK-...",
  "checked_at": "...",
  "ruleset": "EU-3C-2026.12-verified-p0",
  "route": {"matched_count": 56, "excluded_count": 4},
  "findings": [{
    "rule_id": "EU-GPSR-001",
    "level": "blocker",
    "rule_status": "verified",
    "clause": "Art. 16(1), Art. 16(3), Art. 19(b)",
    "evidence": {"type": "field_missing", "missing_fields": ["eu_rep_name"]},
    "confidence": 1.0,
    "need_human_review": false,
    "fix_hint": "..."
  }],
  "skipped": [],
  "stats": {"findings_total": 49, "blocker": 12, "high": 23, "hint": 14}
}
```

## 4. API 清单（MVP）

| 方法 | 路径 | 说明 | 返回 |
|---|---|---|---|
| POST | `/api/checks` | 创建检查 | 引擎报告（含 findings） |
| GET | `/api/checks/:id` | 查询检查详情 | 检查记录 |
| GET | `/api/checks` | 检查历史 | 分页列表 |
| GET | `/api/checks/:id/fixpack` | 生成整改包 | `{ text, filename }` |
| GET | `/api/rules` | 规则列表（可按 group/priority/status 过滤） | 规则数组 |
| GET | `/api/rules/:ruleId` | 规则详情 | 单条规则卡片 |
| GET | `/api/health` | 健康检查 | `{ status, engine, db }` |

## 5. 数据模型（Demo 最小版）

| 实体 | 字段 | 说明 |
|---|---|---|
| check | id, sku, category, market, platform, attrs, status, ruleset, created_at, finished_at, checked_by | 检查主记录 |
| finding | check_id, rule_id, level, evidence, confidence, need_human_review | 检查发现 |
| artifact | check_id, type（report/fixpack）, content, created_at | 报告与整改包 |
| rule | 规则 YAML 全字段 | 规则卡片 |

Demo 使用 JSON 文件存储（`apps/api/data/checks.json`）；生产替换为 RDS for PostgreSQL，字段与《开发计划书》3.4 一致。

## 6. 页面需求

| 页面 | 路径 | 功能 |
|---|---|---|
| 首页 | `/` | 输入 listing、选择类目/市场/平台、示例数据填充、发起检查 |
| 体检单 | `/checks/[id]` | 统计卡片、findings 列表（按级别排序）、规则卡片展开、整改包生成 |
| 规则库 | `/rules` | 规则列表、分组/优先级筛选、规则详情 |
| 历史记录 | `/checks` | 历史检查列表 |

## 7. 验收标准

- [ ] 首页可填入示例并提交，返回体检单。
- [ ] 体检单至少显示：欧代缺失、绝对化用语、CE/WEEE 标志、证书型号不一致等问题。
- [ ] 每条 finding 含规则卡片入口与 evidence。
- [ ] 整改包可复制，含 fix_hint。
- [ ] 历史记录可回看，含规则版本与时间戳。
- [ ] 规则库页可浏览 60 条规则。
- [ ] `python -m unittest discover -s engine/tests` 通过；API 与前端有基本联调用例。
- [ ] `docker-compose up --build` 可启动（部署验收时再跑）。

## 8. 非功能需求

- 单 SKU 检查目标 < 30 秒（演示环境 < 10 秒）。
- 规则状态：生产判定只用 verified；draft 规则显示「待核验」。
- 错误处理：引擎不可用时 API 返回 502 + 明确错误，不静默失败。
- 安全：API 不写死密钥；OBS/RDS 凭据走环境变量；演示数据脱敏。
- 部署：Docker Compose；华为云 ECS 部署脚本与说明。

## 9. 依赖与前置条件

| 依赖 | 用途 | 状态 |
|---|---|---|
| Python 3.12 + PyYAML | 规则引擎 | 已就绪 |
| Node 26 + npm | Web / API | 已就绪 |
| 规则库 v0.2 YAML | 规则源 | 已就绪（P0 已核验） |
| 示例 SKU JSON | 演示输入 | 已就绪 |
| 华为云 ECS/RDS/Redis/OBS | 部署 | 待开通（12-11） |

## 10. 变更控制

新增需求必须先替换同等工作量任务；MVP 范围变更需队长确认并更新本文档与《开发计划书》。