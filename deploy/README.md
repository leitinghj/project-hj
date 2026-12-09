# CrossCheck Demo 部署说明

## 本地启动（开发）

按顺序启动三个进程：

```bash
# 1. 规则引擎（端口 8090）
python -m engine.api_server --port 8090

# 2. NestJS API（端口 3001）
cd apps/api
npm install
npm run dev

# 3. Next.js Web（端口 3000）
cd apps/web
npm install
NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:3001/api npm run dev
```

浏览器访问：http://127.0.0.1:3000

## Docker Compose（本地或 ECS）

```bash
docker compose -f deploy/docker-compose.yml up --build
```

## 华为云部署（MVP）

1. ECS 4C8G / Ubuntu 22.04，安装 Docker 与 Docker Compose。
2. 克隆仓库并执行 `docker compose -f deploy/docker-compose.yml up -d --build`。
3. 开放安全组端口 3000（或 Nginx 80）。
4. 后续接入 RDS for PostgreSQL / Redis / OBS，替换 `store.ts` 与图像证据来源。

## 生产替换点

- `apps/api/src/store.ts`：JSON 存储 → RDS for PostgreSQL。
- `engine/samples` 的模拟证据 → 华为云 OCR / 视觉 Skill 输出。
- 文本整改包 → 华为云 MaaS（盘古）生成，受 JSON Schema 约束。
- 镜像推送 SWR，按需升级 CCE。