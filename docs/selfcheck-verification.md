# SelfCheck 小模型与轻量标签分流器验证记录

日期：2026-12-05　|　状态：通过

## 1. 交付内容

- `engine/selfcheck/labels.py`：8 类风险标签与规则映射
- `engine/selfcheck/label_router.py`：轻量标签分流器（NB + 关键词兜底 + 检索关联）
- `engine/selfcheck/analyzer.py`：SelfCheck 分析器，输出 findings 与总结
- `engine/selfcheck/train.py`：训练入口，模型保存到 `engine/models/label_router.json`
- `engine/selfcheck/cli.py`：示例分析入口
- `engine/tests/test_selfcheck.py`：SelfCheck 与引擎集成测试
- 前端：自定义类目/市场/平台输入、SelfCheck 开关、SelfCheck 卡片标签

## 2. 训练与运行结果

- 弱监督 + 合成样本：56 条，8 个标签。
- 分流器支持训练、保存、加载、预测；关键词兜底保证明显风险不遗漏。
- 示例 listing 分流结果：`absolute_claim`（绝对化或误导性宣称），置信度 0.95。
- SelfCheck 输出：1 条 finding + 中文总结与整改建议。

## 3. 验证

```bash
python -m engine.selfcheck.train
python -m engine.selfcheck.cli
python -m unittest discover -s engine/tests -v
npm run build
```

- **26 个引擎与 SelfCheck 测试全部通过**。
- Web 构建通过。
- 原规则库 YAML 未修改；SelfCheck 结果默认需人工复核。

## 4. 使用方式

```bash
# 训练分流器
python -m engine.selfcheck.train

# 单独运行 SelfCheck 分析
python -m engine.selfcheck.cli

# 引擎中启用：payload 增加 enable_selfcheck=true
```

首页可选择「自定义（手动输入）」并填写产品类目、目标市场、平台；提交后进入标签分流与 SelfCheck 分析。