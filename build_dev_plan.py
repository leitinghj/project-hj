# -*- coding: utf-8 -*-
"""生成《CrossCheck 软件开发计划书（MVP V1.0）》"""
import os
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx_helpers import (
    doc, sec, cn, para, h1, h2, h3, bullet, code_block, figure, table,
    setup_header_footer, save, INK, BLUE, GREY,
)

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
OUT = os.path.join(BASE, "CrossCheck_软件开发计划书_V1.0.docx")

setup_header_footer("CrossCheck · 软件开发计划书（MVP V1.0）")

# ================= 封面 =================
for _ in range(1):
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("第十一届华为 ICT 大赛中国创新赛 · 赛题一"), size=10.5, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(8)
cn(p.add_run("CrossCheck 跨境电商合规体检平台"), size=12, color=BLUE, bold=True)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(36)
p.paragraph_format.space_after = Pt(4)
cn(p.add_run("软件开发计划书"), font="黑体", size=30, bold=True, color=BLUE)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(28)
cn(p.add_run("MVP V1.0　|　从方案到可运行软件的执行计划"), size=12, color=INK)

p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(20)
pPr = p._p.get_or_add_pPr()
from docx.oxml import OxmlElement
bd = OxmlElement("w:pBdr")
bottom = OxmlElement("w:bottom")
bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "8"); bottom.set(qn("w:color"), "1D5C9E")
bd.append(bottom); pPr.append(bd)

info = [
    ("文档用途", "指导 CrossCheck MVP 的设计、开发、测试与初赛交付"),
    ("适用赛段", "第十一届华为 ICT 大赛中国创新赛 · 初赛（2026-12-15 18:00 截止）"),
    ("开发周期", "2026-12-03 至 2026-12-15（13 天冲刺）；晋级后 5 周演进"),
    ("团队规模", "3 名学生 + 1 名指导教师"),
    ("文档版本", "V1.0　|　2026 年 12 月 2 日"),
]
for k, v in info:
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    cn(p.add_run(k + "："), size=10.5, bold=True, color=INK)
    cn(p.add_run(v), size=10.5, color=INK)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(30)
cn(p.add_run("CrossCheck 团队 · 2026 年 12 月"), size=10, color=GREY)

# ================= 目录 =================
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.page_break_before = True
p.paragraph_format.space_after = Pt(12)
cn(p.add_run("目　　录"), font="黑体", size=16, bold=True, color=BLUE)
p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.5
from docx_helpers import field
field(p, r' TOC \o "1-2" \h \z \u ')
p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(10)
cn(p.add_run("提示：在 Word 中全选（Ctrl+A）后按 F9，选择“更新整个目录”，即可生成带页码的目录。"), size=9, color=GREY)

# ================= 文档信息 =================
h1("文档信息与版本记录", page_break=True)
table(
    ["项目", "内容"],
    [
        ["文档名称", "CrossCheck 软件开发计划书（MVP V1.0）"],
        ["对应产品", "CrossCheck 跨境电商合规体检平台"],
        ["对应方案", "《CrossCheck 跨境电商合规体检平台 方案书 V2.0》"],
        ["文档版本", "V1.0"],
        ["编制日期", "2026-12-02"],
        ["编制人", "CrossCheck 团队（队长）"],
        ["审核人", "指导教师（待签字）"],
        ["适用范围", "团队内部执行；作为初赛材料的技术支撑文件之一"],
    ],
    widths=[4.0, 11.8],
    cap="文档信息",
)
table(
    ["版本", "日期", "修订人", "修订说明"],
    [
        ["V1.0", "2026-12-02", "队长", "首版：范围、技术设计、13 天排期、WBS、验收标准"],
        ["", "", "", ""],
    ],
    widths=[2.6, 3.0, 3.2, 7.0],
    cap="版本记录",
)

# ================= 一、项目概述 =================
h1("一、项目概述")

h2("1.1 背景与目标")
para("《CrossCheck 跨境电商合规体检平台 方案书 V2.0》已经完成产品定位、创新点、数据集、技术方案与参赛材料设计。"
     "本计划书是方案书的执行版：把「写清楚」变成「做出来」。目标是在 2026-12-15 18:00 初赛截止前，"
     "交付一个可运行、可演示、可评测的 MVP，同时为晋级后的完整版开发打好工程基础。")
para("具体目标：")
bullet("交付可运行 MVP：listing 输入 → 规则路由 → 多模态判定 → 体检单 → 整改包 → 证据记录，全流程可演示。")
bullet("完成华为云部署：ECS + RDS + Redis + OBS + MaaS/OCR，Web 控制台公网可访问。")
bullet("完成 20 个真实 SKU 评测，产出规则覆盖率、误报率、时延等可量化结果。")
bullet("支撑初赛材料：模板 1、方案书 V2.0、90 秒演示视频、答辩 PPT 初稿。")
bullet("晋级后 5 周内完成完整版演进（多市场、申诉包、法规雷达、浏览器插件）。")

