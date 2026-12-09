# -*- coding: utf-8 -*-
"""生成《CrossCheck 欧盟 3C 规则卡片模板与样例》"""
import os
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_helpers import (
    doc, sec, cn, para, h1, h2, h3, bullet, code_block, figure, table,
    setup_header_footer, save, INK, BLUE, GREY, LIGHT,
)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "CrossCheck_规则卡片模板与样例.docx")

setup_header_footer("CrossCheck · 欧盟 3C 规则卡片模板与样例 · v0.1")

# 标题页（简版）
for _ in range(2):
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("第十一届华为 ICT 大赛中国创新赛 · 赛题一"), size=10.5, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
cn(p.add_run("CrossCheck 欧盟 3C 规则卡片"), size=24, bold=True, color=BLUE)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("模板与样例（v0.1）"), size=18, bold=True, color=INK)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(8)
cn(p.add_run("配套《CrossCheck 欧盟 3C 规则库 v0.1》（60 条）使用"), size=11, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(30)
cn(p.add_run("版本：v0.1　|　日期：2026-12-02　|　状态：draft（待核验）"), size=10, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("CrossCheck 团队 · 规则与内容组"), size=10, color=GREY)

# ================= 一、规则卡片模板 =================
h1("一、规则卡片模板", page_break=True)
para("规则卡片是规则库的最小单元，也是判定、整改与申诉的共同依据。每条规则都必须是一张可核查的卡片："
     "条款原文不改写、出处可点击、判定逻辑可复现、改法具体到动作。下表为卡片字段模板与填写要求。")
table(
    ["字段", "是否必填", "填写要求", "示例"],
    [
        ["rule_id", "必填", "唯一标识，格式：市场-主题-序号", "EU-GPSR-001"],
        ["规则名称", "必填", "一句话说明规则约束的问题", "欧盟负责人信息缺失"],
        ["法规 / 政策", "必填", "规则依据的法规、指令或平台政策", "GPSR (EU) 2023/988"],
        ["条款号 / 章节", "必填", "对应条款号或章节；草案阶段可写章节级引用，核验后补精确条款号", "第三章 经济运营者义务"],
        ["条款原文", "必填", "官方原文摘录（不改写）；摘要须标注「摘要」", "产品须标明欧盟负责人的名称、地址与联系方式"],
        ["出处", "必填", "文件名称 + 条款号 + 官方链接 + 版本号", "EUR-Lex CELEX:32023R0988（EU 2023/988）"],
        ["生效日期", "必填", "该版本生效与失效时间", "2024-12-13"],
        ["适用市场 / 平台 / 品类", "必填", "路由三要素，可多值", "欧盟 / 全平台 / 3C 电子配件"],
        ["优先级", "必填", "blocker（一票否决）/ high（高风险）/ hint（提示）", "blocker"],
        ["判罚案例", "必填（可先占位）", "真实被拒 / 下架 / 处罚案例（脱敏），附来源与日期", "CASE-EU-3C-0001（待补充）"],
        ["判定逻辑", "必填", "JSON：字段缺失、关键词正则、图像标志检测、文档一致性等", '{"type":"field_missing","fields":["eu_rep_name"]}'],
        ["一句话改法", "必填", "具体到「在哪加、加什么、多大字号」", "在包装与说明书补充欧盟负责人信息块"],
        ["状态 / 负责人", "必填", "draft → review → verified → deprecated；负责人姓名", "draft（待核验）/ 待分配"],
    ],
    widths=[3.6, 2.2, 7.0, 5.0],
    font_size=8.5,
    cap="规则卡片字段模板",
)

# ================= 二、六张完整样例卡片 =================
h1("二、六张完整样例卡片", page_break=True)
para("以下六张卡片覆盖 GPSR、CE、WEEE、电池、包装 EPR 与 Amazon 平台规则六个主题，可直接作为规则库写作范式。"
     "卡片内容为草案，条款号与案例须在正式提交前按官方来源核验。")

cards = [
    ("卡片 1：EU-GPSR-001 欧盟负责人信息缺失", [
        ("规则 ID", "EU-GPSR-001"),
        ("规则名称", "欧盟负责人信息缺失"),
        ("适用市场 / 平台 / 品类", "欧盟 / 全平台 / 3C 电子配件"),
        ("优先级", "blocker（一票否决）"),
        ("条款原文（摘要）", "投放欧盟市场的产品，须在产品或包装、随附文件上标明欧盟负责人的名称、地址与联系方式。"),
        ("出处", "GPSR (EU) 2023/988，第三章 经济运营者义务；EUR-Lex：https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0988；版本 EU 2023/988"),
        ("生效日期", "2024-12-13"),
        ("判罚案例", "CASE-EU-3C-0001（待补充：某 3C 卖家因缺欧代被下架，公开报道待核验）"),
        ("判定逻辑", '{"type":"field_missing","fields":["eu_rep_name","eu_rep_address","eu_rep_contact"],"scope":["listing","packaging","manual"]}'),
        ("一句话改法", "在 listing、包装与说明书补充欧盟负责人信息块（名称 + 地址 + 邮箱/电话），并与后台信息保持一致"),
        ("状态 / 负责人", "draft（待核验）/ 待分配"),
    ]),
    ("卡片 2：EU-CE-002 CE 标志尺寸小于 5mm", [
        ("规则 ID", "EU-CE-002"),
        ("规则名称", "CE 标志尺寸小于 5mm"),
        ("适用市场 / 平台 / 品类", "欧盟 / 全平台 / 3C 电子配件"),
        ("优先级", "high（高风险）"),
        ("条款原文（摘要）", "CE 标志各字母高度须不小于 5mm；小件产品可例外但须清晰可辨。"),
        ("出处", "CE 标志规则 Decision 768/2008/EC 附件 II；EUR-Lex：https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32008D0768；版本 Decision 768/2008/EC"),
        ("生效日期", "按适用指令"),
        ("判罚案例", "CASE-EU-3C-0002（待补充）"),
        ("判定逻辑", '{"type":"image_logo_size","target":"ce_mark","min_height_mm":5,"scope":["product","packaging"]}'),
        ("一句话改法", "放大 CE 标志至字母高度 ≥5mm；小件产品在包装上标注并保持清晰"),
        ("状态 / 负责人", "draft（待核验）/ 待分配"),
    ]),
    ("卡片 3：EU-WEEE-001 打叉带轮垃圾桶标志缺失", [
        ("规则 ID", "EU-WEEE-001"),
        ("规则名称", "打叉带轮垃圾桶标志缺失"),
        ("适用市场 / 平台 / 品类", "欧盟 / 全平台 / 3C 电子配件"),
        ("优先级", "blocker（一票否决）"),
        ("条款原文（摘要）", "电子电气设备须标注打叉带轮垃圾桶标志，提示不得作为未分类生活垃圾处理。"),
        ("出处", "WEEE 指令 2012/19/EU 附件 IV；EUR-Lex：https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012L0019；版本 2012/19/EU"),
        ("生效日期", "2014-02-14"),
        ("判罚案例", "CASE-EU-3C-0003（待补充）"),
        ("判定逻辑", '{"type":"image_logo","target":"weee_crossed_out_bin","required":true,"scope":["product","packaging","manual"]}'),
        ("一句话改法", "在产品/包装/说明书加贴打叉带轮垃圾桶标志，确保清晰可见"),
        ("状态 / 负责人", "draft（待核验）/ 待分配"),
    ]),
    ("卡片 4：EU-BAT-002 电池化学符号缺失", [
        ("规则 ID", "EU-BAT-002"),
        ("规则名称", "电池化学符号缺失"),
        ("适用市场 / 平台 / 品类", "欧盟 / 全平台 / 3C 电子配件（含电池）"),
        ("优先级", "blocker（一票否决）"),
        ("条款原文（摘要）", "电池须标注化学体系符号（如 Li-ion、LiFePO4、NiMH 等）。"),
        ("出处", "电池法规 (EU) 2023/1542 第 13 条；EUR-Lex：https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R1542；版本 (EU) 2023/1542"),
        ("生效日期", "2024-02-18（分阶段实施）"),
        ("判罚案例", "CASE-EU-3C-0004（待补充）"),
        ("判定逻辑", '{"type":"image_logo","target":"battery_chemistry_symbol","required":true,"scope":["battery_label","packaging"]}'),
        ("一句话改法", "在电池标签与包装加注化学体系符号（Li-ion 等），与实际体系一致"),
        ("状态 / 负责人", "draft（待核验）/ 待分配"),
    ]),
    ("卡片 5：EU-PKG-002 德国 LUCID/VerpackG 注册号缺失", [
        ("规则 ID", "EU-PKG-002"),
        ("规则名称", "德国 LUCID/VerpackG 注册号缺失"),
        ("适用市场 / 平台 / 品类", "德国 / 全平台 / 3C 电子配件"),
        ("优先级", "blocker（一票否决）"),
        ("条款原文（摘要）", "向德国市场销售带包装商品的生产者须在 LUCID 包装登记处注册并申报包装数量。"),
        ("出处", "德国包装法 VerpackG / LUCID（https://lucid.verpackungsregister.org/）；版本 VerpackG；生效日期 2022-07-01"),
        ("生效日期", "2022-07-01"),
        ("判罚案例", "CASE-DE-PKG-0001（待补充）"),
        ("判定逻辑", '{"type":"field_missing","fields":["lucid_registration_no"],"scope":["supplier_docs","listing"]}'),
        ("一句话改法", "在 LUCID 完成注册并取得注册号；确认包装数量申报与回收合同"),
        ("状态 / 负责人", "draft（待核验）/ 待分配"),
    ]),
    ("卡片 6：AMZ-EU-001 标题含绝对化用语", [
        ("规则 ID", "AMZ-EU-001"),
        ("规则名称", "标题含绝对化用语"),
        ("适用市场 / 平台 / 品类", "欧盟 / Amazon / 3C 电子配件"),
        ("优先级", "blocker（一票否决）"),
        ("条款原文（摘要）", "商品标题与五点描述不得使用 best、safest、100%、perfect 等绝对化或误导性表述。"),
        ("出处", "Amazon 商品详情页政策（Seller Central 政策中心，持续更新）；版本：以平台最新政策为准"),
        ("生效日期", "持续更新"),
        ("判罚案例", "CASE-AMZ-0001（待补充：标题绝对化用语导致 listing 被抑制）"),
        ("判定逻辑", '{"type":"keyword_regex","patterns":["best\\\\b","safest","100%","perfect","No.1","第一","最安全","最畅销"],"scope":["title","bullet_points","description"]}'),
        ("一句话改法", "替换绝对化用语为可验证描述（如「通过 CE 认证」「支持 15W 快充」）"),
        ("状态 / 负责人", "draft（待核验）/ 待分配"),
    ]),
]
for title, rows in cards:
    h2(title)
    table(["字段", "内容"], rows, widths=[3.6, 12.2], font_size=8.8, cap=None)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ================= 三、规则库使用规范 =================
h1("三、规则库使用规范与质量闸门", page_break=True)
para("规则库不是「一堆关键词」，而是「可版本化、可溯源、可审计的判断依据」。以下规范适用于全部 60 条规则的维护与使用。")
h3("1. 四条质量闸门")
bullet("无出处链接不入库：每条规则必须有可点击的官方来源链接与版本号。")
bullet("无案例不发布：每条规则至少关联一条真实案例或官方说明（可先占位，但发布前必须补齐）。")
bullet("无标注不评测：评测集必须经过 3 人独立标注与双人交叉复核，Kappa ≥ 0.8。")
bullet("变更必走版本：规则变更必须发布新版本，历史检查记录永远按当时的规则版本解释。")
h3("2. 状态流转")
table(
    ["状态", "含义", "准入条件", "退出条件"],
    [
        ["draft", "草案", "完成字段填写与出处链接", "通过双人复核"],
        ["review", "复核中", "双人独立核对条款原文与判定逻辑", "复核通过或退回"],
        ["verified", "已核验", "条款原文、案例、链接全部核验", "法规变更或规则废止"],
        ["deprecated", "已废止", "法规失效或被新规则替代", "归档保留"],
    ],
    widths=[2.4, 3.2, 6.2, 4.0],
    font_size=9,
    cap="规则状态流转",
)
h3("3. 与判定引擎的接口")
para("判定引擎按规则卡片的 detect_logic 执行判定，输出统一结构：rule_id、level、evidence、confidence、checked_at。"
     "其中 evidence 必须是可核验的片段（条款号、图片区域坐标或字段差异），不允许为空。")
code_block([
    "{",
    '  "rule_id": "EU-GPSR-001",',
    '  "level": "blocker",',
    '  "evidence": {"type": "field_missing", "field": "eu_rep_name", "found_in": ["listing", "manual"]},',
    '  "confidence": 0.94,',
    '  "checked_at": "2026-12-13T10:00:00+08:00"',
    "}",
])
h3("4. 更新机制")
para("法规雷达每周扫描一次官方源站（EUR-Lex、各国官方公报、平台政策中心）→ 生成「候选变更」→ 规则负责人人工确认 → "
     "发布新版本（如 EU-3C-2026.12 → EU-3C-2027.01）→ 自动重算受影响 SKU 的风险等级并推送整改排期。")

# ================= 四、规则库统计 =================
h1("四、规则库 v0.1 统计", page_break=True)
para("规则库 v0.1 共 60 条，覆盖 11 个规则组，其中 blocker 级 16 条、high 级 30 条、hint 级 14 条（详见 Excel 统计页）。"
     "初赛阶段以欧盟 3C 电子配件为第一优先场景，后续按市场与品类复制。")
table(
    ["规则组", "数量", "主要依据", "初赛优先级"],
    [
        ["A. GPSR 通用产品安全", "7", "GPSR (EU) 2023/988", "P0"],
        ["B. CE 标志与符合性", "6", "Decision 768/2008/EC 及各产品指令", "P0"],
        ["C. LVD / EMC / RED", "8", "2014/35/EU、2014/30/EU、2014/53/EU", "P1"],
        ["D. RoHS 有害物质", "4", "2011/65/EU", "P1"],
        ["E. REACH 化学法规", "4", "(EC) 1907/2006", "P1"],
        ["F. WEEE 电子废弃物", "4", "2012/19/EU", "P0"],
        ["G. 电池法规", "6", "(EU) 2023/1542", "P0"],
        ["H. 包装与 EPR", "6", "PPWR (EU) 2025/40、各国 EPR", "P0"],
        ["I. 能效与生态设计", "4", "(EU) 2017/1369、2009/125/EC", "P2"],
        ["J. 通用充电器", "3", "(EU) 2022/2380", "P2"],
        ["K. Amazon 平台规则", "8", "Amazon 商品详情页政策", "P0"],
    ],
    widths=[5.4, 2.2, 6.4, 2.0],
    font_size=9,
    cap="规则库 v0.1 分组统计",
)
para("说明：本文件与《CrossCheck_欧盟3C规则库_v0.1.xlsx》配套使用。Excel 为结构化数据（可直接导入规则库），"
     "本文件为规则卡片模板与样例（用于评审展示与规则评审）。所有法规摘要与案例均为草案，正式提交前须按官方来源逐条核验。",
     size=9.5, color=GREY)

save(OUT, "CrossCheck 欧盟 3C 规则卡片模板与样例 v0.1")