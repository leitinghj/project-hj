# -*- coding: utf-8 -*-
"""基于《CrossCheck_欧盟3C规则库_v0.1.xlsx》生成 60 条完整规则卡片文档，并导出 YAML"""
import os
import json
import openpyxl
import yaml
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx_helpers import (
    doc, sec, cn, para, h1, h2, h3, bullet, code_block, table,
    setup_header_footer, save, INK, BLUE, GREY, HEAD_FILL,
)

BASE = os.path.dirname(os.path.abspath(__file__))
XLSX = os.path.join(BASE, "CrossCheck_欧盟3C规则库_v0.2_核验版.xlsx")
OUT = os.path.join(BASE, "CrossCheck_欧盟3C规则卡片库_60条_v0.3.docx")
YAML_OUT = os.path.join(BASE, "CrossCheck_欧盟3C规则库_v0.3.yaml")

setup_header_footer("CrossCheck · 欧盟 3C 规则卡片库（60 条）· v0.3（P0 核验版）")


def read_rules():
    wb = openpyxl.load_workbook(XLSX)
    ws = wb["规则库 v0.2"]
    headers = [ws.cell(row=1, column=j).value for j in range(1, ws.max_column + 1)]
    rules = []
    for r in range(2, ws.max_row + 1):
        row = {}
        for j, h in enumerate(headers, 1):
            row[h] = ws.cell(row=r, column=j).value
        rules.append(row)
    return rules


RULES = read_rules()
assert len(RULES) == 60


def shade_cell(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def cell_text(cell, text, size=8.2, bold=False, color=INK):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run("" if text is None else str(text))
    cn(run, size=size, bold=bold, color=color)


def card_table(rows):
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblPr = t._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    for label, value in rows:
        cells = t.add_row().cells
        cell_text(cells[0], label, 8.2, True, INK)
        shade_cell(cells[0], "F2F4F6")
        cell_text(cells[1], value, 8.2, False, INK)
        cells[0].width = Cm(3.4)
        cells[1].width = Cm(12.4)
    for row in t.rows:
        row.cells[0].width = Cm(3.4)
        row.cells[1].width = Cm(12.4)
    t.columns[0].width = Cm(3.4)
    t.columns[1].width = Cm(12.4)
    # 表后留 4pt 间距
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)
    sp.paragraph_format.line_spacing = 1.0
    return t