h2("1.2 建设范围")
para("13 天工期决定了必须收敛范围。本计划把功能分为「MVP 必做」「完整版」「本期不做」三档，"
     "任何新增需求必须先替换掉同等工作量的其他任务，避免范围蔓延。")
table(
    ["模块", "MVP（初赛必做）", "完整版（总决赛/赛后）", "本期不做"],
    [
        ["输入", "粘贴 listing、上传商品图（单条检查）", "CSV 批量导入、浏览器插件、API/ERP 对接", "移动端 App"],
        ["规则", "欧盟 3C 电子配件 60 条规则 + 类目路由", "多市场、多品类 300+ 条规则、私有规则库", "全自动法规抓取"],
        ["判定", "文案判定（规则 + LLM 解释）、图像判定（OCR + 标志检测）、证书解析（简化）", "证书全自动解析、跨语言语义判定、多模态融合增强", "人工检测与认证"],
        ["输出", "体检单、整改包（文本）、证据链", "申诉包、图片自动标注、PDF 报告导出", "自动改图"],
        ["法规雷达", "静态演示页（用预置数据展示）", "法规自动扫描、影响分析、整改排期", "全自动法规采集"],
        ["平台", "Web 控制台（桌面端优先）", "浏览器插件、开放 API、白标", "移动端"],
    ],
    widths=[2.2, 5.4, 5.0, 3.2],
    font_size=8.8,
    cap="建设范围：MVP / 完整版 / 本期不做",
)

h2("1.3 成功标准")
table(
    ["维度", "成功标准", "验证方式"],
    [
        ["可演示", "从上传 listing 到生成体检单、整改包全流程演示无阻断", "12-14 内部演示验收"],
        ["可评测", "20 个真实 SKU 完成评测，规则覆盖率、误报率、时延有数据", "评测报告（12-13）"],
        ["可部署", "华为云 ECS 公网可访问，RDS/Redis/OBS 正常连接", "公网 URL + 部署录屏"],
        ["可追溯", "每次检查记录规则版本、证据片段与时间戳", "数据库抽查"],
        ["可提交", "模板 1、方案书、演示视频、源码仓库齐备", "12-15 提交检查清单"],
    ],
    widths=[2.8, 8.6, 4.4],
    cap="MVP 成功标准",
)

# ================= 二、产品需求基线 =================
h1("二、产品需求基线")

h2("2.1 核心用户流程")
para("MVP 只保留一条主流程，所有功能围绕它服务：")
code_block([
    "① 卖家粘贴/上传 listing 与商品图",
    "② 选择产品类目、目标市场、平台",
    "③ 系统路由出适用规则集并执行三模态判定",
    "④ 生成红黄绿体检单（按下架风险排序，附规则卡片）",
    "⑤ 生成整改包（可粘贴文案、补件清单）并写入证据链",
    "⑥（P1）法规雷达演示：新规生效 → 受影响 SKU 清单",
])

h2("2.2 MVP 功能清单")
table(
    ["编号", "功能", "描述", "优先级", "验收标准"],
    [
        ["F-01", "演示登录", "简化账号登录，进入工作台", "P1", "可登录并进入工作台"],
        ["F-02", "Listing 输入", "粘贴标题、五点描述、详情描述", "P0", "可保存并提交检查"],
        ["F-03", "商品图上传", "上传主图/包装图，存储 OBS", "P0", "上传成功并可预览"],
        ["F-04", "规则路由", "按类目/市场/平台/属性选择规则集", "P0", "路由结果与规则表一致"],
        ["F-05", "文案判定", "禁用词、绝对化用语、语义宣称", "P0", "输出带证据的 findings"],
        ["F-06", "图像判定", "OCR + CE/WEEE/电池标志检测", "P0", "样例图可检出缺失"],
        ["F-07", "证书解析", "证书 OCR 与型号一致性（简化）", "P1", "输出字段与差异"],
        ["F-08", "体检单", "红黄绿排序、规则卡片查看", "P0", "页面完整展示 findings"],
        ["F-09", "整改包", "生成可粘贴文案与补件清单", "P0", "可复制导出"],
        ["F-10", "证据链", "检查记录含规则版本、时间戳", "P0", "数据库与页面可查"],
        ["F-11", "CSV 批量导入", "批量 SKU 排队检查", "P1", "10 条测试数据可跑"],
        ["F-12", "法规雷达（演示）", "预置数据演示新规影响", "P2", "页面可演示"],
        ["F-13", "检查历史", "历史检查列表与详情", "P1", "可分页查看"],
        ["F-14", "API 健康检查", "/api/health 返回服务状态", "P1", "监控可调用"],
        ["F-15", "管理后台", "规则维护、用户管理", "P2", "本期不做"],
    ],
    widths=[1.6, 3.0, 6.0, 1.6, 3.6],
    font_size=8.5,
    cap="MVP 功能清单",
)

