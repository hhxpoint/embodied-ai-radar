#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图表生成 · embodied-ai-radar

为仓库主页与每日笔记生成高质量图表（PNG + SVG）。所有图表数据来自仓库内
结构化文件 charts/data.json，禁止手写编造数字——每天自动化更新数据时同步改这里。

用法:
    python make_charts.py            # 生成全部图表到 assets/charts/
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parent
CHART_DIR = ROOT / "assets" / "charts"
DATA = ROOT / "charts" / "data.json"

# 中文字体
for fp in ["C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/simhei.ttf"]:
    if Path(fp).exists():
        font_manager.fontManager.addfont(fp)
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

# 配色（深色主题友好，浅色背景出图）
INK = "#1a2332"
BLUE = "#2563eb"
TEAL = "#0d9488"
ORANGE = "#ea580c"
PURPLE = "#7c3aed"
PINK = "#db2777"
GREY = "#94a3b8"
GRID = "#e2e8f0"
BG = "#ffffff"


def style(ax):
    ax.set_facecolor(BG)
    ax.grid(axis="y", color=GRID, linewidth=0.8, alpha=0.7)
    ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(colors=INK, labelsize=10)


def save(fig, name):
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(CHART_DIR / name, dpi=170, bbox_inches="tight", facecolor=BG)
    fig.savefig(CHART_DIR / name.replace(".png", ".svg"), bbox_inches="tight", facecolor=BG)
    plt.close(fig)
    print("  ✓", name)


def chart_domain_distribution(d):
    """子领域笔记数分布（横向条形）。"""
    items = d["domain_distribution"]
    names = [x["name"] for x in items][::-1]
    vals = [x["count"] for x in items][::-1]
    fig, ax = plt.subplots(figsize=(9, 5.2))
    bars = ax.barh(names, vals, color=[BLUE, TEAL, PURPLE, ORANGE, PINK, GREY][: len(vals)])
    for b, v in zip(bars, vals):
        ax.text(v + 0.05, b.get_y() + b.get_height() / 2, str(v), va="center", color=INK, fontsize=11, fontweight="bold")
    ax.set_xlabel("笔记篇数", color=INK)
    ax.set_title("已收录笔记 · 按子领域分布", color=INK, fontsize=15, fontweight="bold", loc="left", pad=14)
    style(ax)
    ax.grid(axis="x", color=GRID, linewidth=0.8, alpha=0.7)
    ax.grid(axis="y", visible=False)
    save(fig, "01_domain_distribution.png")


def chart_success_compare(d):
    """本期论文关键成功率对照（分组柱状）。"""
    items = d["success_compare"]
    labels = [x["label"] for x in items]
    base = [x["baseline"] for x in items]
    ours = [x["method"] for x in items]
    x = range(len(labels))
    fig, ax = plt.subplots(figsize=(9.5, 5))
    b1 = ax.bar([i - 0.19 for i in x], base, 0.38, label="基线", color=GREY)
    b2 = ax.bar([i + 0.19 for i in x], ours, 0.38, label="本文方法", color=BLUE)
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, f"{b.get_height():.1f}", ha="center", color=INK, fontsize=9)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel("成功率 (%)", color=INK)
    ax.set_ylim(0, 105)
    ax.legend(frameon=False, loc="upper left")
    ax.set_title("本期论文关键成功率 · 方法 vs 基线（注意基准口径不同）", color=INK, fontsize=14, fontweight="bold", loc="left", pad=14)
    style(ax)
    save(fig, "02_success_compare.png")


def chart_timeline(d):
    """具身智能范式演进时间线（散点 + 标注）。"""
    items = d["timeline"]
    fig, ax = plt.subplots(figsize=(10, 4.6))
    colors = [BLUE, TEAL, PURPLE, ORANGE, PINK]
    for i, it in enumerate(items):
        ax.scatter(it["year"], it["y"], s=340, color=colors[i % len(colors)], zorder=3, alpha=0.9)
        ax.annotate(it["label"], (it["year"], it["y"]), xytext=(0, 20), textcoords="offset points", ha="center", color=INK, fontsize=10, fontweight="bold")
    ax.set_xlim(min(i["year"] for i in items) - 0.6, max(i["year"] for i in items) + 0.6)
    ax.set_ylim(-0.6, 1.2)
    ax.set_yticks([])
    ax.axhline(0, color=GREY, linewidth=2, zorder=1)
    ax.set_xlabel("年份", color=INK)
    ax.set_title("具身智能范式演进 · 从端到端控制到分层智能体", color=INK, fontsize=14, fontweight="bold", loc="left", pad=14)
    style(ax)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=False)
    save(fig, "03_paradigm_timeline.png")


def chart_radar(d):
    """本期工作维度雷达图（跨工作对比）。"""
    import numpy as np
    items = d["radar"]
    dims = items["dims"]
    n = len(dims)
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
    angles += angles[:1]
    fig, ax = plt.subplots(figsize=(7.2, 6.4), subplot_kw=dict(polar=True))
    palette = [BLUE, ORANGE, TEAL]
    for idx, series in enumerate(items["series"]):
        vals = series["values"] + series["values"][:1]
        ax.plot(angles, vals, linewidth=2, color=palette[idx % len(palette)], label=series["name"])
        ax.fill(angles, vals, alpha=0.12, color=palette[idx % len(palette)])
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(dims, fontsize=10, color=INK)
    ax.set_ylim(0, 5)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=8, color=GREY)
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1), frameon=False, fontsize=9)
    ax.set_title("本期代表工作 · 多维能力对照", color=INK, fontsize=14, fontweight="bold", pad=22)
    save(fig, "04_capability_radar.png")


def main():
    if not DATA.exists():
        print("缺少 charts/data.json，跳过图表生成")
        return
    d = json.loads(DATA.read_text(encoding="utf-8"))
    print("生成图表:")
    for key, fn in [
        ("domain_distribution", chart_domain_distribution),
        ("success_compare", chart_success_compare),
        ("timeline", chart_timeline),
        ("radar", chart_radar),
    ]:
        if key in d:
            fn(d)


if __name__ == "__main__":
    main()
