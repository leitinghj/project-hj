# CrossCheck Demo MVP 技术设计（V1.0）

对应《CrossCheck Demo MVP 基础需求规格 V1.0》。

## 1. 架构

```
浏览器（Next.js 页面）
        │  fetch /api/*
        ▼
NestJS API（apps/api）
        │  HTTP POST /inspect
        ▼
Python 规则引擎（engine/api_server.py）
        │  加载 v0.2 核验版 YAML
        ▼
规则库 / 检测器 / findings

NestJS 同时提供：规则查询、历史记录、整改包生成、健康检查。
Demo 存储：JSON 文件；生产：RDS for PostgreSQL。
```

## 2. 目录结构

```
crosscheck/
├─ apps/
│  ├─ web/                 # Next.js 14 + TypeScript + Tailwind
│  │  ├─ app/              # App Router 页面
│  │  ├─ components/       # UI 组件
│  │  └─ lib/              # API 客户端
│  └─ api/                 # NestJS 10
│     ├─ src/
│     │  ├─ main.ts
│     │  ├─ app.module.ts
│     │  ├─ inspection.controller.ts
│     │  ├─ inspection.service.ts
│     │  └─ store.ts       # Demo JSON 存储（可替换为 DB）
│     └─ data/
├─ engine/                 # Python 规则引擎（已验证）
├─ deploy/                 # Dockerfile / compose / nginx / 环境变量
├─ docs/                   # 需求、设计、任务
└─ README.md
```

## 3. 调用链

1. 前端表单 → `POST {API}/checks`。
2. NestJS `InspectionService.inspect()` → 引擎 `POST /inspect`。
3. 引擎返回报告；NestJS 落 JSON 存储并返回前端。
4. 体检单页读取 `findings`，按级别排序展示。
5. 整改包：`GET /checks/:id/fixpack`，按 findings + fix_hint 拼接文本。

## 4. 关键接口与类型

- 输入：`InspectRequest`（见 `engine/integration/inspection.types.ts`）。
- 输出：`InspectionReport`（findings / stats / route / skipped）。
- 规则：`RuleSummary` / `RuleDetail`（来自 YAML）。

## 5. 环境变量

| 变量 | 位置 | 说明 |
|---|---|---|
| `RULE_ENGINE_URL` | API | 引擎地址，默认 `http://127.0.0.1:8090` |
| `PORT` | API | 默认 3001 |
| `NEXT_PUBLIC_API_BASE_URL` | Web | API 地址，默认 `http://127.0.0.1:3001` |
| `DATA_DIR` | API | 检查记录目录，默认 `./data` |
| `RULES_PATH` | 引擎 | 规则 YAML 路径 |
| `OBS_AK/SK`、`DATABASE_URL`、`REDIS_URL` | 生产 | 仅部署时使用，不入库 |

## 6. 错误处理

- 输入缺 sku/category/market/platform：400。
- 引擎不可用：502 + `RULE_ENGINE_UNAVAILABLE`，前端显示启动提示。
- 检测器异常：单条规则进入 skipped，不阻断整次检查。
- 历史记录不存在：404。

## 7. 测试策略

- 引擎：`python -m unittest discover -s engine/tests`（已 7 项通过）。
- API：`POST /api/checks` 用例 + 健康检查。
- 前端：页面渲染 + 表单提交 + 体检单字段校验（Playwright/手动）。
- 部署：Docker Compose 启动 + 健康检查。

## 8. 生产演进

- JSON 存储 → RDS for PostgreSQL（Alembic/Prisma 迁移）。
- 模拟图像证据 → 华为云 OCR + 视觉 Skill。
- 文本整改 → MaaS 盘古生成（JSON Schema 约束）。
- 单实例 ECS → SWR 镜像 + CCE/多副本（后续）。