h2("2.3 非功能需求")
table(
    ["类别", "要求", "验收方式"],
    [
        ["性能", "单 SKU 检查 ≤30 秒（MVP 允许 ≤60 秒）；批量 500 SKU ≤10 分钟为完整版目标", "压测报告"],
        ["可用性", "比赛演示期间环境可用；关键页面无阻断", "演示验收"],
        ["安全", "全站 HTTPS；密钥只存环境变量；上传文件访问受控", "安全检查表"],
        ["合规", "只提示不裁定；不承诺保证合规；案例脱敏", "产品文案审查"],
        ["可维护", "模块化、接口文档、关键模块单元测试", "代码评审"],
        ["可移植", "Docker Compose 一键部署到 ECS", "部署演练"],
    ],
    widths=[2.2, 9.6, 4.0],
    cap="非功能需求",
)

# ================= 三、技术设计 =================
h1("三、技术设计")

h2("3.1 总体架构")
figure(os.path.join(ASSETS, "architecture.png"), "总体架构：接入层 / 应用层 / AI 编排层 / 数据层 / 华为云基础设施", width_cm=16.0)
para("一次检查的数据流：商品信息从 Web 控制台进入 → 应用层完成鉴权与任务排队 → Router Agent 按属性路由出规则集 → "
     "Inspector Agent 并行调用文案、图像、文档三个 Skill 产出 findings → Reporter Agent 生成体检单、整改包与申诉包 → "
     "结果写入 RDS，文件归档 OBS，检查记录带规则版本与时间戳。批量任务通过 Redis 队列削峰。")

h2("3.2 技术栈")
table(
    ["层次", "技术 / 版本", "用途"],
    [
        ["前端", "Next.js 14 + TypeScript + Tailwind CSS", "Web 控制台、体检单、整改包页面"],
        ["后端", "NestJS 10 + TypeScript", "REST API、任务编排、鉴权"],
        ["数据库", "RDS for PostgreSQL 15 + pgvector", "规则、商品、检查记录、案例向量"],
        ["缓存 / 队列", "Redis 7", "规则缓存、批量任务队列"],
        ["对象存储", "OBS", "商品图、证书、报告归档"],
        ["大模型", "华为云 MaaS（盘古）", "语义判定、整改文案生成"],
        ["OCR", "华为云 OCR", "图片与证书文字识别"],
        ["部署", "Docker + SWR + ECS（4C8G，Ubuntu 22.04）", "应用部署与镜像管理"],
        ["监控", "CES + 应用日志", "时延、错误率、资源监控"],
        ["开发工具", "码道 CodeArts 代码智能体 + AI 开发者空间", "需求理解、代码生成、构建、修复、部署"],
    ],
    widths=[2.6, 6.8, 6.4],
    font_size=8.8,
    cap="技术栈与版本",
)

h2("3.3 代码仓库结构")
code_block([
    "crosscheck/",
    "├─ apps/",
    "│  ├─ web/                 # Next.js 前端（上传、体检单、整改包、历史）",
    "│  └─ api/                 # NestJS 后端（API、任务编排、鉴权）",
    "├─ packages/",
    "│  ├─ rules/               # 规则库 YAML + 路由表 + 校验脚本",
    "│  ├─ skills/              # 5 个 Skill：route/text/vision/doc/report",
    "│  └─ shared/              # 类型定义、JSON Schema、工具函数",
    "├─ deploy/                 # Dockerfile、docker-compose、Nginx、部署脚本",
    "├─ docs/                   # 方案书、接口文档、评测报告",
    "├─ tests/                  # 单测、集成、E2E",
    "└─ README.md               # 快速开始、架构说明、部署指南",
])

h2("3.4 核心数据模型")
table(
    ["表名", "说明", "关键字段"],
    [
        ["tenants", "租户（演示期单租户）", "id, name, plan, created_at"],
        ["users", "用户", "id, tenant_id, email, password_hash, role"],
        ["products", "商品 / SKU", "id, tenant_id, sku, category, market, platform, attrs(jsonb)"],
        ["rules", "规则卡片", "rule_id, group, name, regulation, clause_text, source_url, version, effective_from, priority, detect_logic(jsonb), fix_template"],
        ["rule_versions", "规则版本", "id, rule_set_version, published_at, changelog"],
        ["cases", "判罚案例", "id, platform, category, violation_type, result, source_url, published_at"],
        ["checks", "检查记录", "id, tenant_id, product_id, rule_set_version, status, created_at, finished_at"],
        ["findings", "检查发现", "id, check_id, rule_id, level, evidence(jsonb), confidence, need_human_review"],
        ["artifacts", "产物文件", "id, check_id, type（report/fixpack/appeal）, storage_url, created_at"],
        ["eval_items", "评测集标注", "id, sku_id, item_type, expected, annotated_by, kappa_group"],
    ],
    widths=[2.6, 4.2, 9.0],
    font_size=8.5,
    cap="核心数据模型",
)

