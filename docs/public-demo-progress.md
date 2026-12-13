# CrossCheck 公网 Demo 进度快照（2026-12-11）

状态：**ECS 部署准备完成，等待用户购买 ECS 公网 IP 后执行部署**

> 2026-12-11 更新：已补齐 Docker 同源代理、MaaS 环境变量、数据卷、`deploy/ecs-deploy.sh` 与 `docs/ecs-quickstart.md`；不再尝试 Cloudflare quick tunnel 与 localhost.run。

## 已完成

- Web 与 API 改为同源：`/api/:path*` 由 Next.js 代理到 `http://127.0.0.1:3001`
  - `apps/web/next.config.mjs` 新增 rewrite
  - `apps/web/lib/api.ts` 默认 API base 改为 `/api`
- 本地验证通过：
  - `http://127.0.0.1:3000/api/health` 返回 200
  - 引擎 `8090`、API `3001`、Web `3000` 正常
  - MaaS 真实接通：DeepSeek-V4.1-Flash-1017，示例检查 59 findings（AI 4 条）
- P0 已提交 GitHub：`9535284`
- 作品信息收集表 V2、方案书 V3.0 附录 D 已更新并同步桌面

## 公网 Demo 尝试记录

1. `winget install Cloudflare.cloudflared`：winget 源连接失败（0x80072efd）。
2. 直接下载 cloudflared 官方二进制成功，但 quick tunnel 返回 **429 Tunnelstore request failed**（Cloudflare 限流）。
3. `localhost.run` SSH 隧道曾给出临时地址：
   - `https://5fac02973bc14b.app.lhr.life`
   - `https://7d7aa873214c30.app.lhr.life`
   - 免费线路被限速 60 秒，随后连接断开。
4. `localtunnel` 尝试被用户中止。
5. 结论：**当前没有稳定可用的公网 URL**，不能作为正式提交链接。

## 当前运行状态

- 引擎：`127.0.0.1:8090`（在用户 CMD/PowerShell 窗口运行，MaaS Key 仅存在进程环境变量）
- API：`127.0.0.1:3001`
- Web：`127.0.0.1:3000`
- 本地验收地址：`http://127.0.0.1:3000`

## 下一步（恢复时）

### 方案 A（推荐，符合赛题）：华为云 ECS
1. 购买 ECS：4C8G / Ubuntu 22.04 / 公网 IP；按需或短时包月，优先经济规格。
2. 安全组放行 22、80/443；演示可临时放行 3000。
3. 克隆 GitHub 仓库，配置 `.env`（MaaS URL/Key 在服务器端环境变量；OCR 可选）。
4. 执行 `docker compose -f deploy/docker-compose.yml up -d --build`。
5. 用 ECS 公网 IP 访问 Web，并验证 `/api/health`。
6. 可选：配置域名/Nginx HTTPS。

### 方案 B（临时）：Cloudflare Named Tunnel
- 需要 Cloudflare 账号；创建 named tunnel，稳定性高于 quick tunnel。

### 方案 C（临时）：localtunnel
- 恢复时重试 `npx localtunnel --port 3000`；可能需访问密码页。

## 外部依赖

- ECS 4C8G + 公网 IP（用户购买）
- 可选：域名、TLS 证书
- 可选：华为云 OCR URL/Token
- 20 个真实授权/脱敏 SKU

## 恢复指令

用户回复「继续公网 Demo」后，从方案 A 的 ECS 购买/配置开始；不再重复 Cloudflare quick tunnel 与 localhost.run 免费隧道。