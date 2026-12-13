# CrossCheck 华为云 ECS 公网 Demo 快速指南

日期：2026-12-11　|　目标：公网访问 CrossCheck Web 与 `/api/health`

## 1. 购买 ECS（用户操作）

登录 https://console.huaweicloud.com/ → 搜索 **ECS** → 购买弹性云服务器。

建议配置（演示/比赛，按需计费）：

| 项目 | 建议值 |
|---|---|
| 计费模式 | 按需计费（演示几小时）或短时包月 |
| 区域 | 华北-北京四 / 华东-上海一（就近） |
| 规格 | 4 vCPUs / 8 GiB（构建 Next.js 更稳） |
| 镜像 | Ubuntu 22.04 64bit |
| 系统盘 | 40 GiB |
| 公网 IP | 现在购买 / 弹性公网 IP，带宽 5 Mbit |
| 安全组 | 放行 22、3000（演示可用 3000） |
| 登录方式 | 设置密码，或使用密钥对 |

> 不买域名也可以，直接用 `http://ECS公网IP:3000` 演示。

## 2. 放行端口

ECS 控制台 → 安全组 → 入方向 → 添加规则：

- 协议 TCP，端口 `3000`，源 `0.0.0.0/0`
- 22 端口用于远程登录（建议限制为你的 IP）

## 3. 在 ECS 上部署

使用控制台「远程登录」或 CloudShell 进入 ECS，然后执行：

```bash
sudo apt-get update
sudo apt-get install -y git
sudo git clone https://github.com/leitinghj/project-hj.git /opt/crosscheck
cd /opt/crosscheck
sudo bash deploy/ecs-deploy.sh
```

脚本会提示：

1. MaaS API 地址：直接回车使用默认
   `https://api.modelarts-maas.com/v2/chat/completions`
2. MaaS API Key：粘贴轮换后的新 Key（输入不显示）
3. 模型名：回车默认 `DeepSeek-V4.1-Flash-1017`

脚本会安装 Docker、构建并启动 engine / api / web。首次构建约 5–15 分钟。

## 4. 验证

浏览器访问：

```text
http://ECS公网IP:3000
```

健康检查：

```text
http://ECS公网IP:3000/api/health
```

预期返回：

```json
{"status":"ok","engine":{"status":"ok","rules":60},"db":"json-demo-store"}
```

提交一个示例检查，体检单中应出现 `provider=maas` 的 AI 判断。

## 5. 常见问题

- 页面打不开：检查安全组是否放行 3000；确认 ECS 公网 IP 正确。
- `/api/health` 502：等待容器启动，或执行 `docker compose logs -f api`。
- MaaS 报错：检查 Key 是否轮换有效、URL 是否完整；不要在 shell 历史中留下 Key。
- 重启后 Key 丢失：重新运行 `sudo bash deploy/ecs-deploy.sh` 重新输入 Key。

## 6. 停止/清理

```bash
cd /opt/crosscheck
docker compose -f deploy/docker-compose.yml down
```

如需保留检查数据卷，不要加 `-v`。