h2("3.5 API 清单（v1）")
table(
    ["方法", "路径", "说明", "关键参数"],
    [
        ["POST", "/api/checks", "创建一次检查", "product_id / listing 文本、market、platform、category"],
        ["GET", "/api/checks/{id}", "查询检查状态", "—"],
        ["GET", "/api/checks/{id}/report", "获取体检单", "—"],
        ["POST", "/api/checks/{id}/fixpack", "生成整改包", "—"],
        ["GET", "/api/checks", "检查历史列表", "page、size、status"],
        ["GET", "/api/rules", "规则列表", "group、market、platform、category"],
        ["GET", "/api/rules/{rule_id}", "规则详情（规则卡片）", "—"],
        ["POST", "/api/uploads", "上传商品图 / 证书", "multipart/form-data"],
        ["POST", "/api/eval/run", "内部评测跑批", "eval_set_id"],
        ["GET", "/api/health", "健康检查", "—"],
    ],
    widths=[1.6, 5.4, 4.6, 5.2],
    font_size=8.8,
    cap="API 清单",
)

h2("3.6 Skill 接口定义")
para("所有 Skill 遵循统一契约：输入 JSON、输出 findings 数组，必须带 evidence 与 confidence；超时或异常返回结构化错误，不静默失败。")
code_block([
    "interface SkillResult {",
    "  findings: Array<{ rule_id: string; level: 'blocker'|'high'|'hint';",
    "                     evidence: object; confidence: number; }>;",
    "  error?: { code: string; message: string };",
    "}",
    "run(input: SkillInput, context: SkillContext): Promise<SkillResult>",
])
table(
    ["Skill", "输入", "输出", "依赖"],
    [
        ["skill-rule-route", "category / market / platform / attrs", "规则集（rule_id 列表 + 优先级）", "规则库"],
        ["skill-text-check", "listing 文本 + 文案规则", "文案 findings", "规则 + 案例向量"],
        ["skill-vision-check", "商品图 + 图像规则", "图像 findings（标志/警示/欧代）", "华为云 OCR"],
        ["skill-doc-check", "证书文件 + 文档规则", "文档 findings（型号/有效期）", "OCR + 抽取"],
        ["skill-report-gen", "findings + 规则卡片", "体检单 / 整改包（结构化 JSON）", "MaaS 盘古"],
    ],
    widths=[3.2, 5.0, 5.2, 3.2],
    font_size=8.8,
    cap="五个 Skill 的输入输出",
)

h2("3.7 部署架构与配置")
table(
    ["项目", "配置", "说明"],
    [
        ["ECS", "4C8G / Ubuntu 22.04 / 40G 系统盘", "Docker Compose 运行 web + api"],
        ["RDS", "PostgreSQL 15 / 2C4G / 50G", "内网连接，开启自动备份"],
        ["Redis", "1G 主从", "规则缓存 + 任务队列"],
        ["OBS", "私有桶", "预签名 URL 访问，禁止公开读"],
        ["SWR", "个人版", "镜像仓库"],
        ["域名 / HTTPS", "可选（无域名时用 ECS 公网 IP + 端口演示）", "比赛演示可用 IP"],
        ["环境变量", "DATABASE_URL、REDIS_URL、OBS_AK/SK、MAAS_API_KEY、OCR_AK/SK", "全部通过环境变量注入，禁止写入代码"],
    ],
    widths=[3.0, 7.4, 5.4],
    font_size=8.8,
    cap="部署架构与关键配置",
)

# ================= 四、开发方法与流程 =================
h1("四、开发方法与流程")

h2("4.1 SDD 五阶段流程")
table(
    ["阶段", "输入", "产出", "门禁"],
    [
        ["需求确认", "方案书 V2.0、赛题要求、模板 1", "spec.md（功能清单、验收标准）", "队长 + 指导教师确认"],
        ["技术设计", "spec.md", "design.md（架构、数据模型、API、Skill 契约）", "设计评审通过"],
        ["任务分解", "design.md", "tasks.md / WBS（任务、负责人、工期、依赖）", "任务清单确认"],
        ["实施", "tasks.md", "代码、单测、构建产物、部署脚本", "每日构建通过"],
        ["验收", "验收标准、评测集", "验收记录、评测报告、演示视频", "M4/M5 门禁"],
    ],
    widths=[2.4, 4.6, 6.4, 2.4],
    font_size=8.8,
    cap="SDD 五阶段与门禁",
)

