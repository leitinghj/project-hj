# CrossCheck 华为云公网 Demo 部署说明

日期：2026-12-09　|　状态：待云资源开通后执行

## 1. 目标拓扑

```
用户浏览器 → ECS Nginx :80/443
                 ├─ /        → Web（Next.js :3000）
                 └─ /api/    → API（NestJS :3001）
                                  └─ 规则引擎（Python :8090）
RDS PostgreSQL / Redis / OBS 作为生产数据层（当前 Demo 使用 JSON 存储）
```

## 2. 华为云资源清单

| 资源 | 建议规格 | 用途 |
|---|---|---|
| ECS | 4C8G / Ubuntu 22.04 / 40G 系统盘 | 运行 Docker Compose |
| RDS for PostgreSQL | 2C4G / 50G | 规则、检查记录（生产替换 JSON） |
| Redis | 1G 主从 | 缓存与任务队列 |
| OBS | 私有桶 | 商品图、证书、报告 |
| SWR | 个人版 | 镜像仓库 |
| CES | 基础监控 | 告警 |
| 安全组 | 开放 80/443（或演示 3000） | 公网访问 |

## 3. 部署步骤

1. 在华为云控制台购买 ECS（4C8G，Ubuntu 22.04），绑定公网 IP。
2. 安全组放行 22、80、443（演示可临时放行 3000）。
3. SSH 登录 ECS，安装 Docker 与 Docker Compose。
4. 上传或 git clone CrossCheck 项目。
5. 配置 `.env`（参照 `deploy/.env.example`）：
   - `RULE_ENGINE_URL=http://engine:8090`
   - `NEXT_PUBLIC_API_BASE_URL=http://<ECS公网IP>/api`
6. 执行：
   ```bash
   docker compose -f deploy/docker-compose.yml up -d --build
   ```
7. 浏览器访问 `http://<ECS公网IP>:3000`（或经 Nginx 80）。
8. 健康检查：`/api/health`、`/health`（引擎）。

## 4. 生产替换点

- `apps/api/src/store.ts` JSON 存储 → RDS for PostgreSQL。
- 图像/证书 OCR → 华为云 OCR（`OCR_MODE=huawei`，配置 `HUAWEI_OCR_URL`/`HUAWEI_OCR_TOKEN`）。
- 整改/分析生成 → 华为云 MaaS（`AI_JUDGE_MODE=maas`，配置 `MAAS_API_URL`/`MAAS_API_KEY`/`MAAS_MODEL=DeepSeek-V4.1-Flash-1017`）。
- 镜像推 SWR；部署至 ECS 或 CCE。

## 5. 当前阻塞

- 需要用户开通 ECS/RDS/Redis/OBS/SWR，并提供公网 IP/域名（可选）。
- MaaS 需要用户提供 API URL 与轮换后的 Key；OCR 需要 OCR URL/Token。
- 未提供前，本地 Demo 与 Docker Compose 配置可先验证。