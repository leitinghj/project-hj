# -*- coding: utf-8 -*-
"""CrossCheck 方案书 V2.0 文档构建辅助模块"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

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


def h1(text, page_break=False):
    p = doc.add_paragraph(style="Heading 1")
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.keep_with_next = True
    if page_break:
        p.paragraph_format.page_break_before = True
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


def h3(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.keep_with_next = True
    cn(p.add_run(text), font=CN_HEAD, size=11, bold=True, color=BLUE)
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


def table(headers, rows, widths=None, font_size=9, cap=None):
    _tbl[0] += 1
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
        cn(sp.add_run("表 %d　%s" % (_tbl[0], cap)), size=9, color=GREY)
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


def setup_header_footer(text="CrossCheck · 跨境电商合规体检平台 · 方案书 V2.0"):
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    cn(hp.add_run(text), size=8.5, color=GREY)

    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cn(fp.add_run("第 "), size=9, color=GREY)
    field(fp, " PAGE ")
    cn(fp.add_run(" 页"), size=9, color=GREY)


def save(path, title, author="CrossCheck 团队"):
    doc.core_properties.title = title
    doc.core_properties.author = author
    doc.save(path)
    print("SAVED:", path)
    print("paragraphs:", len(doc.paragraphs), "tables:", len(doc.tables))