h2("4.2 码道 CodeArts 使用规范")
bullet("每个模块开工前，先在码道工作区输入需求与约束，生成 spec 与接口契约，人工确认后再生成代码。")
bullet("码道生成代码后必须人工评审：检查安全、边界条件、错误处理与测试覆盖，不允许直接上线。")
bullet("所有关键对话、生成记录、构建日志截图留存，作为赛题「想法到应用」的证据。")
bullet("每日至少一次完整提交，提交信息写清楚「做了什么、为什么」。")

h2("4.3 Git 与协作规范")
code_block([
    "分支：main（可演示） / develop（集成） / feature/<模块>-<简述>",
    "提交：feat(模块): 说明 / fix(模块): 说明 / docs: 说明",
    "合并：feature → develop 需至少 1 人评审；develop → main 需每日构建通过",
    "版本：每日 18:30 打 tag（如 v0.3.0-d6）",
])

h2("4.4 每日构建与站会")
para("每天 19:00 站会 15 分钟：昨天完成、今天计划、当前阻塞。每日 18:30 自动构建并部署演示环境；构建失败当天修复，不带病过夜。"
     "每周六晚进行一次小型评审，指导教师参加。")

# ================= 五、项目计划 =================
h1("五、项目计划")

h2("5.1 13 天冲刺总览")
figure(os.path.join(ASSETS, "gantt_13d.png"), "13 天初赛冲刺甘特图（2026-12-03 至 12-15）", width_cm=16.4)

h2("5.2 13 天任务安排")
table(
    ["日期", "工作内容", "负责人", "交付物"],
    [
        ["12-02", "计划书、方案书 V2、规则库 v0.1、模板 1 填写稿", "队长", "计划书、模板 1 填写稿、规则库 Excel"],
        ["12-03", "规则卡片模板定稿；规则 60 条编写启动；后端脚手架；前端脚手架", "队长 / 队员 A / 队员 B", "规则模板、前后端项目可启动"],
        ["12-04", "规则 60 条完成；规则路由表；数据模型；前端登录页", "队长 / 队员 A / 队员 B", "规则库 YAML、数据库迁移"],
        ["12-05", "路由与规则服务；skill 框架；上传页；案例库", "队员 A / 队员 B", "规则路由 API、上传页"],
        ["12-06", "文案判定；检查任务 API；体检单页面；规则评审", "全体", "文案判定跑通、体检单初版"],
        ["12-07", "图像判定（OCR + 标志）；整改包 API；联调", "队员 A / 队员 B", "图像 Skill、整改包 API"],
        ["12-08", "图像判定完善；证据链；体检单联调", "队员 A / 队员 B", "三模态判定可跑"],
        ["12-09", "整改包生成；前端整改包页；检查历史", "队员 A / 队员 B", "整改包页面可导出"],
        ["12-10", "Agent 编排；前后端联调；法规雷达演示页", "队员 A / 队员 B", "主流程本地跑通"],
        ["12-11", "华为云资源开通；镜像构建；单测补齐", "队员 A", "RDS/Redis/OBS 可用"],
        ["12-12", "ECS 部署；HTTPS/安全组；E2E 测试", "队员 A / 队员 B", "公网 Demo 可访问"],
        ["12-13", "20 SKU 评测；性能压测；安全自查；演示视频录制", "全体", "评测报告、演示视频"],
        ["12-14", "模板 1 定稿；方案书更新；PPT 初稿；材料检查", "队长 / 队员 B", "材料齐套"],
        ["12-15", "18:00 前提交作品并截图留档", "队长", "提交成功截图"],
    ],
    widths=[2.0, 8.6, 3.2, 2.2],
    font_size=8.3,
    cap="13 天任务安排",
)

h2("5.3 里程碑")
table(
    ["里程碑", "日期", "名称", "交付标准"],
    [
        ["M0", "2026-12-02", "计划与基线就绪", "方案书 V2.0、开发计划书、规则库 v0.1"],
        ["M1", "2026-12-06", "规则与文案判定跑通", "规则路由 + 文案判定 + 案例检索可演示"],
        ["M2", "2026-12-10", "核心功能本地跑通", "图像/证书判定 + 体检单 + 整改包"],
        ["M3", "2026-12-12", "华为云部署完成", "公网 Demo 可访问，主流程无阻断"],
        ["M4", "2026-12-14", "评测与材料齐套", "20 SKU 评测报告 + 模板 1 + 视频 + PPT"],
        ["M5", "2026-12-15", "初赛提交", "18:00 前提交成功并留档"],
    ],
    widths=[1.8, 2.6, 4.4, 7.0],
    font_size=9,
    cap="里程碑与门禁",
)

