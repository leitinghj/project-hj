# -*- coding: utf-8 -*-
"""CrossCheck 方案书 V2.0 新增配图：总体架构图、码道开发五环节图"""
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
W = 6.1


def box(ax, x, y, w, h, fc, ec, lw=1.0, r=0.05):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.006,rounding_size=%s" % r,
                                linewidth=lw, edgecolor=ec, facecolor=fc))


def arrow(ax, p1, p2, color="#94A3B8", lw=1.0):
    ax.annotate("", xy=p2, xytext=p1,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=8))


def fig_architecture():
    fig, ax = plt.subplots(figsize=(W, 4.7))
    ax.set_xlim(0, W); ax.set_ylim(0, 4.7); ax.axis("off")

    # 华为云外框
    box(ax, 0.06, 0.10, W - 0.12, 4.50, "#FBFCFE", "#CBD5E1", lw=1.1, r=0.03)
    ax.text(0.16, 4.46, "华为云", fontsize=7.2, color=BLUE, fontweight="bold", va="center")

    # 接入层
    ax.text(0.16, 4.16, "接入层", fontsize=6.2, color=GREY, va="center")
    ins = ["Web 控制台\n（Next.js）", "浏览器插件\n（Manifest V3）", "API / ERP\n（REST）"]
    xs = [0.78, 2.48, 4.18]
    for t, x in zip(ins, xs):
        box(ax, x, 3.92, 1.55, 0.46, "#F2F4F6", GREY, lw=0.9, r=0.08)
        ax.text(x + 0.775, 4.15, t, fontsize=6.0, color=INK, ha="center", va="center", linespacing=1.3)
        arrow(ax, (x + 0.775, 3.90), (x + 0.775, 3.78))

    # 应用层
    ax.text(0.16, 3.58, "应用层", fontsize=6.2, color=GREY, va="center")
    box(ax, 0.78, 3.30, 2.35, 0.50, "#E8F0F8", BLUE, lw=1.0)
    ax.text(1.955, 3.62, "Web 前端 / 报告渲染", fontsize=6.4, color=BLUE, fontweight="bold", ha="center", va="center")
    ax.text(1.955, 3.43, "体检单 · 规则卡片 · 整改包预览", fontsize=5.5, color=INK, ha="center", va="center")
    box(ax, 3.30, 3.30, 2.40, 0.50, "#E8F0F8", BLUE, lw=1.0)
    ax.text(4.50, 3.62, "API 网关 / 任务编排", fontsize=6.4, color=BLUE, fontweight="bold", ha="center", va="center")
    ax.text(4.50, 3.43, "鉴权 · 租户隔离 · 批量任务队列", fontsize=5.5, color=INK, ha="center", va="center")
    arrow(ax, (3.1, 3.28), (3.1, 3.12))

    # AI 编排层
    ax.text(0.16, 2.88, "AI 编排层", fontsize=6.2, color=GREY, va="center")
    box(ax, 0.78, 1.98, 4.98, 1.04, "#F5F0F8", PURPLE, lw=1.1)
    ax.text(0.92, 2.90, "华为云 MaaS（盘古大模型）· 3 个智能体 + 5 个 Skill", fontsize=6.4, color=PURPLE, fontweight="bold", va="center")

    box(ax, 0.92, 2.12, 1.30, 0.62, "#FFFFFF", GREEN, lw=0.9)
    ax.text(1.57, 2.52, "Router Agent", fontsize=5.9, color=GREEN, fontweight="bold", ha="center", va="center")
    ax.text(1.57, 2.32, "规则路由\nskill-rule-route", fontsize=5.1, color=INK, ha="center", va="center", linespacing=1.25)

    box(ax, 2.40, 2.12, 2.55, 0.62, "#FFFFFF", BLUE, lw=0.9)
    ax.text(3.675, 2.52, "Inspector Agent（判定）", fontsize=5.9, color=BLUE, fontweight="bold", ha="center", va="center")
    ax.text(3.675, 2.27, "文案 Skill · 图像 Skill · 文档 Skill", fontsize=5.2, color=INK, ha="center", va="center")

    box(ax, 5.10, 2.12, 0.54, 0.62, "#FFFFFF", ORANGE, lw=0.9)
    ax.text(5.37, 2.52, "Reporter\nAgent", fontsize=5.3, color=ORANGE, fontweight="bold", ha="center", va="center", linespacing=1.2)
    ax.text(5.37, 2.26, "报告 Skill", fontsize=4.9, color=INK, ha="center", va="center")

    arrow(ax, (2.24, 2.43), (2.38, 2.43), color=GREY)
    arrow(ax, (4.97, 2.43), (5.08, 2.43), color=GREY)
    arrow(ax, (3.1, 1.96), (3.1, 1.84))

    # 数据层
    ax.text(0.16, 1.60, "数据层", fontsize=6.2, color=GREY, va="center")
    data = [
        ("RDS for PostgreSQL", "规则库 · 商品 · 检查记录\npgvector 案例向量", 0.78, "#EAF5F1", GREEN),
        ("Redis", "规则集缓存\n检查任务队列", 2.62, "#FDF3E7", ORANGE),
        ("OBS", "商品图 · 证书扫描件\n报告与整改包归档", 4.46, "#E8F0F8", BLUE),
    ]
    for name, desc, x, fc, ec in data:
        box(ax, x, 1.10, 1.60, 0.56, fc, ec, lw=0.9)
        ax.text(x + 0.80, 1.52, name, fontsize=5.9, color=ec, fontweight="bold", ha="center", va="center")
        ax.text(x + 0.80, 1.28, desc, fontsize=4.9, color=INK, ha="center", va="center", linespacing=1.3)

    # 基础设施
    ax.text(0.16, 0.82, "基础设施", fontsize=6.2, color=GREY, va="center")
    infra = [("ECS + SWR", "容器部署"), ("CES", "监控告警"), ("AI 开发者空间", "云端开发"), ("码道 CodeArts", "全流程开发")]
    xs = [0.78, 2.10, 3.42, 4.74]
    for (name, desc), x in zip(infra, xs):
        box(ax, x, 0.34, 1.24, 0.44, "#F2F4F6", GREY, lw=0.8)
        ax.text(x + 0.62, 0.64, name, fontsize=5.3, color=INK, fontweight="bold", ha="center", va="center")
        ax.text(x + 0.62, 0.46, desc, fontsize=4.7, color=GREY, ha="center", va="center")

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    p = os.path.join(OUT, "architecture.png")
    plt.savefig(p, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return p


def fig_devflow():
    fig, ax = plt.subplots(figsize=(W, 2.55))
    ax.set_xlim(0, W); ax.set_ylim(0, 2.55); ax.axis("off")

    steps = [
        ("① 需求理解", "方案书 / 赛题输入\n生成功能清单与接口契约", "spec.md · ER 图\nOpenAPI 契约", BLUE, "#E8F0F8"),
        ("② 代码生成", "按模块生成前后端\n与 5 个 Skill 骨架", "可编译代码\nGit 提交", GREEN, "#EAF5F1"),
        ("③ 项目构建", "生成 Dockerfile /\ncompose / CI 配置", "构建成功日志\n镜像", ORANGE, "#FDF3E7"),
        ("④ 问题修复", "输入报错与测试失败\n定位并生成修复补丁", "修复记录\n回归通过", PURPLE, "#F5F0F8"),
        ("⑤ 部署上线", "生成 ECS 部署脚本\n并执行发布", "公网 Demo URL\n部署脚本", BLUE, "#E8F0F8"),
    ]
    w, gap = 1.10, 0.115
    x = 0.08
    for i, (name, how, out, ec, fc) in enumerate(steps):
        box(ax, x, 0.72, w, 1.55, fc, ec, lw=1.0)
        ax.text(x + w / 2, 2.06, name, fontsize=6.2, color=ec, fontweight="bold", ha="center", va="center")
        ax.text(x + w / 2, 1.55, how, fontsize=4.9, color=INK, ha="center", va="center", linespacing=1.45)
        ax.text(x + w / 2, 0.98, "产出：" + out.replace("\n", " / "), fontsize=4.35, color=GREY, ha="center", va="center", linespacing=1.3)
        if i < len(steps) - 1:
            arrow(ax, (x + w + 0.005, 1.50), (x + w + gap - 0.005, 1.50), color=GREY)
        x += w + gap

    ax.text(0.08, 0.42, "证据留存：码道工作区截图 · 对话记录 · Git 提交历史 · 构建日志 · 部署脚本 · 公网访问录屏",
            fontsize=5.8, color=GREY, va="center")
    ax.text(0.08, 0.20, "原则：每个环节都有可检查的产出，不是「AI 说做完了」，而是「仓库里有东西」。",
            fontsize=5.8, color=BLUE, va="center")

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    p = os.path.join(OUT, "devflow.png")
    plt.savefig(p, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return p


if __name__ == "__main__":
    print(fig_architecture())
    print(fig_devflow())