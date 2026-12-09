# -*- coding: utf-8 -*-
"""填写《【赛题1-模板1】创新赛-作品信息收集表》—— CrossCheck 填写稿"""
import os
import docx
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH

SRC = r"C:\Users\asussf\Downloads\【赛题1-模板1】创新赛-作品信息收集表-学校-队名-队长姓名-手机号 （初赛阶段）.docx"
OUT = r"C:\Users\asussf\Documents\deepseek-harness\default-workspace\crosscheck\【赛题1-模板1】创新赛-作品信息收集表-学校-队名-队长姓名-手机号 （初赛阶段）_CrossCheck填写稿.docx"

YH = "微软雅黑"
PLACEHOLDER = RGBColor(0xB0, 0x00, 0x00)
INK = RGBColor(0x1F, 0x29, 0x33)

d = docx.Document(SRC)
t = d.tables[0]


def style_run(run, size=10.5, bold=False, color=INK):
    run.font.name = YH
    rPr = run._element.get_or_add_rPr()
    rf = rPr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rPr.append(rf)
    rf.set(qn("w:eastAsia"), YH)
    rf.set(qn("w:ascii"), YH)
    rf.set(qn("w:hAnsi"), YH)
    run.font.size = Pt(size)
    run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color


def set_cell(cell, text, size=10.5, bold=False, color=INK):
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    for extra in list(cell.paragraphs[1:]):
        extra._element.getparent().remove(extra._element)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    style_run(run, size, bold, color)


