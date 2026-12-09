# -*- coding: utf-8 -*-
"""CrossCheck 方案书配图（修订版）"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
import matplotlib.font_manager as fm
import os

FONT = r"C:\Windows\Fonts\msyh.ttc"
fm.fontManager.addfont(FONT)
CN = fm.FontProperties(fname=FONT).get_name()
plt.rcParams["font.family"] = CN
plt.rcParams["axes.unicode_minus"] = False

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

INK = "#1F2933"
BLUE = "#1D5C9E"
GREEN = "#0F766E"
ORANGE = "#C2410C"
PURPLE = "#6D28D9"
RED = "#B91C1C"
AMBER = "#B45309"
GREY = "#64748B"
W = 6.1


def box(ax, x, y, w, h, fc, ec, lw=1.0, r=0.04):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=%s" % r,
                                linewidth=lw, edgecolor=ec, facecolor=fc))


def arrow(ax, p1, p2, color="#94A3B8", lw=1.1, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, color=color, lw=lw,
                                 mutation_scale=9, connectionstyle="arc3,rad=%s" % rad))


def fig_panorama():
    fig, ax = plt.subplots(figsize=(W, 3.9))
    ax.set_xlim(0, W); ax.set_ylim(0, 3.9); ax.axis("off")

    ax.text(0.12, 3.76, "输入三通道", fontsize=6.6, color=GREY, fontweight="bold", va="center")
    ins = [("CSV 批量导入", 0.12), ("浏览器插件", 1.92), ("API / ERP 对接", 3.72)]
    for t, x in ins:
        box(ax, x, 3.38, 1.66, 0.28, "#F2F4F6", GREY, lw=0.9, r=0.14)
        ax.text(x + 0.83, 3.52, t, fontsize=6.2, color=INK, ha="center", va="center")
        arrow(ax, (x + 0.83, 3.36), (x + 0.83, 3.18), color=GREY, lw=0.9)

    stages = [
        ("上架前", ["新品上架体检", "批量 SKU 复检", "供应商资料核验", "包装标签评审"], BLUE, "#E8F0F8"),
        ("上架中", ["审核被拒申诉", "多站点一致性", "直播话术检测", "广告文案合规"], GREEN, "#EAF5F1"),
        ("上架后", ["法规雷达", "竞品下架监控", "客诉召回评估"], ORANGE, "#FDF3E7"),
        ("内部", ["合规 SOP", "新人培训题库", "合规知识库"], PURPLE, "#F5F0F8"),
    ]
    x = 0.12
    w = 1.42
    gap = 0.10
    for name, items, ec, fc in stages:
        box(ax, x, 1.52, w, 1.62, fc, ec, lw=1.1)
        ax.text(x + w / 2, 2.94, name, fontsize=7.2, color=ec, fontweight="bold", ha="center", va="center")
        for i, it in enumerate(items):
            ax.text(x + 0.10, 2.68 - i * 0.28, "· " + it, fontsize=5.9, color=INK, va="center")
        x += w + gap

    # 汇流
    ax.plot([3.05, 3.05], [1.50, 1.30], color=GREY, lw=1.0)
    ax.plot([1.05, 5.05], [1.30, 1.30], color=GREY, lw=1.0)
    for cx in (1.05, 3.05, 5.05):
        arrow(ax, (cx, 1.31), (cx, 1.20), color=GREY, lw=1.0)

    outs = [
        ("体检单", "红黄绿三色\n按下架风险排序", 0.12, "#EAF5F1", GREEN),
        ("整改包", "改好的文案 / 标注图\n修订版说明书要点", 2.12, "#E8F0F8", BLUE),
        ("申诉包", "平台模板信 + 条款引用\n+ 证据清单", 4.12, "#FDF3E7", ORANGE),
    ]
    for name, desc, x, fc, ec in outs:
        box(ax, x, 0.48, 1.86, 0.66, fc, ec, lw=1.0)
        ax.text(x + 0.93, 0.98, name, fontsize=7.0, color=ec, fontweight="bold", ha="center", va="center")
        ax.text(x + 0.93, 0.72, desc, fontsize=5.6, color=INK, ha="center", va="center", linespacing=1.5)

    ax.text(3.05, 0.22, "底座：规则卡片（条款原文 + 出处 + 生效日期 + 判罚案例 + 改法）",
            fontsize=5.9, color=GREY, ha="center")

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    p = os.path.join(OUT, "panorama.png")
    plt.savefig(p, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return p


def fig_pipeline():
    fig, ax = plt.subplots(figsize=(W, 3.9))
    ax.set_xlim(0, W); ax.set_ylim(0, 3.9); ax.axis("off")

    steps = [
        ("①", "规则路由（核心匹配）", "产品类目 × 目标市场 × 平台 → 适用规则集", GREEN),
        ("②", "文案判定", "禁用词规则 + 相似违规案例检索 + LLM 解释", BLUE),
        ("③", "图像判定", "OCR 抽字 + 标志检测 + 字号位置规则", BLUE),
        ("④", "文档判定", "证书解析 + 与 listing 参数一致性比对", BLUE),
        ("⑤", "交付层", "体检单 / 整改包 / 申诉包 / 周报", ORANGE),
    ]
    h = 0.46
    gap = 0.19
    y = 3.60 - h
    for i, (num, name, desc, color) in enumerate(steps):
        fc = "#EAF5F1" if color == GREEN else ("#E8F0F8" if color == BLUE else "#FDF3E7")
        box(ax, 0.18, y, W - 0.30, h, fc, color, lw=1.0)
        ax.text(0.34, y + h / 2, num, fontsize=7.8, color=color, fontweight="bold", va="center", ha="center")
        ax.text(0.56, y + h * 0.66, name, fontsize=7.0, color=color, fontweight="bold", va="center")
        ax.text(0.56, y + h * 0.28, desc, fontsize=6.0, color=INK, va="center")
        if i < len(steps) - 1:
            arrow(ax, (W / 2 - 0.06, y - gap + 0.04), (W / 2 - 0.06, y - 0.015), color=GREY)
        y -= (h + gap)

    ax.text(0.18, 0.16, "判定以规则与检索证据为主，LLM 只负责解释；高风险项走人工复核",
            fontsize=6.0, color=GREY)

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    p = os.path.join(OUT, "pipeline.png")
    plt.savefig(p, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return p


def fig_report():
    fig, ax = plt.subplots(figsize=(W, 4.0))
    ax.set_xlim(0, W); ax.set_ylim(0, 4.0); ax.axis("off")
    box(ax, 0.05, 0.05, W - 0.10, 3.90, "#FFFFFF", "#CBD5E1", lw=1.2, r=0.06)

    ax.text(0.22, 3.72, "无线充电器 Pro（上架欧盟站）", fontsize=8.2, color=INK, fontweight="bold", va="center")
    ax.text(0.22, 3.53, "目标市场：德国 · 平台：Amazon DE · 检查时间：2026-12-01",
            fontsize=5.8, color=GREY, va="center")
    box(ax, 4.45, 3.50, 1.45, 0.30, "#FDECEC", RED, lw=0.9, r=0.10)
    ax.text(5.17, 3.65, "高风险 3 项", fontsize=6.4, color=RED, fontweight="bold", ha="center", va="center")
    ax.plot([0.15, W - 0.15], [3.40, 3.40], color="#E2E8F0", lw=0.8)

    ax.text(0.22, 3.26, "问题清单（按下架风险排序）", fontsize=6.4, color=BLUE, fontweight="bold", va="center")
    items = [
        ("CE 符合性声明缺失", "高", RED),
        ("绝对化用语「最安全」", "高", RED),
        ("欧代（EU REP）信息缺失", "高", RED),
        ("能效标识未标注", "中", AMBER),
        ("电池法规标识不全", "中", AMBER),
        ("包装回收标志缺失", "中", AMBER),
        ("说明书缺目标市场语言", "低", GREEN),
    ]
    for i, (t, lvl, c) in enumerate(items):
        y = 3.02 - i * 0.30
        ax.add_patch(Rectangle((0.20, y - 0.10), 2.95, 0.20, facecolor="#FAFBFC", edgecolor="#EEF1F5", lw=0.6))
        ax.add_patch(plt.Circle((0.30, y), 0.032, color=c))
        ax.text(0.40, y, t, fontsize=5.9, color=INK, va="center")
        ax.text(2.98, y, lvl, fontsize=5.7, color=c, fontweight="bold", va="center", ha="right")

    # 规则卡片
    box(ax, 3.30, 0.55, 2.65, 2.70, "#F7FAFD", "#DCE7F3", lw=0.9, r=0.03)
    ax.text(3.44, 3.10, "规则卡片", fontsize=6.6, color=BLUE, fontweight="bold", va="center")
    card = [
        ("条款原文", "产品投放市场前须附符合性声明，\n并标明欧代名称与联系方式。"),
        ("出处", "欧盟 GPSR / CE 指令（含链接与版本号）"),
        ("判罚案例", "2025 年某 3C 卖家因缺欧代\n被下架 42 个 SKU"),
        ("一句话改法", "主图第 5 张与说明书首页\n补充欧代信息块"),
    ]
    y = 2.86
    for k, v in card:
        ax.text(3.44, y, k, fontsize=5.8, color=GREY, va="center")
        ax.text(3.44, y - 0.14, v, fontsize=5.5, color=INK, va="top", linespacing=1.4)
        y -= 0.62

    btns = [("生成整改包", 0.18, BLUE, "#E8F0F8"), ("生成申诉包", 1.20, ORANGE, "#FDF3E7"),
            ("导出报告", 2.22, GREY, "#F2F4F6")]
    for t, x, ec, fc in btns:
        box(ax, x, 0.72, 0.94, 0.28, fc, ec, lw=0.9, r=0.12)
        ax.text(x + 0.47, 0.86, t, fontsize=5.9, color=ec, ha="center", va="center")

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    p = os.path.join(OUT, "report.png")
    plt.savefig(p, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return p


def fig_road():
    phases = [
        ("阶段一（W1–W2）", 0, 1, BLUE, "60 条规则 + 类目路由"),
        ("阶段二（W3）", 1, 1, GREEN, "图片与证书判定"),
        ("阶段三（W4）", 2, 1, ORANGE, "整改包 / 申诉包 + 实测"),
        ("阶段四（W5 起）", 3, 2, GREY, "法规雷达 · 多市场 · 服务商白标"),
    ]
    fig, ax = plt.subplots(figsize=(W, 2.0))
    for i, (name, start, dur, color, note) in enumerate(phases):
        y = len(phases) - i - 1
        ax.barh(y, dur, left=start, height=0.42, color=color, alpha=0.9, edgecolor="white", linewidth=1.0)
        ax.text(start + dur + 0.06, y + 0.10, note, va="center", fontsize=5.9, color=GREY)
    ax.set_yticks(range(len(phases)))
    ax.set_yticklabels([p[0] for p in phases][::-1], fontsize=6.4)
    ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5])
    ax.set_xticklabels(["W1", "W2", "W3", "W4", "W5+"], fontsize=6.2)
    ax.set_xlim(0, 5.2)
    ax.grid(axis="x", color="#E2E8F0", linewidth=0.7)
    ax.set_axisbelow(True)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.tick_params(axis="x", length=2, colors="#475569")
    ax.tick_params(axis="y", length=0, colors=INK)
    plt.tight_layout(pad=0.2)
    p = os.path.join(OUT, "road.png")
    plt.savefig(p, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return p


if __name__ == "__main__":
    for f in (fig_panorama, fig_pipeline, fig_report, fig_road):
        print(f())
