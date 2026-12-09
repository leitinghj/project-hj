# -*- coding: utf-8 -*-
"""生成《CrossCheck 软件开发计划书》13 天冲刺甘特图"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.dates as mdates
from datetime import date, timedelta
import os

FONT = r"C:\Windows\Fonts\msyh.ttc"
fm.fontManager.addfont(FONT)
CN = fm.FontProperties(fname=FONT).get_name()
plt.rcParams["font.family"] = CN
plt.rcParams["axes.unicode_minus"] = False

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

BLUE = "#1D5C9E"
GREEN = "#0F766E"
ORANGE = "#C2410C"
PURPLE = "#6D28D9"
GREY = "#64748B"

tasks = [
    ("规则库与路由（60 条）", date(2026, 12, 3), date(2026, 12, 5), BLUE, "队长"),
    ("文案判定 + 案例检索", date(2026, 12, 5), date(2026, 12, 7), GREEN, "队员 A"),
    ("图像与证书判定", date(2026, 12, 7), date(2026, 12, 9), GREEN, "队员 A"),
    ("整改包 + 体检单前端", date(2026, 12, 9), date(2026, 12, 11), ORANGE, "队员 B"),
    ("华为云部署与联调", date(2026, 12, 11), date(2026, 12, 13), PURPLE, "队员 A"),
    ("20 SKU 评测与修复", date(2026, 12, 13), date(2026, 12, 14), GREY, "全体"),
    ("材料收口（模板/视频/PPT）", date(2026, 12, 14), date(2026, 12, 15), BLUE, "队长"),
]

fig, ax = plt.subplots(figsize=(7.2, 3.4))
for i, (name, start, end, color, owner) in enumerate(tasks):
    y = len(tasks) - i - 1
    ax.barh(y, (end - start).days, left=start, height=0.55, color=color, alpha=0.88, edgecolor="white", linewidth=1.0)
    ax.text(end + timedelta(hours=6), y, owner, va="center", fontsize=7, color=GREY)

ax.set_yticks(range(len(tasks)))
ax.set_yticklabels([t[0] for t in tasks][::-1], fontsize=8)
ax.xaxis.set_major_locator(mdates.DayLocator(interval=1))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d"))
ax.set_xlim(date(2026, 12, 2), date(2026, 12, 16))
ax.grid(axis="x", color="#E2E8F0", linewidth=0.7)
ax.set_axisbelow(True)
for s in ["top", "right", "left"]:
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#CBD5E1")
ax.tick_params(axis="x", length=2, colors="#475569", labelsize=7)
ax.tick_params(axis="y", length=0, colors="#1F2933")
plt.tight_layout(pad=0.25)
p = os.path.join(OUT, "gantt_13d.png")
plt.savefig(p, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
plt.close(fig)
print(p)