h2("5.4 晋级后五周演进")
table(
    ["周", "目标", "交付物"],
    [
        ["W1", "规则库扩展（欧盟 3C 100 条）+ 路由完善", "规则 YAML、路由表、单测"],
        ["W2", "文案语义判定增强（案例 RAG）", "文案 Skill v2、案例库 300 条"],
        ["W3", "图像与证书判定增强", "图像/文档 Skill v2、证书解析器"],
        ["W4", "整改包 + 申诉包 + 20 个真实 SKU 实测", "三份成品包、实测报告"],
        ["W5", "法规雷达、多市场规则包、3 家卖家试用、答辩材料", "法规雷达、试用报告、答辩材料"],
    ],
    widths=[1.6, 8.4, 5.8],
    cap="晋级后五周演进计划（2027.01–02）",
)

# ================= 六、团队组织 =================
h1("六、团队组织")

h2("6.1 角色与职责")
table(
    ["角色", "人员", "职责", "关键交付"],
    [
        ["队长 / 产品与规则", "【姓名】", "需求、规则库、案例库、产品验收、材料总控", "规则库、模板 1、方案书、提交"],
        ["队员 A / 后端与 AI", "【姓名】", "后端、数据库、5 个 Skill、Agent 编排、云部署", "API、Skill、部署脚本"],
        ["队员 B / 前端与测试", "【姓名】", "Web 控制台、体检单、整改包页面、E2E、演示视频", "前端页面、测试用例、视频"],
        ["指导教师", "【姓名】", "规则评审、技术指导、答辩辅导、资源协调", "评审意见、答辩模拟"],
    ],
    widths=[3.6, 2.0, 7.0, 3.2],
    cap="团队角色与职责",
)

h2("6.2 RACI 责任矩阵")
table(
    ["任务", "队长", "队员 A", "队员 B", "指导教师"],
    [
        ["规则库建设", "A/R", "C", "I", "C"],
        ["后端与 AI", "A", "R", "C", "I"],
        ["前端与测试", "A", "C", "R", "I"],
        ["云部署", "A", "R", "C", "I"],
        ["评测", "A", "R", "R", "C"],
        ["参赛材料", "A/R", "C", "C", "I"],
    ],
    widths=[5.0, 2.6, 2.6, 2.6, 2.6],
    font_size=9,
    cap="RACI 责任矩阵（R=负责执行，A=最终责任，C=咨询，I=知会）",
)

h2("6.3 协作机制")
bullet("每日 19:00 站会 15 分钟，微信群同步；每周六 20:00 评审会（指导教师参加）。")
bullet("任务看板与 WBS Excel 同步更新，任务状态每天更新一次。")
bullet("文档统一放在仓库 docs/ 目录；命名规则：模块-文档名-版本。")
bullet("关键决策记录在 docs/decisions.md，避免口头决策丢失。")

# ================= 七、质量保障 =================
h1("七、质量保障")

h2("7.1 测试策略")
table(
    ["层级", "工具", "覆盖范围", "门禁"],
    [
        ["单元测试", "Jest（Node）/ pytest（规则脚本）", "规则路由、判定聚合、报告生成", "关键模块通过"],
        ["集成测试", "Supertest + 测试数据库", "API + 数据库 + Skills", "主流程通过"],
        ["E2E 测试", "Playwright + Edge", "上传 → 体检单 → 整改包", "核心用例通过"],
        ["评测", "20 SKU 金标准", "规则覆盖率、误报率、分模态召回", "指标出报告"],
        ["性能", "autocannon / k6", "单 SKU 时延、批量吞吐", "达标或记录差距"],
        ["安全", "人工检查 + 依赖扫描", "密钥、越权、脱敏", "无高危问题"],
    ],
    widths=[2.6, 4.6, 6.0, 2.6],
    font_size=8.8,
    cap="测试策略",
)

h2("7.2 代码质量门禁")
bullet("每次提交必须通过 ESLint 与 TypeScript 类型检查；不通过不允许合并。")
bullet("关键模块单元测试必须覆盖主路径与异常路径。")
bullet("禁止在代码与日志中输出密钥、手机号、卖家名称等敏感信息。")
bullet("所有 API 必须有错误码与错误信息规范，前端统一处理。")

h2("7.3 评测方法")
para("沿用方案书 9.2 的评测口径：选取 20 个真实 SKU（覆盖 3C 电子配件、含电池、无线三类属性），3 名标注同学按《标注规范 v1》独立标注，"
     "双人交叉复核计算 Kappa（≥0.8）；系统跑批输出结果后生成混淆矩阵，对每个错误归因（规则缺失 / 检测错误 / LLM 误判），修正后回归。"
     "评测集冻结版本 EVAL-2026-12，后续迭代不得修改。")