def fill_para(p, text, size=10.5, bold=False, color=INK, indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    p.alignment = align
    p.paragraph_format.line_spacing = 1.4
    p.paragraph_format.space_after = Pt(2)
    if indent:
        p.paragraph_format.first_line_indent = Pt(size * 2)
    run = p.add_run(text)
    style_run(run, size, bold, color)


# ---------- 队伍基础信息 ----------
set_cell(t.rows[1].cells[1], "【请填写：学校全称】", 12, False, PLACEHOLDER)
set_cell(t.rows[2].cells[1], "【请填写：队伍名称】", 12, False, PLACEHOLDER)
set_cell(t.rows[4].cells[1], "【指导教师姓名】", 11, False, PLACEHOLDER)
set_cell(t.rows[4].cells[2], "【队员1姓名】", 11, False, PLACEHOLDER)
set_cell(t.rows[4].cells[3], "【队员2姓名】", 11, False, PLACEHOLDER)
set_cell(t.rows[4].cells[4], "【队员3姓名】", 11, False, PLACEHOLDER)
set_cell(t.rows[5].cells[1], "【请填写：队长手机号】", 12, False, PLACEHOLDER)
set_cell(t.rows[6].cells[1], "【请填写：队长邮箱】", 12, False, PLACEHOLDER)
fill_para(t.rows[7].cells[1].paragraphs[1], "【请在此粘贴 1 张 2M 左右的团队合照】", 10.5, False, PLACEHOLDER, indent=False, align=WD_ALIGN_PARAGRAPH.LEFT)

# ---------- 作品名称与领域 ----------
set_cell(t.rows[10].cells[1], "CrossCheck 跨境电商合规体检平台", 12, True)
set_cell(t.rows[11].cells[1], "行业应用（跨境电商合规）", 12)

# ---------- 作品介绍 ----------
c13 = t.rows[13].cells[1]
ps13 = c13.paragraphs

fill_para(ps13[1], (
    "跨境中小卖家普遍面临「合规知识不缺、执行跟不上」：一个中型卖家 3000 个 SKU 只配 1–2 名合规专员，"
    "一次全量复核要一个月；欧盟 GPSR、电池法规、包装与 EPR 等要求持续加密，人工更新跟不上。"
    "一个爆款链接被下架，损失的是排名、评论与广告权重，恢复通常要 2–4 周，旺季前被下架等于一年白干。"
    "卖家真正缺的不是法规解读，而是「几千个 SKU 里，哪几个现在就要改、怎么改」。"
    "CrossCheck 是面向跨境电商卖家的合规体检平台：支持 CSV 批量导入、浏览器插件与 API 三种输入；"
    "按「类目 × 市场 × 平台 × 属性」路由适用规则；对文案、图片、证书做多模态判定；输出红黄绿三色体检单，"
    "并直接生成可粘贴的整改文案、标注好的图片与可提交的申诉包；法规雷达持续监控法规与平台政策变化，"
    "自动定位受影响 SKU。产品坚持「只提示、不裁定」，每条结论都对应规则卡片的条款原文、出处、生效日期与判罚案例，"
    "可核验、可审计。"
), 10.5)

fill_para(ps13[8], (
    "本项目全程在华为云码道 CodeArts 代码智能体工作区中完成开发，用「想法到应用」的闭环验证华为云 AI 开发工具链的价值。"
    "需求理解：将方案书与赛题要求输入码道，生成功能清单、数据模型与 OpenAPI 接口契约（spec.md），把模糊想法变成可执行规格。"
    "代码生成：按模块生成 Next.js 前端、NestJS 后端与 5 个 Skill 骨架（规则路由、文案判定、图像判定、文档判定、报告生成）及单元测试；"
    "核心模块由码道生成后人工评审，减少重复劳动。"
), 10.5)
fill_para(ps13[9], (
    "项目构建：由码道生成 Dockerfile、docker-compose、Nginx 配置与构建脚本，镜像推送 SWR。"
    "问题修复：把报错与测试失败信息粘贴回码道，由其定位并生成修复补丁，回归通过后提交。"
), 10.5)
fill_para(ps13[10], (
    "部署上线：由码道生成 ECS 部署脚本（含 RDS/Redis/OBS 内网连接配置），在 4C8G ECS 上用 Docker Compose 完成部署，"
    "Web 控制台公网可访问。"
), 10.5)
fill_para(ps13[11], (
    "云服务：RDS for PostgreSQL 存放规则库、商品与检查记录，pgvector 支持判罚案例向量检索；Redis 承担规则缓存与批量任务队列；"
    "OBS 存放商品图、证书扫描件与报告；MaaS/盘古大模型提供文案语义判定与整改文案生成；华为云 OCR 负责图片与证书文字识别；"
    "SWR 管理镜像，CES 监控时延与错误率。所有组件都对应具体瓶颈，不做技术堆砌。"
), 10.5)
fill_para(ps13[12], (
    "初步测算，码道使关键模块开发工时从 14 人日降至 5.5 人日（目标值，答辩时以真实记录校准）；"
    "单 SKU 检查目标时延 <30 秒，500 SKU 批量检查 <10 分钟。"
), 10.5)

# ---------- 技术方案介绍 ----------
c14 = t.rows[14].cells[1]
ps14 = c14.paragraphs

fill_para(ps14[1], (
    "CrossCheck 采用五层架构：接入层（Web 控制台、浏览器插件、API/ERP）；应用层（Next.js 前端 + NestJS API 网关，"
    "负责鉴权、租户隔离与任务编排）；AI 编排层（Router / Inspector / Reporter 三个智能体 + 5 个 Skill，基于华为云 MaaS 盘古大模型）；"
    "数据层（RDS for PostgreSQL + pgvector、Redis、OBS）；基础设施（ECS + SWR + CES + AI 开发者空间）。"
), 10.5)
fill_para(ps14[2], (
    "一次检查的数据流：商品信息进入后，Router Agent 按类目、市场、平台与属性路由出规则集；Inspector Agent 并行调用文案、图像、文档三个 Skill 产出 findings；"
    "Reporter Agent 生成体检单、整改包与申诉包；结果写入 RDS，文件归档 OBS，检查记录带规则版本与时间戳。"
), 10.5)

fill_para(ps14[7], (
    "模块1 规则路由与规则卡片：规则库以 YAML/JSON 存储，每条规则含条款原文、出处、生效日期、判定逻辑、改法模板与案例引用；"
    "路由按「类目×市场×平台×属性」结构化匹配，不依赖大模型，结果确定、可审计、可复现。"
), 10.5)
fill_para(ps14[8], (
    "模块2 多模态判定：文案用规则正则 + 判罚案例向量检索 + LLM 解释；图像用华为云 OCR + 视觉检测识别认证标志、警示语与欧代信息块；"
    "文档解析证书型号、有效期、签发机构并与 listing 参数比对。三路并行执行，置信度低于阈值转人工复核。"
), 10.5)
fill_para(ps14[9], (
    "模块3 整改包与证据链：基于规则卡片约束 LLM 生成可粘贴文案与图片标注建议，输出经 JSON Schema 校验；"
    "每次检查记录规则版本、证据片段与时间戳，形成可用于申诉与审计的证据链。"
), 10.5)

fill_para(ps14[12], (
    "方案最终达到的效果（量化指标）：规则覆盖率 ≥80%（20 个真实 SKU 金标准评测）；误报率 <15%；单 SKU 检查 <30 秒；"
    "一次导入 500 SKU <10 分钟；法规更新到规则上线 <7 天；整改采纳率 ≥50%。"
), 10.5)
fill_para(ps14[13], (
    "注：以上为 2026 年 12 月 13 日首轮评测目标值；截至提交日尚未实测的指标将在答辩材料中如实标注。"
), 9.5, False, RGBColor(0x64, 0x74, 0x8B), indent=False)

# ---------- 作品展示 ----------
c15 = t.rows[15].cells[1]
ps15 = c15.paragraphs
fill_para(ps15[1], "Demo 地址：【待华为云部署后填写】", 10.5, False, PLACEHOLDER, indent=False, align=WD_ALIGN_PARAGRAPH.LEFT)
fill_para(ps15[2], "演示视频：【待录制，90 秒】", 10.5, False, PLACEHOLDER, indent=False, align=WD_ALIGN_PARAGRAPH.LEFT)
fill_para(ps15[3], "开源仓库：【待创建 Gitee 仓库】", 10.5, False, PLACEHOLDER, indent=False, align=WD_ALIGN_PARAGRAPH.LEFT)

def clean_empty(cell):
    """删除未使用的空白段落，避免电子填写稿出现大片空白"""
    for p in list(cell.paragraphs):
        if len(cell.paragraphs) > 1 and not p.text.strip():
            p._element.getparent().remove(p._element)


for _c in (t.rows[7].cells[1], c13, c14, c15):
    clean_empty(_c)

d.core_properties.title = "第十一届华为ICT大赛中国创新赛 作品信息收集表 – CrossCheck 填写稿"
d.save(OUT)
print("SAVED:", OUT)
print("tables:", len(d.tables), "paragraphs:", len(d.paragraphs))