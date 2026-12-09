# -*- coding: utf-8 -*-
"""CrossCheck 方案书 V3.0 配图：AI 功能全景图、AI 用户旅程图"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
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
GREY = "#64748B"
W = 6.4


def box(ax, x, y, w, h, fc, ec, lw=1.0, r=0.06):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.006,rounding_size=%s" % r,
                                linewidth=lw, edgecolor=ec, facecolor=fc))


def fig_feature_map():
    fig, ax = plt.subplots(figsize=(W, 4.9))
    ax.set_xlim(0, W); ax.set_ylim(0, 4.9); ax.axis("off")

    # 入口层
    ax.text(0.10, 4.70, "入口层：3 分钟上手，不改变工作习惯", fontsize=6.4, color=GREY, fontweight="bold", va="center")
    ins = ["Web 控制台\n上传即检", "浏览器插件\n后台侧边栏", "微信小程序\n拍照/扫码", "API / ERP\n系统集成"]
    for i, t in enumerate(ins):
        box(ax, 0.10 + i * 1.57, 4.28, 1.45, 0.32, "#F2F4F6", GREY, lw=0.8)
        ax.text(0.10 + i * 1.57 + 0.725, 4.44, t, fontsize=5.1, color=INK, ha="center", va="center", linespacing=1.2)

    # 核心层
    ax.text(0.10, 4.05, "核心层：合规体检闭环（MVP 必做）", fontsize=6.4, color=GREEN, fontweight="bold", va="center")
    cores = [("规则路由", "类目×市场×平台×属性"), ("多模态判定", "文案 / 图像 / 证书"), ("体检单", "红黄绿风险排序"), ("证据链", "版本 + 时间戳 + 证据")]
    for i, (t, d) in enumerate(cores):
        box(ax, 0.10 + i * 1.57, 3.58, 1.45, 0.38, "#EAF5F1", GREEN, lw=0.9)
        ax.text(0.10 + i * 1.57 + 0.725, 3.84, t, fontsize=5.9, color=GREEN, fontweight="bold", ha="center", va="center")
        ax.text(0.10 + i * 1.57 + 0.725, 3.68, d, fontsize=4.7, color=INK, ha="center", va="center")

    # AI 增值层 2x4
    ax.text(0.10, 3.36, "AI 增值层：把「发现问题」升级为「解决问题」", fontsize=6.4, color=PURPLE, fontweight="bold", va="center")
    ais = [
        ("AI 合规 Copilot", "对话问答 · 引用条款 · 懂你的店铺"),
        ("AI 整改工作室", "文案 / 图片 / 说明书 / 多语言"),
        ("AI 申诉助手", "拒审解析 · 申诉信 · 证据包"),
        ("AI 证书管家", "解析 · 到期提醒 · 型号一致"),
        ("AI 法规雷达", "新规解读 · 影响 SKU · 整改排期"),
        ("AI 选品合规预检", "市场准入 · 认证清单 · 风险等级"),
        ("AI 多语言本地化", "翻译 + 本地合规改写"),
        ("AI 客服合规助手", "话术检查 · 客诉归类 · 召回预警"),
    ]
    for i, (t, d) in enumerate(ais):
        col = i % 4
        row = i // 4
        x = 0.10 + col * 1.57
        y = 2.62 - row * 0.62
        box(ax, x, y, 1.45, 0.52, "#F5F0F8", PURPLE, lw=0.9)
        ax.text(x + 0.725, y + 0.40, t, fontsize=5.6, color=PURPLE, fontweight="bold", ha="center", va="center")
        ax.text(x + 0.725, y + 0.21, d, fontsize=4.5, color=INK, ha="center", va="center")

    # 协作层
    ax.text(0.10, 1.72, "协作层：团队落地与持续运营", fontsize=6.4, color=ORANGE, fontweight="bold", va="center")
    coll = [("任务分派", "整改到人到天"), ("整改进度", "看板跟踪"), ("SOP / 培训", "模板与题库"), ("服务商市场", "检测机构对接")]
    for i, (t, d) in enumerate(coll):
        box(ax, 0.10 + i * 1.57, 1.28, 1.45, 0.36, "#FDF3E7", ORANGE, lw=0.9)
        ax.text(0.10 + i * 1.57 + 0.725, 1.52, t, fontsize=5.7, color=ORANGE, fontweight="bold", ha="center", va="center")
        ax.text(0.10 + i * 1.57 + 0.725, 1.37, d, fontsize=4.6, color=INK, ha="center", va="center")

    # 数据底座
    box(ax, 0.10, 0.55, 6.12, 0.50, "#E8F0F8", BLUE, lw=1.0)
    ax.text(3.16, 0.89, "数据底座：规则库 60+ 条 · 判罚案例库 · 店铺档案 · 评测集 · 法规变更库", fontsize=5.7, color=BLUE, fontweight="bold", ha="center", va="center")
    ax.text(3.16, 0.70, "华为云：MaaS 盘古大模型 · OCR · RDS for PostgreSQL / pgvector · Redis · OBS", fontsize=5.2, color=INK, ha="center", va="center")

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    p = os.path.join(OUT, "feature_map.png")
    plt.savefig(p, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return p


def fig_ai_journey():
    fig, ax = plt.subplots(figsize=(W, 2.15))
    ax.set_xlim(0, W); ax.set_ylim(0, 2.15); ax.axis("off")

    steps = [
        ("① 发现", "多模态体检\n插件/截图/批量", BLUE, "#E8F0F8"),
        ("② 解释", "规则卡片 + Copilot\n人话解释，可追问", PURPLE, "#F5F0F8"),
        ("③ 整改", "AI 整改工作室\n文案/图片/说明书", GREEN, "#EAF5F1"),
        ("④ 申诉", "AI 申诉助手\n原因解析 + 申诉信", ORANGE, "#FDF3E7"),
        ("⑤ 预防", "AI 法规雷达\n新规预警 + 合规日历", BLUE, "#E8F0F8"),
        ("⑥ 复盘", "团队工作台\n任务/数据/培训", GREY, "#F2F4F6"),
    ]
    w, gap = 0.98, 0.09
    x = 0.10
    for i, (name, desc, ec, fc) in enumerate(steps):
        box(ax, x, 0.72, w, 1.10, fc, ec, lw=1.0)
        ax.text(x + w / 2, 1.62, name, fontsize=6.6, color=ec, fontweight="bold", ha="center", va="center")
        ax.text(x + w / 2, 1.17, desc, fontsize=4.9, color=INK, ha="center", va="center", linespacing=1.4)
        if i < len(steps) - 1:
            ax.annotate("", xy=(x + w + gap - 0.005, 1.27), xytext=(x + w + 0.005, 1.27),
                        arrowprops=dict(arrowstyle="-|>", color="#94A3B8", lw=1.0, mutation_scale=8))
        x += w + gap

    ax.text(0.10, 0.40, "每个环节都有 AI 参与，但每一步都可人工确认——AI 提效，人做决策。",
            fontsize=5.8, color=GREY, va="center")
    ax.text(0.10, 0.20, "数据飞轮：每次整改与申诉的结果回流案例库，让下一次判定更准、建议更可执行。",
            fontsize=5.8, color=BLUE, va="center")

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    p = os.path.join(OUT, "ai_journey.png")
    plt.savefig(p, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return p


if __name__ == "__main__":
    print(fig_feature_map())
    print(fig_ai_journey())