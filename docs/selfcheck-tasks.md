# SelfCheck 小模型任务清单（V1.0）

| 编号 | 任务 | 产出 | 验收 | 状态 |
|---|---|---|---|---|
| SC-01 | 需求规格 | selfcheck-spec.md | 范围与验收明确 | 已完成 |
| SC-02 | 技术设计 | selfcheck-design.md | 模块与接口明确 | 已完成 |
| SC-03 | 标签定义与规则映射 | labels.py | 8 类标签可用 | 已完成 |
| SC-04 | 轻量分流器训练与预测 | label_router.py + train.py | 可训练/保存/加载/预测 | 已完成 |
| SC-05 | SelfCheck 分析器 | analyzer.py | 输出 findings 与总结 | 已完成 |
| SC-06 | 示例 CLI | cli.py | 可运行并生成报告 | 已完成 |
| SC-07 | 引擎可选接入 | engine.py | enable_selfcheck 生效 | 已完成 |
| SC-08 | 前端自定义输入 | app/page.tsx | 自定义值可提交 | 已完成 |
| SC-09 | SelfCheck 开关与卡片 | demo-payload / knowledge-card | 页面可展示 | 已完成 |
| SC-10 | 测试与验证记录 | test_selfcheck.py / 验证文档 | 测试通过、构建通过 | 已完成 |
| SC-11 | 答辩演示材料 | 截图与演示脚本 | 可用于展示 | 待开始 |

## 里程碑

- M0：SC-01/02 完成（本次）。
- M1：SC-03–SC-06 完成，分流器与 SelfCheck 可独立运行。
- M2：SC-07–SC-10 完成，接入 Demo 并验证。
- M3：SC-11 完成，演示材料齐备。