# ================= 八、资源与环境 =================
h1("八、资源与环境")

h2("8.1 华为云资源与预算")
para("优先使用大赛代金券；以下为按需/包月估算，实际以华为云控制台计费为准。演示期采用最低可用规格，避免包月高配。")
table(
    ["产品", "规格", "数量", "用途", "估算费用"],
    [
        ["ECS", "4C8G / Ubuntu 22.04 / 40G", "1 台", "应用与 Web 部署", "约 300–500 元/月"],
        ["RDS for PostgreSQL", "2C4G / 50G", "1 实例", "规则、商品、检查记录", "约 300–600 元/月"],
        ["Redis", "1G 主从", "1 实例", "缓存与任务队列", "约 100–200 元/月"],
        ["OBS", "按量存储 + 流量", "—", "图片、证书、报告", "约 10–50 元/月"],
        ["SWR", "个人版", "1", "镜像仓库", "免费/低额"],
        ["MaaS / 盘古", "按 token", "—", "文案判定与整改生成", "代金券抵扣"],
        ["OCR", "按次", "—", "图片/证书识别", "按调用量"],
        ["CES", "基础监控", "—", "监控告警", "基础免费"],
    ],
    widths=[3.2, 4.6, 1.8, 4.4, 2.0],
    font_size=8.5,
    cap="华为云资源与预算估算",
)

h2("8.2 开发环境与工具")
table(
    ["类别", "工具", "说明"],
    [
        ["代码开发", "VS Code + 码道 CodeArts 代码智能体", "主力开发环境"],
        ["运行时", "Node.js 20 + pnpm", "前端与后端"],
        ["数据库", "Docker Desktop（本地开发）", "本地 PostgreSQL / Redis"],
        ["版本管理", "Git + Gitee", "代码托管与提交记录"],
        ["接口调试", "Postman / Apifox", "API 联调"],
        ["测试", "Jest、Playwright、autocannon", "单测、E2E、性能"],
        ["演示", "OBS Studio / 剪映", "90 秒演示视频"],
    ],
    widths=[2.6, 7.0, 6.2],
    font_size=8.8,
    cap="开发环境与工具",
)

h2("8.3 账号与权限清单")
bullet("华为云账号与代金券：队员 A 负责申请与保管，指导教师监督。")
bullet("码道 CodeArts 工作区：队长创建，全体成员加入。")
bullet("Gitee 仓库：队员 A 创建，队长管理员权限。")
bullet("OBS / RDS / Redis 凭据：仅队员 A 与队长可见，禁止提交到仓库。")

# ================= 九、风险与应对 =================
h1("九、风险与应对")
table(
    ["编号", "风险", "概率", "影响", "应对措施", "负责人"],
    [
        ["R-01", "13 天工期不足", "高", "高", "范围收敛到欧盟 3C；P2 功能延后；每日站会跟踪", "队长"],
        ["R-02", "规则条款核验工作量大", "中", "高", "先做 60 条草案，优先核验 P0 规则；指导教师评审", "队长"],
        ["R-03", "MaaS / OCR 配额或调用失败", "中", "中", "缓存结果 + 规则兜底；保留人工复核入口", "队员 A"],
        ["R-04", "云资源开通延迟", "中", "中", "12-09 提前申请代金券与资源；使用按需实例", "队员 A"],
        ["R-05", "评测样本获取困难", "中", "高", "公开样本 + 卖家授权双路径；先做 10 个再补 20 个", "队长"],
        ["R-06", "前端演示效果不达标", "低", "中", "优先保证主流程，视觉优化放最后一天", "队员 B"],
        ["R-07", "人员课程冲突", "中", "中", "每日投入下限 4 小时；关键任务双人备份", "全体"],
        ["R-08", "演示环境故障", "低", "高", "本地保留完整演示备份；录屏兜底", "队员 A"],
    ],
    widths=[1.2, 4.6, 1.4, 1.4, 6.2, 1.8],
    font_size=8.3,
    cap="风险登记与应对",
)

# ================= 十、交付物与验收 =================
h1("十、交付物与验收")

h2("10.1 交付物清单")
table(
    ["类别", "交付物", "格式", "负责人", "截止"],
    [
        ["代码", "前端 + 后端 + 5 个 Skill 源码", "Gitee 仓库", "队员 A/B", "12-14"],
        ["部署", "Dockerfile、docker-compose、部署脚本", "仓库 deploy/", "队员 A", "12-12"],
        ["数据", "规则库 60 条、案例库 100 条、评测集", "Excel / YAML / JSON", "队长", "12-07"],
        ["文档", "方案书 V2.0、开发计划书、API 文档、README", "DOCX / PDF / MD", "队长", "12-14"],
        ["验证", "20 SKU 评测报告、性能压测报告", "PDF / XLSX", "队员 A", "12-13"],
        ["演示", "90 秒视频、Demo 公网地址", "MP4 / URL", "队员 B", "12-14"],
        ["参赛", "模板 1、答辩 PPT 初稿", "DOCX / PPTX", "队长", "12-14"],
    ],
    widths=[1.8, 7.0, 3.6, 2.0, 1.4],
    font_size=8.8,
    cap="交付物清单",
)

