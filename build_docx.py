# -*- coding: utf-8 -*-
"""生成《CrossCheck · 跨境电商合规体检平台 方案书》"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
OUT = os.path.join(BASE, "CrossCheck_跨境电商合规体检平台_方案书.docx")

INK = RGBColor(0x1F, 0x29, 0x33)
BLUE = RGBColor(0x1D, 0x5C, 0x9E)
GREY = RGBColor(0x64, 0x74, 0x8B)
LIGHT = "F2F4F6"
HEAD_FILL = "E8F0F8"
CN_BODY = "宋体"
CN_HEAD = "黑体"

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(2.4)
sec.bottom_margin = Cm(2.2)
sec.left_margin = Cm(2.6)
sec.right_margin = Cm(2.6)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(10.5)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), CN_BODY)
normal.paragraph_format.line_spacing = 1.5

for hs, sz in (("Heading 1", 15), ("Heading 2", 12.5)):
    st = doc.styles[hs]
    st.font.name = "Times New Roman"
    st.font.size = Pt(sz)
    st.font.bold = True
    st.font.color.rgb = INK
    st.element.rPr.rFonts.set(qn("w:eastAsia"), CN_HEAD)


def cn(run, font=CN_BODY, size=None, bold=None, color=None):
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rf = rPr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rPr.append(rf)
    rf.set(qn("w:eastAsia"), font)
    rf.set(qn("w:ascii"), "Times New Roman")
    rf.set(qn("w:hAnsi"), "Times New Roman")
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color
    return run


def shade(el, fill):
    if hasattr(el, "_tc"):
        pr = el._tc.find(qn("w:tcPr"))
        if pr is None:
            pr = OxmlElement("w:tcPr")
            el._tc.insert(0, pr)
    else:
        pr = el._p.find(qn("w:pPr"))
        if pr is None:
            pr = OxmlElement("w:pPr")
            el._p.insert(0, pr)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), fill)
    pr.append(shd)


def para(text="", size=10.5, indent=True, space_after=6, space_before=0,
         align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, color=INK, line=1.5):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    pf.line_spacing = line
    if indent:
        pf.first_line_indent = Pt(size * 2)
    if text:
        cn(p.add_run(text), size=size, bold=bold, color=color)
    return p


def h1(text):
    p = doc.add_paragraph(style="Heading 1")
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.keep_with_next = True
    cn(p.add_run(text), font=CN_HEAD, size=15, bold=True, color=BLUE)
    return p


def h2(text):
    p = doc.add_paragraph(style="Heading 2")
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.keep_with_next = True
    cn(p.add_run(text), font=CN_HEAD, size=12.5, bold=True, color=INK)
    return p


def bullet(text, size=10.5):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Pt(24)
    p.paragraph_format.first_line_indent = Pt(-12)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.45
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    cn(p.add_run("· "), size=size, color=BLUE, bold=True)
    cn(p.add_run(text), size=size, color=INK)
    return p


def code_block(lines, size=8.5):
    for i, ln in enumerate(lines):
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Pt(14)
        pf.space_before = Pt(6 if i == 0 else 0)
        pf.space_after = Pt(6 if i == len(lines) - 1 else 0)
        pf.line_spacing = 1.15
        shade(p, LIGHT)
        r = p.add_run(ln if ln else " ")
        r.font.name = "Consolas"
        r.font.size = Pt(size)
        r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)


def caption(text, num=None, kind="表"):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(10)
    label = ("%s %d　%s" % (kind, num, text)) if num else text
    cn(p.add_run(label), size=9, color=GREY)


_fig = [0]


def figure(path, cap=None, width_cm=15.4):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(path, width=Cm(width_cm))
    if cap:
        _fig[0] += 1
        caption(cap, _fig[0], "图")


_tbl = [0]
CAPTIONS = [
    "三笔账：这门生意为什么成立",
    "产品做什么与不做什么",
    "三类用户与各自关心的问题",
    "十二个真实使用场景",
    "四个可扩展维度：对象 · 市场 · 平台 · 品类",
    "按市场扩展：一套引擎，多套规则包",
    "输入三通道",
    "输出三件套：从「问题」到「成品」",
    "规则卡片的结构",
    "规则来源与更新频率",
    "规则库表结构",
    "技术选型与理由",
    "与赛题一硬要求的对应关系",
    "五周排期",
    "团队分工",
    "核心指标与目标值",
    "商业模式与收费方式",
    "合规边界：四条不可越过的线",
    "风险与应对",
    "附录 A：三张规则卡片样例",
    "附录 B：类目 → 规则包路由样例",
    "附录 C：90 秒演示脚本",
]


def table(headers, rows, widths=None, font_size=9, cap=None, cap_num=True):
    _tbl[0] += 1
    if cap is None and _tbl[0] <= len(CAPTIONS):
        cap = CAPTIONS[_tbl[0] - 1]
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False

    tblPr = t._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)

    total = 15.8
    if widths:
        s = float(sum(widths))
        widths = [w * total / s for w in widths]
    else:
        widths = [total / len(headers)] * len(headers)

    hdr = t.rows[0].cells
    trPr = t.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.keep_with_next = True
        cn(p.add_run(h), font=CN_HEAD, size=font_size, bold=True, color=INK)
        shade(hdr[i], HEAD_FILL)

    for row in rows:
        cells = t.add_row().cells
        tr = cells[0]._tc.getparent()
        tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for i, v in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            cn(p.add_run(str(v)), size=font_size, color=INK)

    for r in t.rows:
        for i, w in enumerate(widths):
            r.cells[i].width = Cm(w)
    for i, w in enumerate(widths):
        t.columns[i].width = Cm(w)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(2)
    sp.paragraph_format.line_spacing = 1.0
    if cap:
        sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        sp.paragraph_format.space_before = Pt(4)
        cn(sp.add_run("表 %d　%s" % (_tbl[0], cap) if cap_num else cap), size=9, color=GREY)
    return t


def field(paragraph, instr):
    r = paragraph.add_run()
    fld = OxmlElement("w:fldChar")
    fld.set(qn("w:fldCharType"), "begin")
    r._r.append(fld)
    r2 = paragraph.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    r2._r.append(it)
    r3 = paragraph.add_run()
    f2 = OxmlElement("w:fldChar")
    f2.set(qn("w:fldCharType"), "separate")
    r3._r.append(f2)
    cn(paragraph.add_run("（按 F9 更新）"), size=9, color=GREY)
    r5 = paragraph.add_run()
    f3 = OxmlElement("w:fldChar")
    f3.set(qn("w:fldCharType"), "end")
    r5._r.append(f3)


# 页眉页脚
hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
cn(hp.add_run("CrossCheck · 跨境电商合规体检平台 · 方案书"), size=8.5, color=GREY)

fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(fp.add_run("第 "), size=9, color=GREY)
field(fp, " PAGE ")
cn(fp.add_run(" 页"), size=9, color=GREY)

# ================= 封面 =================
for _ in range(2):
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("面向跨境电商卖家的合规工具"), size=11, color=GREY)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(42)
p.paragraph_format.space_after = Pt(4)
cn(p.add_run("CrossCheck"), font=CN_HEAD, size=32, bold=True, color=BLUE)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(4)
cn(p.add_run("跨境电商合规体检平台"), font=CN_HEAD, size=17, bold=True, color=INK)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(28)
cn(p.add_run("—— 上架前体检 · 上架中申诉 · 上架后雷达"), size=11, color=GREY)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(20)
pPr = p._p.get_or_add_pPr()
bd = OxmlElement("w:pBdr")
bottom = OxmlElement("w:bottom")
bottom.set(qn("w:val"), "single")
bottom.set(qn("w:sz"), "8")
bottom.set(qn("w:color"), "1D5C9E")
bd.append(bottom)
pPr.append(bd)

info = [
    ("产品形态", "Web 控制台 + 浏览器插件 + API；支持批量 SKU 检查"),
    ("目标用户", "跨境电商中小卖家、品牌方合规岗、代运营与货代服务商"),
    ("核心能力", "规则路由 · 文案/图像/文档判定 · 整改包与申诉包生成"),
    ("技术底座", "华为云 RDS / Redis / OSS + 码道 CodeArts + 智能体与 Skills"),
    ("文档版本", "V1.0　|　2026 年"),
]
for k, v in info:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    cn(p.add_run(k + "："), size=10.5, bold=True, color=INK)
    cn(p.add_run(v), size=10.5, color=INK)

# ================= 目录 =================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.page_break_before = True
p.paragraph_format.space_after = Pt(12)
cn(p.add_run("目　　录"), font=CN_HEAD, size=16, bold=True, color=BLUE)

p = doc.add_paragraph()
p.paragraph_format.line_spacing = 1.5
field(p, r' TOC \o "1-2" \h \z \u ')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(10)
cn(p.add_run("提示：在 Word 中全选（Ctrl+A）后按 F9，选择“更新整个目录”，即可生成带页码的目录。"),
   size=9, color=GREY)

# ================= 一、项目概述 =================
_fh = h1("一、项目概述")
_fh.paragraph_format.page_break_before = True

h2("1.1 一句话定位")
para("CrossCheck 是跨境电商的「上架前合规体检 + 整改包生成」平台：把一份商品页、说明书、包装标签，"
     "对着目标市场的法规与平台规则逐条比对，指出「哪一条会害你下架」，并直接给出改好的文案、"
     "标注好的图片和可直接提交的申诉包。")

p = doc.add_paragraph()
p.paragraph_format.left_indent = Pt(18)
p.paragraph_format.space_after = Pt(10)
p.paragraph_format.line_spacing = 1.45
shade(p, "F7FAFD")
cn(p.add_run("核心判断："), size=10.5, bold=True, color=BLUE)
cn(p.add_run("卖家不缺「合规知识」，缺的是「几千个 SKU 里，哪几个现在就要改」。"
             "我们不卖知识，卖的是可以照着改的清单。"), size=10.5, color=INK)

h2("1.2 三笔账：这门生意为什么成立")
para("跨境合规的付费意愿不来自「重要」，而来自「算得清」。卖家心里有三笔账，只要有一笔算不平，就愿意付钱。")
table(
    ["账目", "数字逻辑", "对产品的含义"],
    [
        ["下架账", "一个爆款链接被下架，损失的是排名、评论与广告权重，恢复通常要 2–4 周；旺季前被下架等于一年白干",
         "体检必须是「上架前」的动作，而不是事后补救"],
        ["人力账", "一个中型卖家 3000 个 SKU 只配 1–2 名合规专员，一次全量复核要一个月，法规一变就得重来",
         "产品必须支持批量导入与风险排序，不能只做单条检查"],
        ["法规账", "欧盟 GPSR、电池法规、包装法规、EPR 注册、CE/UKCA/FCC/PSE 等要求持续加密，卖家的认知更新跟不上",
         "规则库必须版本化，并能主动推送「新规影响你哪些 SKU」"],
    ],
    widths=[3.0, 8.2, 4.6],
)

h2("1.3 产品边界")
para("边界决定产品会不会走成「又一个跨境资讯站」。")
table(
    ["我们做", "我们不做"],
    [
        ["对着已公开的法规与平台规则做逐条比对", "不承诺「保证合规」「保证过审」"],
        ["输出可照着改的整改包与申诉包", "不代替实验室检测与认证机构出报告"],
        ["规则卡片带条款原文、出处与生效日期", "不做无出处的「AI 经验判断」"],
        ["提示风险等级，由卖家自行决策", "不做「能不能卖」的裁定"],
    ],
    widths=[7.9, 7.9],
)

# ================= 二、用户与场景 =================
h1("二、用户与场景")

h2("2.1 三类用户")
table(
    ["用户", "规模特征", "最关心的事", "付费方式"],
    [
        ["中小卖家（1–50 人）", "SKU 几百到几千，无专职合规岗", "别被下架、别被投诉", "按 SKU 计费或月订阅"],
        ["品牌方 / 大卖合规岗", "SKU 上万，有 1–3 人合规团队", "批量复核与法规更新跟踪", "年费 + 私有规则库定制"],
        ["代运营 / 货代 / 检测机构", "服务多个卖家", "给客户提供增值服务", "白标授权，按调用量分成"],
    ],
    widths=[3.6, 5.0, 5.0, 4.2],
)

h2("2.2 十二个真实使用场景")
para("把场景按「上架前 / 上架中 / 上架后 / 内部」四段铺开，产品才不是单点工具。")
table(
    ["阶段", "场景", "使用者", "输出"],
    [
        ["上架前", "① 新品上架体检", "运营 / 合规专员", "红黄绿三色体检单"],
        ["", "② 批量 SKU 复检", "合规主管", "按下架风险排序的清单"],
        ["", "③ 供应商资料核验（CE 证书 / FCC ID / 检测报告）", "采购", "证书有效性 + 型号一致性报告"],
        ["", "④ 包装与标签设计评审", "设计 / 工厂", "标注问题 + 修改稿"],
        ["上架中", "⑤ 平台审核被拒 → 原因解析 + 申诉包", "运营", "申诉信 + 证据清单"],
        ["", "⑥ 多站点一致性检查", "运营总监", "6 国站点宣称冲突表"],
        ["", "⑦ 直播 / 短视频话术实时检测", "直播运营", "实时字幕违规提示"],
        ["", "⑧ 广告投放文案合规", "广告投手", "禁用词替换建议"],
        ["上架后", "⑨ 法规雷达（新规生效 → 自动找受影响 SKU）", "合规主管", "受影响清单 + 整改排期"],
        ["", "⑩ 竞品下架监控（同类目被罚案例 → 自查）", "老板", "风险预警周报"],
        ["", "⑪ 客诉文本聚类 → 是否触发召回 / 上报义务", "客服主管", "召回风险评估"],
        ["内部", "⑫ 合规 SOP 与新人培训题库", "HR / 培训", "自动生成的培训材料"],
    ],
    widths=[2.2, 7.0, 3.4, 4.4],
    font_size=8.5,
)

h2("2.3 产品全景")
figure(os.path.join(ASSETS, "panorama.png"), "CrossCheck 产品全景：输入三通道、四段式能力、输出三件套")

h2("2.4 按对象与市场继续扩展")
para("同一套引擎，换「检查对象」和「规则包」，就是一个新市场。这是它比单一工具更有延展性的地方。")
table(
    ["维度", "可扩展的内容"],
    [
        ["检查对象", "标题与五点描述 · A+ 图文 · 主图与场景图 · 视频字幕 · 说明书 · 包装标签 · 成分与参数表 · 警示语 · 认证标志 · 欧代/英代信息 · EPR 注册号 · 能效标签 · 电池与回收标识"],
        ["目标市场", "欧盟 · 英国 · 美国 · 日本 · 东南亚 · 中东（每个市场一套规则包）"],
        ["平台", "Amazon · TikTok Shop · Temu · Shopee · 速卖通 · 独立站"],
        ["品类", "3C 电子 · 玩具 · 化妆品 · 食品接触材料 · 纺织 · 电池与储能 · 医疗器械（美妆/玩具/电池最痛）"],
    ],
    widths=[3.0, 12.8],
)
table(
    ["市场", "规则包要点"],
    [
        ["欧盟", "GPSR 通用产品安全、CE 符合性声明、REACH、RoHS、电池法规、包装法规、EPR 注册、能效标签、欧代信息"],
        ["英国", "UKCA 标识、UK 负责人（UKRP）、英国版产品安全规则"],
        ["美国", "FCC 认证、CPSIA（儿童产品）、加州 Prop 65 警示、州级电池法规"],
        ["日本", "PSE（电气用品安全法）、技适（无线电法）、日文标签与说明书要求"],
        ["东南亚 / 中东", "本地认证与语言要求差异、进口商信息、清真/宗教相关标注"],
    ],
    widths=[3.2, 12.6],
)

# ================= 三、产品设计 =================
h1("三、产品设计")

h2("3.1 输入三通道")
para("工具要进流程，第一件事是「不折腾用户」。三条输入通道覆盖三种使用习惯。")
table(
    ["通道", "适用场景", "实现方式"],
    [
        ["CSV 批量导入", "几百到几千 SKU 的全量复检", "Amazon 等后台可导出商品表；映射字段后一键跑批"],
        ["浏览器插件", "运营在后台编辑 listing 时即时检查", "侧边栏实时提示，点一下就地修改"],
        ["API / ERP 对接", "服务商与品牌方的系统化接入", "REST 接口，返回结构化 JSON 与报告链接"],
    ],
    widths=[3.4, 6.6, 5.8],
)

h2("3.2 输出三件套")
para("这是本产品与原方案（SkyLint）最大的差别：不做「判定者」，做「交付者」。")
table(
    ["产物", "内容", "用户拿它做什么"],
    [
        ["体检单", "红黄绿三色清单，按「下架风险」排序，每条附规则卡片入口", "快速判断「今天必须先改哪几条」"],
        ["整改包", "改好的文案（可直接粘贴）· 标注好的图片（框出缺失标识位置）· 修订版说明书要点", "照着改，不用再查法规"],
        ["申诉包", "平台申诉模板信 + 条款引用 + 证据清单（含检查记录时间戳）", "被拒或被下架时直接提交"],
    ],
    widths=[2.6, 8.6, 4.6],
)

h2("3.3 规则卡片：产品的灵魂")
para("卖家不信「AI 说的」，只信「法规第几条 + 谁被罚过」。所以每条规则都必须是一张可核查的卡片。")
table(
    ["字段", "内容要求", "作用"],
    [
        ["条款原文", "法规或平台政策的原文摘录（不改写）", "可信度来源"],
        ["出处", "文件名称 + 条款号 + 链接 + 版本号", "可核验"],
        ["生效日期", "该版本生效与失效时间", "避免用过时规则判人"],
        ["判罚案例", "真实的被拒/下架/处罚案例（脱敏）", "说服力最强的一栏"],
        ["判定逻辑", "机器如何判断（关键词、标志、字段缺失…）", "可复现、可审计"],
        ["一句话改法", "具体到「在哪加、加什么、多大字号」", "直接可执行"],
    ],
    widths=[2.8, 9.0, 4.0],
)

h2("3.4 体检单长什么样")
figure(os.path.join(ASSETS, "report.png"), "体检单线框图：左侧风险清单，右侧规则卡片，底部三个动作按钮")

h2("3.5 法规雷达与证据链")
para("法规雷达把「一次性检查」变成「持续订阅」：监听法规与平台政策更新，自动匹配受影响 SKU，"
     "推送「本周有 3 条新规影响你 47 个 SKU」，并给出整改排期建议。")
para("证据链则是把工具变成资产：每次检查都生成带时间戳、规则版本号与检查人的报告，"
     "可用于平台申诉、保险理赔、海关问询与内部审计。")

h2("3.6 一次检查留下什么")
para("每次检查都会落一条结构化记录，既是给卖家看的报告，也是给平台和监管看的证据。记录不随规则更新而改写，"
     "始终按「当时的规则版本」解释——这是它能被当作证据的前提。")
code_block([
    "{",
    '  "check_id": "CHK-20261201-00417",',
    '  "sku": "WLC-PRO-001", "market": "DE", "platform": "amazon",',
    '  "rule_set_version": "EU-3C-2026.11",',
    '  "findings": [',
    '    {"rule": "EU-GPSR-001", "level": "blocker", "evidence": "主图与说明书均未检出欧代信息"},',
    '    {"rule": "EU-CLAIM-014", "level": "blocker", "evidence": "标题含绝对化用语「最安全」"}',
    "  ],",
    '  "artifacts": ["fix_pack.pdf", "appeal_pack.docx"],',
    '  "checked_by": "user_8821", "checked_at": "2026-12-01T10:22:31+08:00"',
    "}",
])

# ================= 四、核心机制 =================
h1("四、核心机制")

h2("4.1 五步流水线")
figure(os.path.join(ASSETS, "pipeline.png"), "五步判定流水线：规则路由是核心匹配环节")

h2("4.2 规则路由：整个系统最关键的一步")
para("同一件商品，在德国卖和在沙特卖，适用的规则集完全不同；同一个「充电器」，在 3C 类目和玩具类目下要求也不同。"
     "规则路由做不准，后面全是噪音。")
code_block([
    "输入：产品类目(category) × 目标市场(market) × 平台(platform) × 是否含电池/无线/儿童属性",
    "输出：规则集 rules[]，每条带 priority（一票否决 / 高风险 / 提示）",
    "",
    "路由表（示例）：",
    "  3C 电子 × 欧盟 × Amazon → {CE, GPSR, RoHS, REACH, WEEE, 电池法规, 能效, 欧代}",
    "  玩具   × 欧盟 × Amazon → {CE-Toy, EN71, GPSR, REACH, 儿童警示语}",
    "  化妆品 × 美国 × Amazon → {FDA, Prop65, 成分标注}",
])

h2("4.3 三类判定")
bullet("文案判定：禁用词与绝对化用语用规则命中；语义类问题（夸大功效、医疗宣称）用相似违规案例的向量检索 + LLM 解释。")
bullet("图像判定：OCR 抽取图中文字，检测认证标志是否存在、警示语位置与字号是否达标、欧代信息块是否出现。")
bullet("文档判定：解析证书（型号、有效期、签发机构、标准号），与 listing 参数做一致性比对，"
       "抓出「证书型号与在售型号不符」这类最容易被平台判定为伪造的问题。")

h2("4.4 从判定到最小整改")
para("判定的终点不是「有问题」，而是「改这一处就够」。整改包按「改动量最小」排序："
     "能改一句文案就不改图，能补一张图就不改包装，能补文档就不改产品。这与编译器报错后的自动修复是同一套思路。")

# ================= 五、规则库 =================
h1("五、规则库建设")
para("这个产品的成败不在前端，在规则库。规则库不是「一堆关键词」，而是「可版本化、可溯源、可审计的判断依据」。")

h2("5.1 来源与更新频率")
table(
    ["来源", "内容", "更新频率", "可信性"],
    [
        ["平台政策中心", "禁售品类、宣称规范、认证要求、审核指南", "月", "官方"],
        ["欧盟 EUR-Lex 与各国官方公报", "GPSR、电池法规、包装法规、EPR、能效", "季", "官方"],
        ["美国 CPSC / FCC 公告", "召回信息、认证要求", "季", "官方"],
        ["公开处罚与被下架案例", "真实判罚（最有说服力的素材）", "月", "媒体/平台公告"],
        ["卖家社区与论坛", "高频踩坑点、审核被拒原因", "周", "二手但及时"],
    ],
    widths=[4.0, 6.2, 2.6, 3.0],
)

h2("5.2 规则库结构")
table(
    ["字段", "类型", "说明"],
    [
        ["rule_id", "string", "唯一标识，如 EU-GPSR-001"],
        ["market / platform / category", "enum", "路由三要素（支持多值）"],
        ["priority", "enum", "blocker（一票否决）/ high / hint"],
        ["clause_text", "text", "条款原文"],
        ["source_url / version / effective_from", "string / date", "溯源与版本"],
        ["detect_logic", "json", "判定逻辑（关键词、正则、标志检测、字段比对）"],
        ["fix_template", "text", "一句话改法模板"],
        ["case_refs", "array", "关联判罚案例 ID"],
    ],
    widths=[4.6, 3.2, 8.0],
    font_size=8.5,
)

h2("5.3 质量闸门与更新机制")
para("三条硬规则：① 没有出处链接的规则不入库；② 每条规则必须有至少一条真实案例或官方说明支撑；"
     "③ 规则变更必须走版本，历史检查记录永远按当时的规则版本解释。")
para("更新机制：法规雷达每周扫描一次源站 → 生成「候选变更」→ 人工确认 → 发布新版本 → 自动重算受影响 SKU 的风险等级。")

# ================= 六、技术方案 =================
h1("六、技术方案")
para("这是一个内容与规则驱动的产品，技术复杂度不高，但要求「准」与「可解释」。选型原则：能不引入的组件就不引入。")

h2("6.1 架构与选型")
table(
    ["层次", "选型", "理由"],
    [
        ["前端", "Next.js + 移动端优先；报告用模板渲染", "首屏快、分享卡片易做"],
        ["浏览器插件", "Manifest V3 + 轻量 SDK", "运营在后台编辑页即时检测"],
        ["后端", "NestJS 或 FastAPI", "接口简单，团队熟悉度优先"],
        ["数据库", "PostgreSQL + pgvector", "结构化规则与案例向量检索同库"],
        ["缓存", "Redis", "规则集缓存、检查任务队列"],
        ["对象存储", "OBS / OSS", "商品图、证书扫描件、报告归档"],
        ["智能体", "3 个子智能体 + 4 个 Skill（路由 / 文案 / 图像 / 报告）", "对应赛题一的「智能体 + Skills」要求"],
        ["部署", "Docker + ECS（可选 CCE）", "无 GPU 依赖，4C8G 可跑通"],
    ],
    widths=[3.0, 6.8, 6.0],
)

h2("6.2 与赛题一硬要求的对应")
table(
    ["赛题一要求", "本项目的落实", "可验证证据"],
    [
        ["使用码道 CodeArts 开发", "规则解析器、判定器、报告生成器、单元测试全部在码道内完成", "码道工作区截图与提交记录"],
        ["基于已有智能体与 Skills", "3 个子智能体协作；自定义 4 个 Skill 并打包", "Skill 清单与调用链截图"],
        ["关联 RDS / Redis", "RDS 存规则/商品/检查记录；Redis 存规则缓存与任务队列", "云服务实例与数据模型文档"],
        ["作品在华为云部署", "Docker 镜像 + ECS/CCE，Web 端公网可访问", "访问地址与部署文件"],
        ["入围后开源", "从第一天按开源结构组织仓库", "仓库地址与提交历史"],
    ],
    widths=[4.2, 6.6, 5.0],
)

# ================= 七、实施路线 =================
h1("七、实施路线")

h2("7.1 四阶段")
figure(os.path.join(ASSETS, "road.png"), "四阶段实施路线：先把规则与路由做准，再做交付物")

h2("7.2 五周排期")
table(
    ["周", "目标", "交付物"],
    [
        ["W1", "规则库 v1（欧盟 + 3C 电子，60 条）+ 类目路由表", "规则 YAML + 路由表 + 单测"],
        ["W2", "文案检查跑通（禁用词 + 案例检索 + 解释）", "输入 listing 输出问题清单"],
        ["W3", "图片与证书检查（标志检测、欧代信息、证书有效期）", "图像判定模块 + 证书解析器"],
        ["W4", "整改包 + 申诉包生成 + 20 个真实 SKU 实测", "三份成品包 + 实测报告"],
        ["W5", "材料收口、找 3 个卖家试用、录视频", "方案书、视频、PPT、开源仓库"],
    ],
    widths=[1.8, 8.0, 6.0],
)

h2("7.3 团队分工")
table(
    ["角色", "职责", "关键交付"],
    [
        ["规则与内容", "规则库搭建、条款摘录、案例搜集、改法模板", "规则库 v1、规则卡片"],
        ["算法与后端", "类目路由、文案/图像判定、报告生成", "判定引擎、API"],
        ["前端与产品", "体检单、整改包、插件、演示视频", "可用产品与答辩材料"],
    ],
    widths=[3.2, 7.2, 5.4],
)

# ================= 八、指标 =================
h1("八、指标与验证")
table(
    ["指标", "定义", "目标值"],
    [
        ["规则覆盖率", "20 个真实 SKU 上，系统检出问题数 / 人工标注问题数", "≥ 80%"],
        ["误报率", "系统报出的问题中，经人工复核不成立的比例", "< 15%"],
        ["整改采纳率", "卖家实际采用建议的比例", "≥ 50%"],
        ["单 SKU 检查时长", "从提交到出体检单", "< 30 秒"],
        ["法规更新到规则上线", "源站变更 → 新版本发布", "< 7 天"],
        ["批量吞吐", "一次导入 500 SKU 的完成时间", "< 10 分钟"],
    ],
    widths=[3.4, 8.6, 3.8],
)
para("验证方式：第二周就找 3 个真实卖家，用他们最近的 20 个 SKU 免费跑一遍，记录「查出多少问题、"
     "其中多少是他们不知道的、改完是否通过了平台审核」。这三个数字比任何技术指标都有说服力。")

# ================= 九、商业模式 =================
h1("九、商业模式")
table(
    ["对象", "收费方式", "价值点"],
    [
        ["中小卖家", "按 SKU 计费（0.5–2 元/SKU）或店铺月订阅", "少被下架一次就回本"],
        ["品牌方 / 大卖", "年费 + 私有规则库定制", "批量复核与法规更新跟踪"],
        ["代运营 / 货代 / 检测机构", "白标授权，按调用量分成", "给客户提供增值服务"],
        ["检测认证机构", "导流分成", "检查出需实测的项目，直接对接实验室"],
    ],
    widths=[4.0, 6.4, 5.4],
)
para("护城河不在模型，而在三样别人懒得做的东西：规则卡片的可溯源程度、真实判罚案例的积累、"
     "以及「法规变更 → 规则上线 → 受影响 SKU 清单」这条流水线的速度。")

# ================= 十、合规边界 =================
h1("十、合规边界")
para("这是一个「说错话要负责」的行业，边界必须写在产品设计里，而不是写在免责声明里。")
table(
    ["边界", "具体要求"],
    [
        ["只做提示，不做裁定", "输出统一使用「风险提示」「建议修改」，不出现「保证合规」「保证过审」"],
        ["只对已公开规则负责", "每条判断必须能追到公开条款；平台未公开的审核标准明确标注「无公开依据」"],
        ["不代替检测与认证", "涉及需实测的项目（如安规、EMC），只提示「需送检」，不做结论"],
        ["数据最小化", "不存储卖家的商品原图与客户数据超过必要期限；证书扫描件加密存储并支持一键删除"],
    ],
    widths=[3.6, 12.2],
)

# ================= 十一、风险 =================
h1("十一、风险与应对")
table(
    ["风险", "影响", "应对"],
    [
        ["法规更新滞后", "结论过时，误导卖家", "法规雷达 + 版本号 + 报告中标注「规则截至日期」"],
        ["LLM 判定不稳", "误报导致用户不信任", "判定以规则与检索证据为主，LLM 只做解释；高风险项人工复核"],
        ["平台规则不透明", "无法覆盖全部审核标准", "只承诺对公开规则负责，未知部分明示"],
        ["冷启动无客户", "没人用就没数据", "先免费给 3–5 个卖家跑，用「查出多少他们不知道的问题」换口碑"],
        ["被大厂/平台方复制", "流量被截胡", "深挖「判罚案例库」与「改法模板」这两个重人力、难复制的角落"],
    ],
    widths=[3.4, 5.2, 7.2],
)

# ================= 附录 =================
_fh = h1("附录 A　三张规则卡片样例")
para("以下三张卡片可直接作为规则库的写作范式：条款原文不改写、出处可点击、改法具体到动作。")
table(
    ["字段", "卡片 1（欧盟 · 3C）", "卡片 2（欧盟 · 玩具）", "卡片 3（美国 · 化妆品）"],
    [
        ["条款原文", "产品投放市场前须附符合性声明，并标明欧代名称与联系方式",
         "玩具须标注适用年龄与「不适合 36 个月以下儿童」等警示",
         "化妆品须标注成分表；含特定成分时须提供加州 Prop 65 警示"],
        ["出处", "GPSR / CE 相关指令（附链接与版本）", "玩具安全指令 + EN71 系列",
         "FDA 化妆品标签要求 / Prop 65 清单"],
        ["判罚案例", "2025 年某 3C 卖家因缺欧代被下架 42 个 SKU", "某玩具卖家因缺年龄警示被整店审核",
         "某美妆卖家因未标 Prop 65 被加州消费者起诉"],
        ["判定逻辑", "主图与 A+ 中检索欧代字段 + 说明书首页检索", "检测图中年龄标识与警示语位置",
         "OCR 抽取成分表，比对 Prop 65 物质清单"],
        ["一句话改法", "主图第 5 张与说明书首页补充欧代信息块", "包装正面左下角加年龄标识与警示图标",
         "详情页末屏加 Prop 65 警示框并同步包装"],
    ],
    widths=[2.4, 4.6, 4.4, 4.4],
    font_size=8.5,
)

h1("附录 B　类目 → 规则包路由样例")
table(
    ["产品类目", "关键属性", "欧盟规则包", "美国规则包"],
    [
        ["3C 电子配件", "含电池 / 无线", "CE、GPSR、RoHS、REACH、电池法规、WEEE、能效、欧代",
         "FCC、Prop 65、州级电池法"],
        ["儿童玩具", "12 岁以下", "CE-Toy、EN71、GPSR、REACH、年龄警示", "CPSIA、ASTM F963、Prop 65"],
        ["美妆个护", "接触皮肤", "CPNP 通报、成分标注、GPSR", "FDA、Prop 65、成分标注"],
        ["食品接触材料", "接触食品", "EU 10/2011、符合性声明", "FDA 食品接触物质"],
        ["纺织服装", "贴身穿着", "REACH 附录 XVII、纤维成分标注、护理标签", "FTC 纤维标签、Prop 65"],
    ],
    widths=[3.0, 2.6, 6.0, 4.2],
    font_size=8.5,
)

_fh = h1("附录 C　90 秒演示脚本")
_fh.paragraph_format.page_break_before = True
table(
    ["时间", "画面", "讲述要点"],
    [
        ["0—10s", "上传一个无线充电器的 listing", "一个准备上欧盟站的充电器"],
        ["10—25s", "体检单弹出，3 条红色", "命中 3 条高风险：缺 CE 声明、用了「最安全」、缺欧代信息"],
        ["25—40s", "点开第一条，展示规则卡片", "这不是我说的，是 GPSR 第几条；这家卖家去年因此被下架 42 个 SKU"],
        ["40—60s", "点「生成整改包」", "改好的文案、标注好的主图、说明书要补的页面，一键导出"],
        ["60—75s", "切换到「美国站」", "同一产品换市场，规则包自动切换"],
        ["75—90s", "法规雷达页", "下周有新规生效，影响你 47 个 SKU，已排好整改顺序"],
    ],
    widths=[2.2, 6.2, 7.4],
)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(16)
cn(p.add_run("说明：本文档为产品方案初稿，文中法规名称与判罚案例为示意，正式上线前须按第五章流程完成规则核验与案例脱敏。"),
   size=9, color=GREY)

doc.core_properties.title = "CrossCheck 跨境电商合规体检平台 方案书"
doc.core_properties.author = "CrossCheck 团队"

doc.save(OUT)
print("SAVED:", OUT)
print("paragraphs:", len(doc.paragraphs), "tables:", len(doc.tables))
