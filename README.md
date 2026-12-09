# CrossCheck 跨境电商 AI 合规工作台

## 当前可运行 Demo（MVP）

```bash
# 1. 规则引擎
python -m engine.api_server --port 8090

# 2. API
cd apps/api && npm install && npm run dev

# 3. Web（另开终端）
cd apps/web && npm install
NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:3001/api npm run dev
```

访问 http://127.0.0.1:3000

## 目录

- `apps/web`：Next.js 前端（首页输入 / 体检单 / 历史 / 规则库）
- `apps/api`：NestJS API（检查 / 历史 / 整改包 / 规则 / 健康检查）
- `engine`：Python 规则引擎（YAML 加载、路由、检测器、HTTP 服务）
- `deploy`：Dockerfile、docker-compose、Nginx、部署说明
- `docs`：需求规格、技术设计、任务清单

## 文档

- `docs/mvp-baseline-spec.md`：MVP 基础需求规格
- `docs/mvp-design.md`：技术设计
- `docs/mvp-tasks.md`：任务清单与验收门禁

## 说明

本期 Demo 使用规则库 v0.2（60 条，P0 已核验 26 条）与结构化模拟证据；生产将替换为华为云 OCR、MaaS、RDS、Redis、OBS。