# ================= 封面 =================
for _ in range(2):
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("第十一届华为 ICT 大赛中国创新赛 · 赛题一"), size=10.5, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
cn(p.add_run("CrossCheck 欧盟 3C 规则卡片库"), size=26, bold=True, color=BLUE)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("60 条规则卡片（完整模板实例）v0.3（P0 核验版）"), size=17, bold=True, color=INK)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
cn(p.add_run("每条规则一张卡片：条款原文 · 出处 · 生效日期 · 判罚案例 · 判定逻辑 · 一句话改法"), size=10.5, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(34)
cn(p.add_run("数据来源：CrossCheck_欧盟3C规则库_v0.2_核验版.xlsx　|　状态：P0 组 26 条 verified，其余 draft（待核验）"), size=9.5, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("版本：v0.3　|　日期：2026-12-02　|　维护：CrossCheck 团队 · 规则与内容组"), size=9.5, color=GREY)

# ================= 一、使用说明 =================
h1("一、使用说明", page_break=True)
para("本文件把规则库 v0.2 核验版的 60 条规则全部展开为规则卡片，每张卡片都采用统一字段模板。"
     "它既是规则的阅读版（评审、培训、答辩用），也是规则库的录入模板：新增规则时复制一张卡片，按字段填写即可。")
h2("1.1 卡片字段模板")
table(
    ["字段", "是否必填", "填写要求", "示例"],
    [
        ["rule_id", "必填", "唯一标识，格式：市场-主题-序号", "EU-GPSR-001"],
        ["规则名称", "必填", "一句话说明规则约束的问题", "欧盟负责人信息缺失"],
        ["规则组", "必填", "按法规或主题分组", "A. GPSR 通用产品安全"],
        ["法规 / 政策", "必填", "规则依据的法规、指令或平台政策", "GPSR (EU) 2023/988"],
        ["条款号 / 章节", "必填", "条款号或章节；草案阶段可写章节级引用", "第三章 经济运营者义务"],
        ["条款原文（摘要）", "必填", "官方原文摘录或摘要；摘要须标注", "产品须标明欧盟负责人的名称、地址与联系方式"],
        ["出处", "必填", "文件名称 + 链接 + 版本号", "EUR-Lex CELEX:32023R0988（EU 2023/988）"],
        ["生效日期", "必填", "该版本生效时间", "2024-12-13"],
        ["适用市场 / 平台 / 品类", "必填", "路由三要素，可多值", "欧盟 / 全平台 / 3C 电子配件"],
        ["优先级", "必填", "blocker / high / hint", "blocker"],
        ["判定逻辑", "必填", "JSON：字段缺失、关键词正则、图像标志、文档一致性", '{"type":"field_missing","fields":["eu_rep_name"]}'],
        ["一句话改法", "必填", "具体到在哪加、加什么、多大字号", "在包装与说明书补充欧盟负责人信息块"],
        ["关联判罚案例", "必填（可先占位）", "真实案例 ID（脱敏），附来源与日期", "CASE-EU-3C-0001（待补充）"],
        ["状态 / 负责人", "必填", "draft → review → verified → deprecated；负责人姓名", "draft（待核验）/ 待分配"],
    ],
    widths=[3.4, 2.2, 6.8, 5.4],
    font_size=8.3,
    cap="规则卡片字段模板",
)
h2("1.2 状态与版本规则")
table(
    ["状态", "含义", "准入条件", "退出条件"],
    [
        ["draft", "草案", "字段填写完整、有出处链接", "通过双人复核"],
        ["review", "复核中", "双人独立核对条款原文与判定逻辑", "复核通过或退回"],
        ["verified", "已核验", "条款原文、案例、链接全部核验", "法规变更或规则废止"],
        ["deprecated", "已废止", "法规失效或被新规则替代", "归档保留"],
    ],
    widths=[2.4, 3.2, 6.2, 4.0],
    font_size=8.8,
    cap="规则卡片状态流转",
)
para("版本规则：规则集按「市场-品类-年月」发布版本（如 EU-3C-2026.12）；历史检查记录永远按当时的规则版本解释。"
     "质量闸门：无出处不入库、无案例不发布、无标注不评测、变更必走版本。")
h2("1.3 规则库统计")
table(
    ["规则组", "卡片数量", "blocker", "high", "hint"],
    [
        ["A. GPSR 通用产品安全", "7", "4", "3", "0"],
        ["B. CE 标志与符合性", "6", "2", "4", "0"],
        ["C. LVD / EMC / RED", "8", "0", "6", "2"],
        ["D. RoHS 有害物质", "4", "1", "2", "1"],
        ["E. REACH 化学法规", "4", "0", "2", "2"],
        ["F. WEEE 电子废弃物", "4", "1", "2", "1"],
        ["G. 电池法规", "6", "2", "3", "1"],
        ["H. 包装与 EPR", "6", "2", "3", "1"],
        ["I. 能效与生态设计", "4", "1", "2", "1"],
        ["J. 通用充电器", "3", "0", "2", "1"],
        ["K. Amazon 平台规则", "8", "3", "1", "4"],
        ["合计", "60", "16", "30", "14"],
    ],
    widths=[5.4, 2.6, 2.6, 2.6, 2.6],
    font_size=8.8,
    cap="规则库 v0.2 分组与优先级统计",
)

# ================= 二、60 张规则卡片 =================
h1("二、60 张规则卡片", page_break=True)
para("以下按规则组排列，共 60 张卡片。P0 组 26 条已按官方来源核验（verified），其余为 draft（待核验）；条款号、官方原文与案例来源详见《P0 核验报告》。")

GROUP_ORDER = [
    "A. GPSR 通用产品安全", "B. CE 标志与符合性", "C. LVD / EMC / RED", "D. RoHS 有害物质",
    "E. REACH 化学法规", "F. WEEE 电子废弃物", "G. 电池法规", "H. 包装与 EPR",
    "I. 能效与生态设计", "J. 通用充电器", "K. Amazon 平台规则",
]
GROUP_INTRO = {
    "A. GPSR 通用产品安全": "依据 GPSR (EU) 2023/988，覆盖欧盟负责人、制造商信息、安全警示、说明书语言、型号追溯等要求。",
    "B. CE 标志与符合性": "依据 Regulation (EC) No 765/2008 Art.30 + Annex II（CE 标志）与 Decision 768/2008/EC Art.5 + Annex III（DoC）。",
    "C. LVD / EMC / RED": "依据低电压指令 2014/35/EU、电磁兼容指令 2014/30/EU、无线电设备指令 2014/53/EU，覆盖铭牌、安全说明、EMC/RF 信息。",
    "D. RoHS 有害物质": "依据 RoHS 指令 2011/65/EU，覆盖有害物质限值、符合性声明、豁免引用与供应商检测报告。",
    "E. REACH 化学法规": "依据 REACH (EC) 1907/2006，覆盖 SVHC 信息传递、SCIP 通报、安全使用说明与附件 XVII 限制物质。",
    "F. WEEE 电子废弃物": "依据 WEEE 指令 2012/19/EU Art.14(4) + Annex IX，覆盖打叉带轮垃圾桶标志、生产者注册号与回收说明（EN 50419 为优先采用标准）。",
    "G. 电池法规": "依据电池法规 (EU) 2023/1542 Art.13 / Annex VI，覆盖容量、化学体系、分类收集标志、电池护照、碳足迹与安全说明。",
    "H. 包装与 EPR": "覆盖 PPWR (EU) 2025/40 包装标识、德国 LUCID、法国 Triman、意大利包装标签与各国 EPR 注册。",
    "I. 能效与生态设计": "依据能效标签法规 (EU) 2017/1369 与生态设计指令 2009/125/EC，覆盖能效标签、EPREL 注册与功耗信息。",
    "J. 通用充电器": "依据通用充电器指令 (EU) 2022/2380，覆盖 USB-C 接口、充电功率标注与不含充电器销售明示。",
    "K. Amazon 平台规则": "依据 Amazon 商品详情页政策，覆盖标题绝对化用语、主图规范、欧盟负责人展示、认证真实性、语言与电池信息。",
}

count = 0
for group in GROUP_ORDER:
    items = [r for r in RULES if r["规则组"] == group]
    h2(f"{group}（{len(items)} 条）")
    para(GROUP_INTRO.get(group, ""), size=9.5, color=GREY)
    for r in items:
        count += 1
        h3(f"{count:02d}　{r['规则ID']}　{r['规则名称']}")
        card_table([
            ("规则组", r["规则组"]),
            ("法规 / 政策", r["法规/政策"]),
            ("条款号 / 章节", r["条款号/章节"]),
            ("条款原文（摘要）", r["条款原文（摘要）"]),
            ("出处", f"{r['法规/政策']}；链接：{r['出处链接']}；版本：{r['版本']}"),
            ("生效日期", r["生效日期"]),
            ("适用市场 / 平台 / 品类", f"{r['适用市场']} / {r['适用平台']} / {r['适用品类']}"),
            ("优先级", r["优先级"]),
            ("判定逻辑", r["判定逻辑（JSON）"]),
            ("一句话改法", r["一句话改法（fix_template）"]),
            ("关联判罚案例", r["关联判罚案例"] or "待补充"),
            ("状态 / 负责人", f"{r['状态']} / {r['负责人']}"),
            ("备注", r["备注"] or "—"),
        ])

# ================= 三、维护说明 =================
h1("三、使用与维护说明", page_break=True)
h2("3.1 新增规则流程")
bullet("复制一张卡片 → 按字段模板填写 → 录入规则库 Excel / YAML → 双人复核 → 状态改为 verified。")
bullet("每条规则必须有出处链接与至少一条案例或官方说明；没有出处的规则不得进入正式库。")
bullet("规则变更必须发布新版本；历史检查记录按当时的规则版本解释。")
h2("3.2 与系统对接")
para("规则库结构化数据可直接导入判定引擎：detect_logic 为 JSON，引擎按 type 分派到对应检查器；"
     "fix_template 供整改包生成时引用；case_refs 关联判罚案例库。字段说明见《CrossCheck_欧盟3C规则库_v0.2_核验版.xlsx》的「字段说明」Sheet。")
para("本文件与以下材料配套使用：")
bullet("《CrossCheck_欧盟3C规则库_v0.2_核验版.xlsx》：60 条结构化数据（P0 已核验，可直接导入）。")
bullet("《CrossCheck_欧盟3C规则库_v0.2_核验版.yaml》：开发导入版（含核验字段）。")
bullet("《CrossCheck_规则卡片模板与样例.docx》：模板说明与 6 张重点样例卡片。")

p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(16)
cn(p.add_run("说明：本文件为规则卡片库 v0.3（基于 v0.2 核验版）。P0 组 26 条已核验，其余条款摘要与案例仍为草案；正式提交/上线前须按 EUR-Lex 与官方公告逐条核验。"),
   size=9, color=GREY)

save(OUT, "CrossCheck 欧盟 3C 规则卡片库（60 条）v0.3")

# ================= YAML 导出 =================
def priority_of(v):
    return {"blocker": "blocker", "high": "high", "hint": "hint"}.get(v, "hint")


yaml_rules = []
for r in RULES:
    try:
        detect = json.loads(r["判定逻辑（JSON）"])
    except Exception:
        detect = r["判定逻辑（JSON）"]
    yaml_rules.append({
        "rule_id": r["规则ID"],
        "group": r["规则组"],
        "name": r["规则名称"],
        "regulation": r["法规/政策"],
        "clause": r["条款号/章节"],
        "clause_text": r["条款原文（摘要）"],
        "source_url": r["出处链接"],
        "version": r["版本"],
        "effective_from": str(r["生效日期"]),
        "market": r["适用市场"],
        "platform": r["适用平台"],
        "category": r["适用品类"],
        "priority": priority_of(r["优先级"]),
        "detect_logic": detect,
        "fix_template": r["一句话改法（fix_template）"],
        "case_refs": [],
        "status": "draft",
        "owner": r["负责人"],
        "note": r["备注"] or "",
    })
with open(YAML_OUT, "w", encoding="utf-8") as f:
    yaml.safe_dump({"ruleset": "EU-3C-2026.12", "generated_at": "2026-12-02", "rules": yaml_rules},
                   f, allow_unicode=True, sort_keys=False, width=120)
print("SAVED:", YAML_OUT, "rules:", len(yaml_rules))
print("TOTAL CARDS:", count)