h2("10.2 验收检查表")
table(
    ["检查项", "验收标准", "结果"],
    [
        ["主流程", "上传 listing → 体检单 → 整改包完整演示", "□ 通过　□ 不通过"],
        ["规则路由", "同一 SKU 路由结果可复现、与规则表一致", "□ 通过　□ 不通过"],
        ["文案判定", "样例问题可检出，evidence 完整", "□ 通过　□ 不通过"],
        ["图像判定", "CE/WEEE/电池标识样例可检出", "□ 通过　□ 不通过"],
        ["整改包", "生成可复制文案与补件清单", "□ 通过　□ 不通过"],
        ["证据链", "检查记录含规则版本、时间戳", "□ 通过　□ 不通过"],
        ["公网访问", "ECS 地址可打开并完成一次检查", "□ 通过　□ 不通过"],
        ["评测", "20 SKU 评测报告完成", "□ 通过　□ 不通过"],
        ["材料", "模板 1、方案书、视频、PPT 齐备", "□ 通过　□ 不通过"],
        ["安全", "无密钥泄漏、无公开 OBS 桶", "□ 通过　□ 不通过"],
    ],
    widths=[3.0, 9.8, 3.0],
    font_size=9,
    cap="MVP 验收检查表",
)

# ================= 附录 =================
h1("附录 A　WBS 任务汇总", page_break=True)
para("完整任务清单见《CrossCheck_开发任务清单_WBS_v1.0.xlsx》，共 62 项任务、48.6 人日（估算）。按 Epic 汇总如下：")
table(
    ["Epic", "任务数", "预估人日", "主要交付"],
    [
        ["E1 项目管理", "5", "2.6", "计划、站会、仓库、提交"],
        ["E2 规则库", "6", "7.5", "规则卡片、60 条规则、路由表、案例库"],
        ["E3 后端", "10", "7.3", "API、数据模型、报告、证据链"],
        ["E4 智能体与 Skills", "9", "8.5", "5 个 Skill、Agent 编排、Prompt"],
        ["E5 前端", "9", "7.6", "上传、体检单、整改包、历史"],
        ["E6 数据与评测", "6", "5.3", "样本、标注、评测、报告"],
        ["E7 部署与运维", "6", "3.2", "云资源、镜像、ECS、监控"],
        ["E8 测试", "5", "3.6", "单测、集成、E2E、压测、安全"],
        ["E9 参赛材料", "6", "3.0", "模板 1、方案书、视频、PPT"],
        ["合计", "62", "48.6", "—"],
    ],
    widths=[4.6, 2.0, 2.4, 6.8],
    font_size=9,
    cap="WBS 按 Epic 汇总",
)

h1("附录 B　关键接口示例")
para("以创建检查为例，请求与响应示例：")
code_block([
    "POST /api/checks",
    "{",
    '  "product": {',
    '    "sku": "WLC-PRO-001", "category": "3C_ACCESSORY",',
    '    "market": "DE", "platform": "amazon",',
    '    "attrs": {"battery": true, "wireless": true, "children": false}',
    "  },",
    '  "listing": {"title": "...", "bullet_points": ["..."], "description": "..."}',
    "}",
    "",
    "200 OK",
    "{",
    '  "check_id": "CHK-20261213-0001",',
    '  "status": "queued",',
    '  "rule_set_version": "EU-3C-2026.12"',
    "}",
])

h1("附录 C　核心数据表字段（节选）")
table(
    ["checks", "findings", "artifacts"],
    [
        ["id (PK)", "id (PK)", "id (PK)"],
        ["tenant_id", "check_id (FK)", "check_id (FK)"],
        ["product_id (FK)", "rule_id", "type（report/fixpack/appeal）"],
        ["rule_set_version", "level（blocker/high/hint）", "storage_url"],
        ["status", "evidence（JSON）", "created_at"],
        ["created_at / finished_at", "confidence", "expires_at"],
        ["—", "need_human_review", "—"],
    ],
    widths=[5.0, 5.4, 5.4],
    font_size=9,
    cap="核心数据表字段（节选）",
)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(16)
cn(p.add_run("说明：本计划书为 V1.0 执行版，任务、排期与资源会随实际进展滚动更新；"
             "所有日期以团队每日站会确认的版本为准。"),
   size=9, color=GREY)

save(OUT, "CrossCheck 软件开发计划书（MVP V1.0）")