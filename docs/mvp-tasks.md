# CrossCheck Demo MVP 任务清单（V1.0）

日期：2026-12-05　|　基线：需求规格 V1.0 + 技术设计 V1.0

| 编号 | 任务 | 负责 | 产出 | 验收 | 状态 |
|---|---|---|---|---|---|
| T01 | 需求规格基线 | 队长 | mvp-baseline-spec.md | 评审通过 | 已完成 |
| T02 | 技术设计基线 | 队员 A | mvp-design.md | 评审通过 | 已完成 |
| T03 | 工程骨架与依赖 | 队员 A/B | apps/web、apps/api、deploy | 可启动 | 进行中 |
| T04 | 规则引擎 HTTP 服务 | 队员 A | engine/api_server.py | /health、/inspect 返回 200 | 已完成 |
| T05 | API：创建检查与查询 | 队员 A | inspection.controller/service | POST /api/checks 返回 findings | 待开始 |
| T06 | Demo 数据存储 | 队员 A | store.ts + data/checks.json | 历史可回看 | 待开始 |
| T07 | 前端首页与表单 | 队员 B | app/page.tsx | 可填入示例并提交 | 待开始 |
| T08 | 前端体检单页 | 队员 B | app/checks/[id]/page.tsx | 显示统计、findings、规则卡片 | 待开始 |
| T09 | 整改包生成 | 队员 A/B | fixpack 接口 + 页面按钮 | 文本可复制 | 待开始 |
| T10 | 规则库页 | 队员 B | app/rules/page.tsx | 60 条规则可浏览 | 待开始 |
| T11 | 部署配置 | 队员 A | deploy/* | docker-compose 配置齐全 | 待开始 |
| T12 | 联调与测试 | 全体 | 测试记录 | 验收清单全部通过 | 待开始 |
| T13 | 演示录屏与材料 | 队长/B | 90 秒视频、截图 | 可用于初赛材料 | 待开始 |

## 验收门禁

- M1：API + 引擎 + 首页可提交。
- M2：体检单 + 整改包 + 历史 + 规则库可用。
- M3：部署配置齐全，12-11/12-12 云上演示。