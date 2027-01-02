#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图表生成 · embodied-ai-radar

为仓库主页与每日笔记生成高质量图表（PNG + SVG）。所有图表数据来自仓库内
结构化文件 charts/data.json，禁止手写编造数字——每天自动化更新数据时同步改这里。

用法:
    python make_charts.py                                  # 生成全部图表到 assets/charts/
    python make_charts.py --archive 2026-12-18-slug        # 生成后复制到 notes/<slug>/assets/charts/ 永久归档

归档机制：assets/charts/ 始终反映「最新一期」，而每篇笔记用自己目录下的快照，
避免覆盖 data.json 后历史笔记的图表内容漂移（2026-12-18 进化）。
"""
import argparse
import json
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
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
    # 配色循环取色（2026-12-25 改进）：原先硬切片 8 色，第 9 个条目会因颜色数不足报错；改为模循环
    domain_palette = [BLUE, TEAL, PURPLE, ORANGE, PINK, GREY, "#0891b2", "#b45309", "#4d7c0f", "#9f1239"]
    bars = ax.barh(names, vals, color=[domain_palette[i % len(domain_palette)] for i in range(len(vals))])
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
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylabel("成功率 (%)", color=INK)
    ax.set_ylim(0, 108)
    # 图例置于坐标轴上方，避免与 98.8% 等接近 100 的数据标签重叠（2026-12-23 修复）
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, fontsize=9)
    ax.set_title(d.get("success_compare_title", "本期论文关键成功率 · 方法 vs 基线（注意基准口径不同）"),
                 color=INK, fontsize=13.5, fontweight="bold", loc="left", pad=30)
    style(ax)
    # 标签/口径说明放到图底脚注，避免数据与 x 轴文字相互覆盖（2026-12-21 修复）
    # 口径说明从 data.json 读取，避免写死上一期内容（2026-12-22 修复：脚注曾残留 WAMology 字样）
    note = d.get("success_compare_note", "每组均为同一任务/协议内的比较；跨组基准不同，不可横向比较绝对值。")
    # 长脚注自动折行并按行数下压底边距（2026-12-25 改进）：原先单行 fig.text 在脚注超过
    # 约 80 个汉字时会溢出图外被截断；改为 textwrap 折行 + 动态 rect，短脚注行为不变。
    import textwrap
    wrapped = textwrap.fill(note, width=76)
    fig.text(0.01, 0.012, wrapped, color=INK, fontsize=8.3, linespacing=1.4)
    nlines = wrapped.count("\n") + 1
    fig.tight_layout(rect=(0, 0.04 + 0.042 * nlines, 1, 0.96))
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
    ax.set_title(d.get("timeline_title", "具身智能范式演进 · 从端到端控制到分层智能体"),
                 color=INK, fontsize=14, fontweight="bold", loc="left", pad=14)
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
    # 支持 >3 个系列：Palette 扩为 6 色（2026-12-18 进化，本期 4 篇工作）
    palette = [BLUE, ORANGE, TEAL, PURPLE, PINK, GREY]
    for idx, series in enumerate(items["series"]):
        vals = series["values"] + series["values"][:1]
        ax.plot(angles, vals, linewidth=2, color=palette[idx % len(palette)], label=series["name"])
        ax.fill(angles, vals, alpha=0.12, color=palette[idx % len(palette)])
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(dims, fontsize=10, color=INK)
    # 维度名外移，避免 5 分顶点处的折线与文字相撞（2026-12-31 进化）；
    # 再给 5 分顶点留出径向余量，避免满分折线压住右端维度名（2027-01-01 进化）
    ax.tick_params(axis="x", pad=18)
    ax.set_ylim(0, 5.6)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=8, color=GREY)
    # 六个系列时右上图例会与长标题碰撞（2026-12-27 进化）：图例移到图底横向排列
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.22), ncol=3,
              frameon=False, fontsize=9, columnspacing=1.4, handlelength=1.8)
    ax.set_title("本期代表工作 · 多维能力对照（评分为定性归纳，非原始 benchmark）", color=INK, fontsize=12.5, fontweight="bold", pad=22)
    fig.subplots_adjust(bottom=0.18, top=0.86)
    save(fig, "04_capability_radar.png")


def chart_interface_ladder(d):
    """接口层消融阶梯图（2026-12-19 新增）。

    展示同一个预训练先验下，只改变『先验如何接到动作』的接口设计，
    成功率出现的数量级差异。每个 group 是一条从左到右递增的消融链，
    最后一步（本文方法）用蓝色高亮，其余用灰色。绝对值来自 data.json 的 _src。
    """
    if "interface_ladder" not in d:
        return
    cfg = d["interface_ladder"]
    groups = cfg["groups"]
    fig, axes = plt.subplots(1, len(groups), figsize=(13.5, 5.4))
    if len(groups) == 1:
        axes = [axes]
    for ax, g in zip(axes, groups):
        steps = g["steps"]
        labels = [s["label"] for s in steps]
        vals = [s["value"] for s in steps]
        colors = [GREY] * (len(vals) - 1) + [BLUE]
        x = list(range(len(vals)))
        bars = ax.bar(x, vals, 0.58, color=colors)
        for i, (b, v) in enumerate(zip(bars, vals)):
            ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.2f}", ha="center",
                    color=INK, fontsize=11, fontweight="bold")
        # 标注最后一步相对第一步的增益
        gain = vals[-1] - vals[0]
        ax.annotate(f"Δ +{gain:.2f}pp", xy=(x[-1], vals[-1]), xytext=(x[0], vals[-1] * 0.55),
                    arrowprops=dict(arrowstyle="->", color=ORANGE, lw=2),
                    color=ORANGE, fontsize=13, fontweight="bold", ha="center")
        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=9)
        ax.set_ylabel("成功率 (%)", color=INK)
        ax.set_ylim(0, max(vals) * 1.2)
        ax.set_title(g["title"], color=INK, fontsize=11.5, fontweight="bold", loc="left", pad=10)
        style(ax)
    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.90))
    save(fig, "06_interface_ladder.png")


def chart_wm_insertion_map(d):
    """世界模型插入位置矩阵（2026-12-20 新增）。

    当本期多篇论文共用同一个组件、但把它插在控制栈的不同位置时，
    用「论文 × 插入角色」矩阵替代通用成功率对照：彩色格标出该文把
    可微世界模型放在哪一层，格内写原文关键数字，一眼看出同一组件
    的四种用法与各自的收益口径。数字口径互不相同，图下注明不可横比。
    """
    if "wm_insertion_map" not in d:
        return
    import textwrap
    from matplotlib.patches import Rectangle

    cfg = d["wm_insertion_map"]
    roles = cfg["roles"]
    rows = cfg["rows"]
    cols = len(roles)
    palette = [BLUE, TEAL, PURPLE, ORANGE, PINK, GREY]

    fig, ax = plt.subplots(figsize=(13.6, 5.9))
    ax.set_xlim(-4.0, cols + 0.1)
    ax.set_ylim(-0.55, len(rows) + 1.05)
    ax.axis("off")

    for j, role in enumerate(roles):
        ax.text(j + 0.5, len(rows) + 0.55, role, ha="center", va="center",
                fontsize=10.5, fontweight="bold", color=INK)
        ax.plot([j, j + 1], [len(rows) + 0.08, len(rows) + 0.08],
                color=palette[j % len(palette)], lw=3, solid_capstyle="round")

    for i, row in enumerate(rows):
        y = len(rows) - 1 - i
        ax.text(-0.18, y + 0.5, row["name"], ha="right", va="center",
                fontsize=10.5, fontweight="bold", color=INK)
        for j, cell in enumerate(row["cells"]):
            active = cell.get("active", False)
            face = palette[j % len(palette)] if active else "#f1f5f9"
            ax.add_patch(Rectangle((j + 0.03, y + 0.06), 0.94, 0.88,
                                   facecolor=face, edgecolor="none", zorder=1))
            # 长数字按单元格宽度折行，避免溢出到相邻格（2026-12-20 踩坑）
            wrapped = "\n".join(textwrap.fill(line, width=13) for line in cell["text"].split("\n"))
            fs = 8.3 if wrapped.count("\n") >= 3 else 9.2
            ax.text(j + 0.5, y + 0.5, wrapped, ha="center", va="center",
                    fontsize=fs, fontweight="bold" if active else "normal",
                    color=INK if active else GREY, zorder=2)

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left")
    fig.text(0.01, 0.025,
             "彩色格 = 该论文把可微世界模型插入的位置；格内为该文原文关键数字。不同任务与协议，数字口径不同，不可直接横向比较。",
             color=INK, fontsize=9)
    save(fig, "07_wm_insertion_map.png")


def chart_speedup_logbar(d):
    """成本裁剪倍数图（2026-12-21 新增，第 8 类）。

    当多篇论文都声称「更快/更省」，但优化的是控制栈上完全不同的环节时，
    用对数轴横向条形展示各自被削减的环节与倍数，并按环节上色。
    图题与脚注明确写出「口径不同、不可横比」——倍数大小反映的往往是
    被优化环节的局部性，而不是端到端能力高低。
    """
    if "speedup_logbar" not in d:
        return
    cfg = d["speedup_logbar"]
    items = cfg["items"]
    palette = {"训练/参数": BLUE, "调度": TEAL, "动作头": ORANGE,
               "视觉/搜索": PURPLE, "整体训练": GREY}
    fig, ax = plt.subplots(figsize=(11.5, 6.4))
    y = list(range(len(items)))
    factors = [it["factor"] for it in items]
    colors = [palette.get(it["layer"], GREY) for it in items]
    bars = ax.barh(y, factors, height=0.54, color=colors)
    for i, (b, it) in enumerate(zip(bars, items)):
        ax.text(it["factor"] * 1.12, i, f"{it['factor']:g}×", va="center",
                color=INK, fontsize=10.5, fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(1, max(factors) * 2.4)
    ax.set_xticks([1, 2, 5, 10, 20, 50, 100, 200, 500, 1000])
    ax.xaxis.set_major_formatter(mticker.ScalarFormatter())
    ax.set_yticks(y)
    ax.set_yticklabels([it["label"] for it in items], fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xlabel("相对基线倍数（对数轴）", color=INK, fontsize=10)
    ax.set_title(cfg["title"], color=INK, fontsize=14.5, fontweight="bold", loc="left", pad=14)
    style(ax)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID, linewidth=0.8, alpha=0.7)
    fig.text(0.01, 0.025, cfg["note"], color=INK, fontsize=8.8)
    fig.tight_layout(rect=(0, 0.075, 1, 0.94))
    save(fig, "08_speedup_logbar.png")


def chart_supervision_funnel(d):
    """监督蒸馏漏斗 + 跨论文数据规模图（2026-12-22 新增，第 9 类）。

    左panel：把人类视频变成可用动作监督的逐阶段留存率（对数轴横向条），
    直观呈现「原始数据便宜、可用监督稀缺」——本期最反直觉的核实数字。
    右panel：五篇论文的数据规模，用不同口径标签区分预训练语料/标注器训练数据，
    防止把不同性质的小时数误读成同一指标。
    """
    if "supervision_funnel" not in d:
        return
    cfg = d["supervision_funnel"]
    funnel = cfg["funnel"]
    scale = cfg["scale"]

    fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.9), gridspec_kw={"width_ratios": [1.12, 1]})

    # 左：蒸馏漏斗（留存率，对数轴）
    ax = axes[0]
    y = list(range(len(funnel)))
    retains = [it["retain"] for it in funnel]
    colors = [BLUE, TEAL, ORANGE, PINK]
    bars = ax.barh(y, retains, height=0.56, color=colors)
    for i, (b, it) in enumerate(zip(bars, funnel)):
        ax.text(it["retain"] * 1.10, i, f"{it['retain']:g}%  ·  {it['hours_text']}",
                va="center", color=INK, fontsize=10, fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(1, 260)
    ax.set_xticks([1, 5, 10, 38, 100])
    ax.xaxis.set_major_formatter(mticker.ScalarFormatter())
    ax.set_yticks(y)
    ax.set_yticklabels([it["label"] for it in funnel], fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xlabel("相对原始语料时长留存率 (%) · 对数轴", color=INK, fontsize=9.5)
    ax.set_title("左：三阶段蒸馏只留下 5.68% 可用时长", color=INK, fontsize=12, fontweight="bold", loc="left", pad=10)
    style(ax)
    ax.grid(axis="y", visible=False)

    # 右：跨论文数据规模（对数轴，口径标签）
    ax = axes[1]
    y2 = list(range(len(scale)))
    hours = [it["hours"] for it in scale]
    palette2 = [BLUE, TEAL, PURPLE, ORANGE, GREY]
    bars2 = ax.barh(y2, hours, height=0.56, color=palette2[: len(hours)])
    for i, (b, it) in enumerate(zip(bars2, scale)):
        ax.text(it["hours"] * 1.12, i, f"{it['hours'] / 1000:g}K h · {it['note']}",
                va="center", color=INK, fontsize=9.5, fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(5000, 600000)
    ax.set_xticks([10000, 20000, 50000, 100000])
    ax.xaxis.set_major_formatter(mticker.ScalarFormatter())
    ax.set_yticks(y2)
    ax.set_yticklabels([it["label"] for it in scale], fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xlabel("人类视频/经验规模（小时，对数轴）", color=INK, fontsize=9.5)
    ax.set_title("右：五篇的数据规模（口径不同）", color=INK, fontsize=12, fontweight="bold", loc="left", pad=10)
    style(ax)
    ax.grid(axis="y", visible=False)

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left")
    fig.text(0.01, 0.025, cfg["note"], color=INK, fontsize=8.4)
    fig.tight_layout(rect=(0, 0.085, 1, 0.92))
    save(fig, "09_supervision_funnel.png")


def chart_metric_mismatch(d):
    """指标背离图：同一方法在不同指标上的反向变化（2026-12-18 新增）。

    左panel: RAS-WAM 控制↑而整帧视频保真度↓；右panel: GiL 静态抓取相同而重定向能力分化。
    每个指标按「好方向」上色：达成预期=蓝，背离=橙。
    """
    if "metric_mismatch" not in d:
        return
    mm = d["metric_mismatch"]
    panels = [mm["ras_wam"]] if "ras_wam" in mm else []
    panels += [mm["gil"]] if "gil" in mm else []
    fig, axes = plt.subplots(1, len(panels), figsize=(13, 5.2))
    if len(panels) == 1:
        axes = [axes]
    for ax, panel in zip(axes, panels):
        items = panel["items"]
        labels, deltas, colors, texts = [], [], [], []
        for it in items:
            b, a = it["before"], it["after"]
            rel = (a - b) / b * 100 if b else 0.0
            up = a > b
            expected_up = it["good_direction"] == "up"
            if abs(a - b) < 1e-9:
                color = GREY  # 无变化
            elif up == expected_up:
                color = BLUE  # 朝好方向
            else:
                color = ORANGE  # 背离
            deltas.append(rel)
            colors.append(color)
            texts.append(f"{b:g} → {a:g}  ({rel:+.1f}%)")
            labels.append(it["label"])
        y = list(range(len(items)))
        bars = ax.barh(y, deltas, height=0.5, color=colors)
        for i, (rel, txt) in enumerate(zip(deltas, texts)):
            xpos = rel + (1.5 if rel >= 0 else -1.5)
            ha = "left" if rel >= 0 else "right"
            ax.text(xpos, i, txt, va="center", ha=ha, color=INK, fontsize=9, fontweight="bold")
        ax.axvline(0, color=INK, linewidth=1, alpha=0.6)
        ax.set_yticks(y)
        ax.set_yticklabels(labels, fontsize=9)
        ax.invert_yaxis()
        lo, hi = min(deltas + [0]), max(deltas + [0])
        ax.set_xlim(lo - 20, hi + 30)
        ax.set_title(panel["title"], color=INK, fontsize=12, fontweight="bold", loc="left", pad=10)
        ax.set_xlabel("相对基线变化 (%)  ·  蓝=改善 橙=背离 灰=不变", color=INK, fontsize=9)
        style(ax)
        ax.grid(axis="y", visible=False)
        ax.grid(axis="x", color=GRID, linewidth=0.8, alpha=0.7)
    fig.suptitle("指标错配：优化一个指标，不等于改善了真正关心的能力", color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    save(fig, "05_metric_mismatch.png")


def chart_metric_reversal(d):
    """度量反转图（2026-12-23 新增，第 10 类）。

    当论文的核心论断是『开环代理指标（动作误差/固定集成功率）与闭环后果
    给出相反排序』时，用左 panel 斜率图呈现同一组对象在两个指标上的排序
    交叉（各指标内以最大值=100 归一化，原始值写在数据标签），右 panel 用
    正向/反向双柱呈现物理条件变化导致的最优方案翻转。归一化派生值必须在
    _src 与图底脚注声明，避免被误读为原始分数。
    """
    if "metric_reversal" not in d:
        return
    cfg = d["metric_reversal"]
    slope = cfg["slope"]
    rev = cfg["reversal"]

    fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.8), gridspec_kw={"width_ratios": [1.18, 1]})

    # 左：排序交叉斜率图（各指标内以最大值=100 归一化，派生）
    ax = axes[0]
    metrics = slope["metrics"]
    xs = list(range(len(metrics)))
    colors = [BLUE, ORANGE]
    for idx, ser in enumerate(slope["series"]):
        raw = ser["values"]
        colmax = [max(s["values"][j] for s in slope["series"]) for j in range(len(metrics))]
        norm = [raw[j] / colmax[j] * 100 for j in range(len(metrics))]
        ax.plot(xs, norm, marker="o", markersize=9, linewidth=2.6, color=colors[idx], label=ser["name"])
        for j, (v, nv) in enumerate(zip(raw, norm)):
            dy = -14 if ((idx == 0 and j == 0) or (idx == 1 and j > 0)) else 8
            ax.annotate(f"{v:g}", (xs[j], nv), xytext=(0, dy), textcoords="offset points",
                        ha="center", color=colors[idx], fontsize=9.5, fontweight="bold")
    ax.set_xticks(xs)
    ax.set_xticklabels(metrics, fontsize=9.5)
    ax.set_ylim(0, 122)
    ax.set_ylabel("各指标内相对最大值 (%) · 派生归一化", color=INK, fontsize=9.5)
    ax.set_title("左：同一对记忆，误差排序与完成排序交叉", color=INK, fontsize=12, fontweight="bold", loc="left", pad=10)
    ax.legend(frameon=False, loc="upper center", ncol=2, fontsize=9)
    style(ax)
    ax.grid(axis="x", visible=False)

    # 右：夹具几何改变导致的最优分配翻转
    ax = axes[1]
    vals = rev["values"]
    y = list(range(len(vals)))
    bar_colors = [BLUE if v >= 0 else ORANGE for v in vals]
    ax.barh(y, vals, height=0.46, color=bar_colors)
    ax.axvline(0, color=INK, linewidth=1.2, alpha=0.7)
    for i, v in enumerate(vals):
        ax.text(v + (2.0 if v >= 0 else -2.0), i, f"{v:+.2f}pp", va="center",
                ha="left" if v >= 0 else "right", color=INK, fontsize=10.5, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(rev["labels"], fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xlim(-26, 68)
    ax.set_xlabel("3+1（偏路线）相对 1+3（偏腕角）的无接触放置增益 (pp)", color=INK, fontsize=9)
    ax.set_title(f"右：物理裕度改变，最优 bit 分配反转（交互 +{rev['interaction']:g}pp）",
                 color=INK, fontsize=11.5, fontweight="bold", loc="left", pad=10)
    style(ax)
    ax.grid(axis="y", visible=False)

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left")
    fig.text(0.01, 0.022, cfg["note"], color=INK, fontsize=8.4)
    fig.tight_layout(rect=(0, 0.09, 1, 0.92))
    save(fig, "10_metric_reversal.png")


def chart_contact_clock_ladder(d):
    """接触时钟阶梯图（2026-12-24 新增，第 11 类）。

    当本期多篇论文的共同论断是「触觉的价值取决于它落在哪个时间尺度的控制环上」
    时，用对数轴时间尺度阶梯 + 双环连接线 + 原文关键增益，直接可视化跨论文的
    「离线监督 → 策略 token → 反射中断 → 底层顺应」分工。换算得到的秒数必须在
    _src 与脚注里显式标注派生，且明确横轴不是性能分数、不可横比。
    """
    if "contact_clock_ladder" not in d:
        return
    cfg = d["contact_clock_ladder"]
    items = cfg["items"]
    palette = [PURPLE, ORANGE, TEAL, BLUE]
    fig, ax = plt.subplots(figsize=(13.5, 6.0))
    y = list(range(len(items)))
    for i, (it, col) in enumerate(zip(items, palette)):
        t = it["t"]
        if "t2" in it:
            # 同一框架的快慢双环：用横向连线连接反射时钟与慢环时钟
            ax.plot([t, it["t2"]], [i, i], color=col, lw=6, alpha=0.30,
                    solid_capstyle="round", zorder=2)
            ax.scatter([t, it["t2"]], [i, i], s=150, color=col, zorder=4, edgecolors="white", linewidths=1.2)
            ax.text(t, i - 0.24, f"{t:g} s", ha="center", va="top", color=INK,
                    fontsize=9, fontweight="bold")
            ax.text(it["t2"], i - 0.24, f"{it['t2']:g} s", ha="center", va="top", color=INK,
                    fontsize=9, fontweight="bold")
            xend = it["t2"]
        else:
            ax.plot([1e-3, t], [i, i], color=col, lw=6, alpha=0.28,
                    solid_capstyle="round", zorder=2)
            ax.scatter([t], [i], s=190, color=col, zorder=4, edgecolors="white", linewidths=1.2)
            ax.text(t, i - 0.24, it["t_text"], ha="center", va="top", color=INK,
                    fontsize=9, fontweight="bold")
            xend = t
        # 增益文本放在右侧独立注释列，避免与对数轴数据标签重叠
        ax.text(2.0e7, i, f"{it['layer']}\n{it['gain']}", va="center", ha="left",
                color=INK, fontsize=9, fontweight="bold", clip_on=False)
    ax.set_xscale("log")
    ax.set_xlim(1e-3, 1.2e7)
    ax.set_xticks([1e-3, 1e-2, 1e-1, 1, 10, 1e2, 1e3, 1e4, 1e5, 1e6, 1e7])
    ax.set_xticklabels(["1e-3", "1e-2", "0.1", "1", "10", "100", "1e3", "1e4", "1e5", "1e6", "1e7"], fontsize=9)
    ax.set_yticks(y)
    ax.set_yticklabels([it["label"] for it in items], fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel("触觉权限生效/聚合的特征时间尺度（秒，对数轴；非性能分数）", color=INK, fontsize=9.5)
    ax.set_title(cfg["title"], color=INK, fontsize=14, fontweight="bold", loc="left", pad=14)
    style(ax)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID, linewidth=0.8, alpha=0.7)
    fig.text(0.01, 0.018, cfg["note"], color=INK, fontsize=8.2)
    fig.tight_layout(rect=(0, 0.11, 0.66, 0.93))
    save(fig, "11_contact_clock_ladder.png")


def chart_rsi_gate_ruler(d):
    """RSI 闸门与尺子图（2026-12-25 新增，第 12 类）。

    左panel：同一批配置在两把尺子（不限时成功率 vs 有截止时间的 anytime 分数）
    下的斜率图——若排序交叉，说明「谁是最好的自我改进 harness」取决于计时口径。
    右panel：哑铃图——横轴为各基座模型的零样本起点，灰点=零样本、蓝点=最佳
    adaptive harness，箭头长度即 ΔRSI；另用橙色标出低于零样本的反例。
    两 panel 口径不同、不可横比。数字全部来自 data.json 的 _src。
    """
    if "rsi_gate_ruler" not in d:
        return
    import textwrap

    cfg = d["rsi_gate_ruler"]
    ruler = cfg["ruler"]
    gate = cfg["gate"]
    colors = {"blue": BLUE, "teal": TEAL, "purple": PURPLE, "orange": ORANGE, "pink": PINK, "grey": GREY}
    fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.9), gridspec_kw={"width_ratios": [1.05, 1]})

    # 左：两把尺子下的排序交叉（斜率图）
    ax = axes[0]
    xs = [0, 1]
    # 两端数值标签贪心错位（2026-12-25 踩坑）：70.0/69.4/68.1 在纵轴上只差 1.9，
    # 直接贴点会叠成一团；改为按值排序后保证最小间距并用同色细引线连回数据点。
    min_gap = 3.8
    for side in (0, 1):
        ends = sorted(((p["values"][side], idx) for idx, p in enumerate(ruler["pairs"])), key=lambda t: t[0])
        placed = []
        for val, idx in ends:
            y = val
            if placed and y < placed[-1] + min_gap:
                y = placed[-1] + min_gap
            placed.append(y)
        for (val, idx), y in zip(ends, placed):
            p = ruler["pairs"][idx]
            col = colors.get(p.get("color", "blue"), BLUE)
            xtext = -0.10 if side == 0 else 1.10
            ax.annotate(f"{val:g}", (side, val), xytext=(xtext, y), textcoords="data",
                        ha="right" if side == 0 else "left", va="center", color=col,
                        fontsize=10.5, fontweight="bold",
                        arrowprops=dict(arrowstyle="-", color=col, lw=0.8, alpha=0.55,
                                        shrinkA=2, shrinkB=4) if abs(y - val) > 0.4 else None)
    for p in ruler["pairs"]:
        vals = p["values"]
        col = colors.get(p.get("color", "blue"), BLUE)
        ax.plot(xs, vals, marker="o", markersize=9, linewidth=2.6, color=col, label=p["name"], zorder=3)
    lo = min(min(p["values"]) for p in ruler["pairs"])
    hi = max(max(p["values"]) for p in ruler["pairs"])
    ax.set_xlim(-0.46, 1.46)
    ax.set_ylim(max(0, (lo // 10) * 10 - 10), hi + 11)
    ax.set_xticks(xs)
    ax.set_xticklabels(ruler["xlabels"], fontsize=10.5)
    ax.set_ylabel("成功率 / anytime 分数 (%)", color=INK, fontsize=9.5)
    ax.set_title(ruler["title"], color=INK, fontsize=11.5, fontweight="bold", loc="left", pad=10)
    ax.legend(frameon=False, loc="lower center", ncol=2, fontsize=8.6)
    style(ax)
    ax.grid(axis="x", visible=False)

    # 右：基座能力闸门（哑铃图 + 反例）
    ax = axes[1]
    items = gate["items"]
    for i, it in enumerate(items):
        zs, best = it["zs"], it["best"]
        gain = best - zs
        ax.plot([i, i], [zs, best], color=BLUE, linewidth=5, alpha=0.30, solid_capstyle="round", zorder=2)
        ax.scatter([i], [zs], s=120, color=GREY, zorder=4, edgecolors="white", linewidths=1.1)
        ax.scatter([i], [best], s=150, color=BLUE, zorder=4, edgecolors="white", linewidths=1.1)
        ax.text(i + 0.13, best, f"{best:g}", va="center", ha="left", color=BLUE, fontsize=10.5, fontweight="bold")
        if gain >= 6:
            ax.text(i + 0.13, zs + (best - zs) * 0.42, f"ΔRSI +{gain:.1f}pp", va="center", ha="left",
                    color=INK, fontsize=9.2, fontweight="bold")
        else:
            # 增益很小时箭头线段几乎为零，Δ 标签移到右上方，避免与零样本标签相撞
            ax.text(i + 0.04, best + 3.4, f"ΔRSI +{gain:.1f}pp", va="bottom", ha="left",
                    color=INK, fontsize=9.2, fontweight="bold")
        ax.text(i - 0.13, zs, f"零样本 {zs:g}", va="center", ha="right", color=GREY, fontsize=8.8, fontweight="bold")
    # 反例：Gemini 4 Neon 上的 SEEK 低于零样本
    neg = gate["negative"]
    xi = len(items) - 1
    ax.plot([xi, xi], [neg["zs"], neg["value"]], color=ORANGE, linewidth=3.2, linestyle=(0, (2, 1.4)), zorder=2)
    ax.scatter([xi], [neg["value"]], s=130, color=ORANGE, zorder=4, edgecolors="white", linewidths=1.1)
    ax.text(xi + 0.13, neg["value"], f"{neg['name']} {neg['value']:g}（ΔRSI {neg['delta']:g}pp）", va="center", ha="left",
            color=ORANGE, fontsize=9.2, fontweight="bold")
    ax.set_xlim(-0.55, len(items) - 0.52 + 0.72)
    ax.set_ylim(0, 78)
    ax.set_xticks(list(range(len(items))))
    ax.set_xticklabels([f"{it['name']}\n最佳 {it['best_name']}" for it in items], fontsize=8.8)
    ax.set_ylabel("OOD Macro 成功率 (%)", color=INK, fontsize=9.5)
    ax.set_title(gate["title"], color=INK, fontsize=11.5, fontweight="bold", loc="left", pad=10)
    style(ax)
    ax.grid(axis="x", visible=False)

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left")
    wrapped = textwrap.fill(cfg["note"], width=106)
    fig.text(0.01, 0.02, wrapped, color=INK, fontsize=8.0, linespacing=1.45)
    nlines = wrapped.count("\n") + 1
    fig.tight_layout(rect=(0, 0.055 + 0.045 * nlines, 1, 0.92))
    save(fig, "12_rsi_gate_ruler.png")


def chart_spatial_state_ladder(d):
    """显式空间状态三层栈与消融证据图（2026-12-26 新增，第 13 类）。

    左panel：同一论文同一协议内的「显式空间状态增益」哑铃图（灰点=基线/消融，
    彩点=显式状态版本），按 L1 度量编码 / L2 显式接口 / L3 持久记忆分层配色。
    右panel：三条反直觉的消融链，展示「多喂几何输入几乎没用」「时间戳反而降精度」
    「只有稀疏几何目标、不用 VLA 也不够」——橙色段表示下降或微弱增益。
    所有数字均为原文真实报告值，Δ 为派生差值；不同论文协议不同，不可横比。
    """
    if "spatial_state_ladder" not in d:
        return
    import textwrap

    cfg = d["spatial_state_ladder"]
    gains = cfg["gains"]
    chains = cfg["chains"]
    layer_colors = {"L1 度量编码": BLUE, "L2 显式接口": TEAL, "L3 持久记忆": PURPLE}

    # 统一 GridSpec：左列跨三行，右列三条链各占一行，避免 add_axes 与 tight_layout 冲突
    fig = plt.figure(figsize=(14.6, 7.4))
    gs = fig.add_gridspec(3, 2, width_ratios=[1.12, 1], hspace=0.74, wspace=0.24)
    ax = fig.add_subplot(gs[:, 0])
    sub_axes = [fig.add_subplot(gs[i, 1]) for i in range(len(chains))]

    # 左：显式空间状态增益（哑铃）
    y = list(range(len(gains)))
    for i, it in enumerate(gains):
        col = layer_colors.get(it["layer"], GREY)
        b, a = it["before"], it["after"]
        ax.plot([b, a], [i, i], color=col, lw=5.5, alpha=0.30, solid_capstyle="round", zorder=2)
        ax.scatter([b], [i], s=85, color=GREY, zorder=4, edgecolors="white", linewidths=1.0)
        ax.scatter([a], [i], s=125, color=col, zorder=4, edgecolors="white", linewidths=1.0)
        ax.text(b - 1.8, i, f"{b:g}", va="center", ha="right", color=GREY, fontsize=8.8, fontweight="bold")
        ax.text(a + 1.8, i, f"{a:g}", va="center", ha="left", color=col, fontsize=9.2, fontweight="bold")
        ax.text(116, i, f"+{a - b:g}pp", va="center", ha="right", color=col, fontsize=9.2, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels([it["label"] for it in gains], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(-12, 120)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("同一协议内的成功率 (%) · 灰=基线/消融，彩=显式状态", color=INK, fontsize=9)
    ax.set_title("左：把显式空间状态接上，增益集中在 L2/L3", color=INK, fontsize=11.5, fontweight="bold", loc="left", pad=10)
    style(ax)
    ax.grid(axis="y", visible=False)
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([0], [0], color=c, lw=5, alpha=0.5, label=k)
                       for k, c in layer_colors.items()],
              frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.085), ncol=3, fontsize=8.6)

    # 右：反直觉消融链（三条链各自独立纵轴，橙=下降/微弱，蓝=显著）
    for idx, (ax2, ch) in enumerate(zip(sub_axes, chains)):
        vals = ch["values"]
        xs = list(range(len(vals)))
        for j in range(len(vals) - 1):
            dv = vals[j + 1] - vals[j]
            col = BLUE if dv >= 15 else (ORANGE if dv <= 0 else GREY)
            ax2.plot([xs[j], xs[j + 1]], [vals[j], vals[j + 1]], color=col, lw=3.0, zorder=2)
            ax2.scatter([xs[j], xs[j + 1]], [vals[j], vals[j + 1]], s=44, color=col, zorder=3)
            ymid = (vals[j] + vals[j + 1]) / 2
            ax2.text(xs[j] + 0.5, ymid + (3.5 if dv >= 0 else -4.0), f"{dv:+.1f}pp",
                     ha="center", va="center" if dv >= 0 else "top", color=col,
                     fontsize=8.4, fontweight="bold")
        for j, v in enumerate(vals):
            dy = 4.5 if (j == 0 or vals[j] <= vals[max(0, j - 1)]) else -5.0
            ax2.text(xs[j], v + dy, f"{v:g}", ha="center", va="center",
                     color=INK, fontsize=8.6, fontweight="bold")
        ax2.set_xticks(xs)
        ax2.set_xticklabels(ch["steps"], fontsize=8)
        ax2.set_ylim(0, 112)
        ax2.set_xlim(-0.30, len(vals) - 0.70)
        ax2.set_yticks([])
        ax2.set_title(ch["title"], color=INK, fontsize=9.2, fontweight="bold", loc="left", pad=3)
        style(ax2)
        ax2.grid(axis="x", visible=False)
    sub_axes[0].text(0.0, 1.22, "右：反直觉消融链（橙=下降/几乎无效，蓝=显著增益）",
                     transform=sub_axes[0].transAxes, color=INK, fontsize=11.5,
                     fontweight="bold", ha="left", va="bottom")

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left", y=0.985)
    note = textwrap.fill(cfg["note"], width=112)
    fig.text(0.01, 0.015, note, color=INK, fontsize=8.0, linespacing=1.4)
    # 用 subplots_adjust 精确控制留白，避免 tight_layout 对 GridSpec + 轴外图例发出警告
    fig.subplots_adjust(left=0.155, right=0.985, top=0.90, bottom=0.215, wspace=0.24, hspace=0.82)
    save(fig, "13_spatial_state_ladder.png")


def chart_embodiment_state_stack(d):
    """本体作为一等状态变量：四层显式化增益 + 三条「更努力≠更对」消融对照（2026-12-27 新增，第 14 类）。

    左panel：按 L4 训练分布 / L3 数据重定向 / L2 接口货币 / L1 硬件漂移分层的
    同协议基线→显式本体版本哑铃图；右panel：三条原文消融链，展示增量来自
    「把本体变量显式化」而非堆步数或固定调参。所有数字均为原文真实报告值，
    Δ 为派生差值；左右 panel 与各行来自不同论文不同协议，不可横比。
    """
    if "embodiment_state_stack" not in d:
        return
    import textwrap

    cfg = d["embodiment_state_stack"]
    gains = cfg["gains"]
    contrasts = cfg["contrasts"]
    layer_colors = {
        "L4 训练分布": BLUE,
        "L3 数据重定向": TEAL,
        "L2 接口货币": PURPLE,
        "L1 硬件漂移": ORANGE,
    }

    fig = plt.figure(figsize=(14.6, 7.6))
    gs = fig.add_gridspec(3, 2, width_ratios=[1.12, 1], hspace=0.72, wspace=0.24)
    ax = fig.add_subplot(gs[:, 0])
    sub_axes = [fig.add_subplot(gs[i, 1]) for i in range(len(contrasts))]

    # 左：四层显式化增益（哑铃）
    for i, it in enumerate(gains):
        col = layer_colors.get(it["layer"], GREY)
        b, a = it["before"], it["after"]
        ax.plot([b, a], [i, i], color=col, lw=6.0, alpha=0.28, solid_capstyle="round", zorder=2)
        ax.scatter([b], [i], s=90, color=GREY, zorder=4, edgecolors="white", linewidths=1.0)
        ax.scatter([a], [i], s=130, color=col, zorder=4, edgecolors="white", linewidths=1.0)
        ax.text(b - 2.0, i, f"{b:g}", va="center", ha="right", color=GREY, fontsize=9.0, fontweight="bold")
        ax.text(a + 2.0, i, f"{a:g}", va="center", ha="left", color=col, fontsize=9.4, fontweight="bold")
        ax.text(118, i, f"+{a - b:.1f}pp", va="center", ha="right", color=col, fontsize=9.2, fontweight="bold")
    ax.set_yticks(list(range(len(gains))))
    ax.set_yticklabels([it["label"] for it in gains], fontsize=9.2)
    ax.invert_yaxis()
    ax.set_xlim(-14, 122)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("同一协议内的成功率 (%) · 灰=基线/无显式变量，彩=显式本体版本", color=INK, fontsize=9)
    ax.set_title("左：把本体变量显式化，四层都拿到大幅增益", color=INK, fontsize=11.5, fontweight="bold", loc="left", pad=10)
    style(ax)
    ax.grid(axis="y", visible=False)
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([0], [0], color=c, lw=5, alpha=0.5, label=k)
                       for k, c in layer_colors.items()],
              frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.10), ncol=2, fontsize=8.6)

    # 右：三条消融对照（各自独立纵轴）
    for ax2, ch in zip(sub_axes, contrasts):
        vals = ch["values"]
        xs = list(range(len(vals)))
        for j in range(len(vals) - 1):
            dv = vals[j + 1] - vals[j]
            col = BLUE if dv >= 5 else (ORANGE if dv <= 0 else GREY)
            ax2.plot([xs[j], xs[j + 1]], [vals[j], vals[j + 1]], color=col, lw=3.2, zorder=2)
            ax2.scatter([xs[j], xs[j + 1]], [vals[j], vals[j + 1]], s=48, color=col, zorder=3)
            ax2.text(xs[j] + 0.5, (vals[j] + vals[j + 1]) / 2 + 4.2, f"{dv:+.1f}pp",
                     ha="center", va="center", color=col, fontsize=8.4, fontweight="bold")
        for j, v in enumerate(vals):
            same_left = j > 0 and abs(vals[j - 1] - v) < 1e-6
            same_right = j + 1 < len(vals) and abs(vals[j + 1] - v) < 1e-6
            dy = -6.0 if (same_left or same_right) else (4.8 if j == 0 else -5.2)
            ax2.text(xs[j], v + dy, f"{v:g}", ha="center", va="center",
                     color=INK, fontsize=8.8, fontweight="bold")
        ax2.set_xticks(xs)
        ax2.set_xticklabels(ch["steps"], fontsize=8.2)
        ax2.set_ylim(0, 112)
        ax2.set_xlim(-0.32, len(vals) - 0.68)
        ax2.set_yticks([])
        ax2.set_title(ch["title"], color=INK, fontsize=9.2, fontweight="bold", loc="left", pad=4)
        style(ax2)
        ax2.grid(axis="x", visible=False)
    sub_axes[0].text(0.0, 1.24, "右：更努力 ≠ 更对（橙=零增益，蓝=显著增益）",
                     transform=sub_axes[0].transAxes, color=INK, fontsize=11.5,
                     fontweight="bold", ha="left", va="bottom")

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left", y=0.985)
    note = textwrap.fill(cfg["note"], width=112)
    fig.text(0.01, 0.015, note, color=INK, fontsize=8.0, linespacing=1.4)
    fig.subplots_adjust(left=0.155, right=0.985, top=0.90, bottom=0.215, wspace=0.24, hspace=0.80)
    save(fig, "14_embodiment_state_stack.png")


def chart_supervision_vs_inference(d):
    """训练期监督 vs 推理期生成的成本—收益极端不对称（2026-12-28 新增，第 15 类）。

    左 panel：同一受控协议（arXiv:2612.41454 Table 11）的延迟—成功率散点，
    用箭头标出「恢复视频监督：+14.13pp / +0.14ms」与「推理期 Joint：+3.14pp / ×4.8 延迟」；
    右 panel：同一论文 Figure 7 六个设置的两组派生 Δpp 对比条（蓝=训练期视频监督，
    橙=推理期看未来视频 token，保留 LIBERO 上的负值）。两 panel 只读同一设置内的方向与差值。
    """
    if "supervision_vs_inference" not in d:
        return
    import textwrap

    cfg = d["supervision_vs_inference"]
    pts = cfg["latency_points"]
    settings = cfg["settings"]
    cmap = {"blue": BLUE, "orange": ORANGE, "grey": GREY}

    fig = plt.figure(figsize=(15.0, 7.4))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.12], wspace=0.28)
    ax = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    # 左：延迟—成功率散点 + 两条因果箭头
    by_name = {p["name"].replace("\n", ""): p for p in pts}
    for p in pts:
        col = cmap.get(p["color"], GREY)
        sz = 150 if p["color"] != "grey" else 100
        ax.scatter([p["latency"]], [p["success"]], s=sz, color=col, zorder=5,
                   edgecolors="white", linewidths=1.6)
        dx = 16 if p["latency"] < 200 else -18
        ha = "left" if p["latency"] < 200 else "right"
        ax.annotate(f"{p['success']:.2f}%  {p['latency']:.2f}ms",
                    (p["latency"], p["success"]), xytext=(dx, 8),
                    textcoords="offset points", ha=ha, va="bottom",
                    color=col, fontsize=8.8, fontweight="bold")
        ax.annotate(p["name"].replace("\n", " "), (p["latency"], p["success"]),
                    xytext=(dx, -18), textcoords="offset points", ha=ha,
                    va="top", color=INK, fontsize=8.4)

    w_o = by_name["W-WAM无视频监督"]
    main = by_name["W-WAM仅训练期监督"]
    joint = by_name["W-WAM推理期+Joint"]
    ax.annotate("", xy=(main["latency"], main["success"]), xytext=(w_o["latency"], w_o["success"]),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.6,
                                connectionstyle="arc3,rad=0.18"))
    ax.text(160, 80.0, "恢复视频监督\n+14.13pp，延迟 +0.14ms", color=BLUE,
            fontsize=9.0, fontweight="bold", ha="left", va="center")
    ax.annotate("", xy=(joint["latency"], joint["success"]), xytext=(main["latency"], main["success"]),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.6,
                                connectionstyle="arc3,rad=-0.14"))
    ax.text(215, 96.4, "推理期 Joint\n+3.14pp，延迟 ×4.8", color=ORANGE,
            fontsize=9.0, fontweight="bold", ha="center", va="bottom")
    ax.set_xscale("log")
    ax.set_xlim(50, 620)
    ax.set_xticks([60, 100, 200, 400, 600])
    ax.get_xaxis().set_major_formatter(mticker.ScalarFormatter())
    ax.set_ylim(66, 104)
    ax.set_xlabel("每 32 动作块平均延迟 (ms，对数轴 · RTX 5090)", color=INK, fontsize=9.5)
    ax.set_ylabel("LIBERO-Plus 1.5× 成功率 (%)", color=INK, fontsize=9.5)
    ax.set_title("左：同一受控协议的成本—收益极端不对称", color=INK,
                 fontsize=11.5, fontweight="bold", loc="left", pad=10)
    style(ax)

    # 右：六个设置的两组派生 Δpp
    ys = list(range(len(settings)))
    h = 0.34
    for i, s in enumerate(settings):
        sg = s["supervision_gain"]
        jg = s["joint_gain"]
        ax2.barh(i - h / 2, sg, height=h, color=BLUE, alpha=0.88, zorder=3)
        ax2.barh(i + h / 2, jg, height=h, color=ORANGE, alpha=0.88, zorder=3)
        ax2.text(sg + 0.35, i - h / 2, f"+{sg:.2f}", va="center", ha="left",
                 color=BLUE, fontsize=8.4, fontweight="bold")
        jx = jg + (0.35 if jg >= 0 else -0.35)
        ax2.text(jx, i + h / 2, f"{jg:+.2f}", va="center",
                 ha="left" if jg >= 0 else "right",
                 color=ORANGE, fontsize=8.4, fontweight="bold")
    ax2.axvline(0, color=INK, lw=1.0, alpha=0.5)
    ax2.set_yticks(ys)
    ax2.set_yticklabels([s["label"] for s in settings], fontsize=9.0)
    ax2.invert_yaxis()
    ax2.set_xlim(-4.0, 19.5)
    ax2.set_xticks([-2, 0, 4, 8, 12, 16])
    ax2.set_xlabel("派生增益 Δpp（相对各自基线，同一设置内比较）", color=INK, fontsize=9.5)
    ax2.set_title("右：六个设置中「训练期监督」全面压倒「推理期生成」", color=INK,
                  fontsize=11.5, fontweight="bold", loc="left", pad=10)
    style(ax2)
    ax2.grid(axis="x", color=GRID, linewidth=0.8, alpha=0.7)
    ax2.grid(axis="y", visible=False)
    from matplotlib.lines import Line2D
    ax2.legend(handles=[Line2D([0], [0], color=BLUE, lw=7, label="恢复训练期视频监督（vs w/o VCT）"),
                        Line2D([0], [0], color=ORANGE, lw=7, label="推理期 Joint 看未来 token（vs Main）")],
               frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.11), ncol=2, fontsize=8.6)

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left", y=0.985)
    note = textwrap.fill(cfg["note"], width=118)
    fig.text(0.01, 0.01, note, color=INK, fontsize=7.9, linespacing=1.4)
    fig.subplots_adjust(left=0.075, right=0.985, top=0.88, bottom=0.25, wspace=0.28)
    save(fig, "15_supervision_vs_inference.png")


def chart_skill_interface_stack(d):
    """技能共享的四层接口契约 × 冻结中枢的收益与代价（2026-12-29 新增，第 16 类）。

    左 panel：L1 数据词表 / L2 控制原子 / L3 参数化工具 / L4 共享技能库四层分工，
    每层并列「共享/冻结」与「现场绑定」两栏，格内写已核实数字；越靠下越冻结中枢。
    右 panel：同一协议内的基线→方法哑铃图，含 LazyRUA −1.0pp 成功率但 −26.3% 调用的反例注释。
    """
    if "skill_interface_stack" not in d:
        return
    import textwrap
    from matplotlib.patches import FancyBboxPatch

    cfg = d["skill_interface_stack"]
    layers = cfg["layers"]
    dbs = cfg["dumbbells"]
    cmap = {"blue": BLUE, "teal": TEAL, "orange": ORANGE, "grey": GREY}

    fig = plt.figure(figsize=(15.6, 8.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.30, 1.05], wspace=0.44)
    ax = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    # 左：四层接口契约分工矩阵（L1 在上、L4 在下，越往下越冻结中枢）
    ax.set_xlim(0, 10.4)
    ax.set_ylim(3.95, -0.65)
    ax.axis("off")
    ax.text(0.02, -0.50, "层级 / 代表工作", color=INK, fontsize=9.2, fontweight="bold", va="center")
    ax.text(2.02, -0.50, "共享 / 冻结（可迁移）", color=BLUE, fontsize=9.2, fontweight="bold", va="center")
    ax.text(6.35, -0.50, "现场绑定（场景相关）", color=ORANGE, fontsize=9.2, fontweight="bold", va="center")
    for ly in layers:
        y = ly["y"]
        ax.text(0.02, y + 0.14, ly["level"], color=INK, fontsize=8.9, fontweight="bold",
                va="center", linespacing=1.25)
        ax.text(0.02, y - 0.25, ly["paper"], color=GREY, fontsize=7.6, va="center")
        for x0, w, key, col, bg in [
            (1.95, 4.15, "shared", BLUE, "#eff6ff"),
            (6.28, 4.10, "bound", ORANGE, "#fff7ed"),
        ]:
            box = FancyBboxPatch((x0, y - 0.34), w, 0.68,
                                 boxstyle="round,pad=0.02,rounding_size=0.08",
                                 linewidth=1.1, edgecolor=col, facecolor=bg, alpha=0.92)
            ax.add_patch(box)
            ax.text(x0 + 0.10, y, ly[key], color=INK, fontsize=7.9, va="center",
                    linespacing=1.35)
    ax.set_title("左：越往下越「冻结中枢、现场绑定」", color=INK,
                 fontsize=11.5, fontweight="bold", loc="left", pad=10)

    # 右：同一协议内基线→方法哑铃图
    ys = list(range(len(dbs)))
    for i, s in enumerate(dbs):
        col = cmap.get(s["color"], BLUE)
        ax2.plot([s["base"], s["method"]], [i, i], color=col, lw=2.4, alpha=0.85, zorder=2)
        ax2.scatter([s["base"]], [i], s=95, facecolors="white", edgecolors=GREY,
                    linewidths=2.0, zorder=4)
        ax2.scatter([s["method"]], [i], s=115, color=col, edgecolors="white",
                    linewidths=1.4, zorder=5)
        ax2.text(s["base"] - 1.6, i, f"{s['base']:.2f}", ha="right", va="center",
                 color=GREY, fontsize=7.8)
        ax2.text(s["method"] + 1.6, i, f"{s['method']:.2f}", ha="left", va="center",
                 color=col, fontsize=8.0, fontweight="bold")
        ax2.text(s["method"] + 7.5, i, s["delta_text"], ha="left", va="center",
                 color=col, fontsize=8.3, fontweight="bold")
    ax2.set_yticks(ys)
    ax2.set_yticklabels([s["label"] for s in dbs], fontsize=8.7, linespacing=1.25)
    ax2.invert_yaxis()
    ax2.set_xlim(34, 130)
    ax2.set_xticks([40, 60, 80, 100, 120])
    ax2.set_xlabel("同一协议内成功率 (%) · 空心=基线，实心=方法", color=INK, fontsize=9.3)
    ax2.set_title("右：冻结中枢的收益与「几乎不掉点」的省调用", color=INK,
                  fontsize=11.5, fontweight="bold", loc="left", pad=10)
    style(ax2)
    from matplotlib.lines import Line2D
    ax2.legend(handles=[Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
                               markeredgecolor=GREY, markeredgewidth=2, markersize=8, label="基线"),
                        Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE,
                               markeredgecolor="white", markersize=8, label="换接口/冻结中枢后"),
                        Line2D([0], [0], marker="o", color="none", markerfacecolor=ORANGE,
                               markeredgecolor="white", markersize=8, label="省调用反例（成功率 −1.0pp）")],
               frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3, fontsize=8.1)

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left", y=0.985)
    note = textwrap.fill(cfg["note"], width=122)
    fig.text(0.01, 0.01, note, color=INK, fontsize=7.8, linespacing=1.4)
    fig.subplots_adjust(left=0.055, right=0.985, top=0.88, bottom=0.26, wspace=0.20)
    save(fig, "16_skill_interface_stack.png")


def chart_rl_signal_supply_map(d):
    """RL 信号补给线 × 权限错配崩塌图（2026-12-30 新增，第 17 类）。

    左 panel：六篇工作各把「奖励/价值/可行性」信号挂在哪条补给线上（人类纠正 /
    仿真密集价值 / 力与物理测量 / 确定性验证器+审计 / 可行性评估器路由），格内写
    原文已核实的关键数字；右 panel：把同一信号放错权限后的成功率崩塌哑铃图，
    蓝=正确权限下的结果，橙=错误权限下的跌幅（保留负值，不截断零轴）。
    """
    if "rl_signal_supply_map" not in d:
        return
    import textwrap
    from matplotlib.patches import FancyBboxPatch
    from matplotlib.lines import Line2D

    cfg = d["rl_signal_supply_map"]
    rows = cfg["rows"]
    cols = cfg["cols"]
    collapses = cfg["collapses"]

    fig = plt.figure(figsize=(15.8, 8.5))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.38, 1.00], wspace=0.34)
    ax = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    # 左：论文 × 信号补给线矩阵
    ax.set_xlim(-1.55, len(cols) + 0.05)
    ax.set_ylim(len(rows) + 0.05, -0.95)
    ax.axis("off")
    for j, c in enumerate(cols):
        ax.text(j + 0.5, -0.58, c, ha="center", va="center", color=BLUE,
                fontsize=8.6, fontweight="bold", linespacing=1.25)
    for i, r in enumerate(rows):
        ax.text(-0.08, i + 0.36, r["label"], ha="right", va="center", color=INK,
                fontsize=9.0, fontweight="bold", linespacing=1.2)
        ax.text(-0.08, i + 0.68, r["paper"], ha="right", va="center", color=GREY,
                fontsize=7.8)
        for j in range(len(cols)):
            bg = "#f1f5f9"
            ec = "#e2e8f0"
            txt = ""
            bold = False
            col = GREY
            if j == r["col"]:
                bg = "#eff6ff"
                ec = BLUE
                txt = r["cell"]
                bold = True
                col = INK
            box = FancyBboxPatch((j + 0.06, i + 0.10), 0.88, 0.80,
                                 boxstyle="round,pad=0.02,rounding_size=0.08",
                                 linewidth=1.2 if bold else 0.7, edgecolor=ec,
                                 facecolor=bg, alpha=0.95)
            ax.add_patch(box)
            if txt:
                ax.text(j + 0.5, i + 0.5, txt, ha="center", va="center", color=col,
                        fontsize=7.6, fontweight="bold" if bold else "normal",
                        linespacing=1.30)
    ax.set_title("左：RL 的瓶颈从「策略优化」迁移到「信号从哪来」", color=INK,
                 fontsize=11.3, fontweight="bold", loc="left", pad=8)

    # 右：信号放错权限后的崩塌
    ys = list(range(len(collapses)))
    for i, c in enumerate(collapses):
        ax2.plot([c["wrong"], c["right"]], [i, i], color=ORANGE, lw=2.8, alpha=0.88, zorder=2)
        ax2.scatter([c["right"]], [i], s=115, color=BLUE, edgecolors="white",
                    linewidths=1.4, zorder=5)
        ax2.scatter([c["wrong"]], [i], s=115, color=ORANGE, edgecolors="white",
                    linewidths=1.4, zorder=5)
        ax2.text(c["right"] + 2.0, i, f"{c['right']:.1f}", ha="left", va="center",
                 color=BLUE, fontsize=8.8, fontweight="bold")
        ax2.text(c["wrong"] - 2.0, i, f"{c['wrong']:.1f}", ha="right", va="center",
                 color=ORANGE, fontsize=8.8, fontweight="bold")
        ax2.text(max(c["right"], c["wrong"]) + 11.5, i, c["delta_text"],
                 ha="left", va="center", color=ORANGE, fontsize=8.6, fontweight="bold")
    ax2.set_yticks(ys)
    ax2.set_yticklabels([c["label"] for c in collapses], fontsize=8.6, linespacing=1.25)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 126)
    ax2.set_xticks([0, 25, 50, 75, 100])
    ax2.set_xlabel("同一协议内成功率 (%) · 蓝=正确权限，橙=信号放错权限", color=INK, fontsize=9.2)
    ax2.set_title("右：同一信号换错权限后不是「变小」，而是「崩塌」", color=INK,
                  fontsize=11.3, fontweight="bold", loc="left", pad=8)
    style(ax2)
    ax2.legend(handles=[Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE,
                               markeredgecolor="white", markersize=8, label="正确权限下的成功率"),
                        Line2D([0], [0], marker="o", color="none", markerfacecolor=ORANGE,
                               markeredgecolor="white", markersize=8, label="权限错配后的成功率")],
               frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=8.2)

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left", y=0.985)
    note = textwrap.fill(cfg["note"], width=124)
    fig.text(0.01, 0.01, note, color=INK, fontsize=7.8, linespacing=1.4)
    fig.subplots_adjust(left=0.055, right=0.985, top=0.87, bottom=0.28)
    save(fig, "17_rl_signal_supply_map.png")


def chart_target_audit_gate(d):
    """靶子审计四道闸门 × 同一执行换尺子的排名反转图（2026-12-31 新增，第 18 类）。

    左 panel：按 L1 物理合法性 / L2 交互几何 / L3 目标集可兼容 / L4 评估尺子
    四道闸门纵向排列，格内只列原文已核实数字；各行量纲不同（g / 百分比 / 成功点 /
    系数个数），刻意不做同轴条形，避免制造伪横比。右 panel：同五个冻结 tracker 在
    『参考时间尺』与『弹道时间尺』下的完成率斜率交叉，呈现排名互换；下方附决策级
    代价审计框。它把「失败先审靶子，再审策略」这一跨论文判断直接可视化。
    """
    if "target_audit_gate" not in d:
        return
    import textwrap
    from matplotlib.patches import FancyBboxPatch

    cfg = d["target_audit_gate"]
    gates = cfg["gates"]
    slope = cfg["slope"]

    fig = plt.figure(figsize=(16.5, 8.9))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.32, 0.98], wspace=0.26)
    ax = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    # 左：四道审计闸门（卡片式，逐行列出不同量纲的原文核实数字）
    ax.set_xlim(0, 10)
    ax.set_ylim(4.75, -0.55)
    ax.axis("off")
    for i, g in enumerate(gates):
        y = i * 1.14
        is_ruler = ("尺子" in g["kind"])
        accent = ORANGE if is_ruler else BLUE
        bg = "#fff7ed" if is_ruler else "#eff6ff"
        ec = "#fed7aa" if is_ruler else "#bfdbfe"
        box = FancyBboxPatch((0.06, y + 0.04), 9.88, 1.06,
                             boxstyle="round,pad=0.02,rounding_size=0.10",
                             linewidth=1.1, edgecolor=ec, facecolor=bg, alpha=0.95)
        ax.add_patch(box)
        # 注意本 panel 的 y 轴是倒置的（L1 在上），故 y 值越小越靠上
        badge = FancyBboxPatch((0.18, y + 0.34), 0.64, 0.46,
                               boxstyle="round,pad=0.02,rounding_size=0.08",
                               linewidth=0, facecolor=accent)
        ax.add_patch(badge)
        ax.text(0.50, y + 0.57, g["layer"], ha="center", va="center",
                color="white", fontsize=10, fontweight="bold")
        ax.text(0.96, y + 0.42, g["name"], ha="left", va="center",
                color=INK, fontsize=10.2, fontweight="bold")
        ax.text(0.96, y + 0.72, g["paper"], ha="left", va="center",
                color=GREY, fontsize=8.0)
        ax.text(0.96, y + 0.95, g["kind"], ha="left", va="center",
                color=accent, fontsize=8.0, fontweight="bold")
        before = textwrap.fill("未审计：" + g["before"], width=64)
        after = textwrap.fill("审计后：" + g["after"], width=64)
        ax.text(2.50, y + 0.22, before, ha="left", va="top",
                color="#9a3412" if is_ruler else "#7c2d12",
                fontsize=7.7, linespacing=1.22)
        ax.text(2.50, y + 0.66, after, ha="left", va="top",
                color=INK, fontsize=7.7, fontweight="bold", linespacing=1.22)
    ax.set_title("左：四道闸门全在「靶子侧」，没有一道靠加大策略规模", color=INK,
                 fontsize=11.3, fontweight="bold", loc="left", pad=8)

    # 右：同一执行在两把尺子下的完成率斜率交叉（仅 46197 Fig. 2(a) 口径）
    ax2.axvline(0, color=GRID, lw=1.2, zorder=1)
    ax2.axvline(1, color=GRID, lw=1.2, zorder=1)
    for it in slope:
        col = BLUE if it["label"] == "SONIC" else (ORANGE if it.get("highlight") else GREY)
        lw = 3.0 if it.get("highlight") else 1.6
        ax2.plot([0, 1], [it["ref"], it["ballistic"]], color=col, lw=lw,
                 alpha=0.92 if it.get("highlight") else 0.75, zorder=2)
        ax2.scatter([0, 1], [it["ref"], it["ballistic"]], s=68 if it.get("highlight") else 42,
                    color=col, edgecolors="white", linewidths=1.2, zorder=4)
    # 两端标签按数值贪心错位（2026-12-25 沉淀），避免 34.7/32.5 等相近值叠字
    for side, key, x_val, ha in (("left", "ref", -0.04, "right"), ("right", "ballistic", 1.04, "left")):
        ordered = sorted(slope, key=lambda it: it[key])
        placed = []
        for it in ordered:
            v = it[key]
            pos = v
            for p in placed:
                if abs(pos - p) < 3.2:
                    pos = p + 3.2
            placed.append(pos)
            col = BLUE if it["label"] == "SONIC" else (ORANGE if it.get("highlight") else INK)
            ax2.text(x_val, pos, f"{v:.1f}", ha=ha, va="center", color=col,
                     fontsize=8.5, fontweight="bold" if it.get("highlight") else "normal")
            if abs(pos - v) > 0.01:
                ax2.plot([x_val + (0.015 if side == "left" else -0.015),
                          x_val + (0.06 if side == "left" else -0.06)],
                         [pos, v], color=col, lw=0.8, alpha=0.8)
    # 部署名放最左，与数值错开
    for it in slope:
        col = BLUE if it["label"] == "SONIC" else (ORANGE if it.get("highlight") else INK)
        ax2.text(-0.58, it["ref"], it["label"], ha="left", va="center",
                 color=col, fontsize=8.2, fontweight="bold" if it.get("highlight") else "normal")
    ax2.set_xlim(-0.62, 1.30)
    ax2.set_ylim(8, 62)
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(["参考时间尺", "弹道时间尺"], fontsize=9.5, fontweight="bold", color=INK)
    ax2.set_ylabel("腾空完成率 (%)", color=INK, fontsize=9.2)
    ax2.set_title("右：只换评分尺子，前两名立刻互换", color=INK,
                  fontsize=11.3, fontweight="bold", loc="left", pad=8)
    style(ax2)
    ax2.grid(axis="x", visible=False)
    ax2.text(0.01, -0.15, cfg["swap"], transform=ax2.transAxes, color=ORANGE,
             fontsize=8.8, fontweight="bold", ha="left", va="top")
    dec = textwrap.fill(cfg["decision_box"], width=62)
    ax2.text(0.01, -0.27, dec, transform=ax2.transAxes, color=INK,
             fontsize=8.0, linespacing=1.3, ha="left", va="top",
             bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8fafc", edgecolor=GRID, lw=0.8))

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left", y=0.985)
    note = textwrap.fill(cfg["note"], width=128)
    fig.text(0.01, 0.008, note, color=INK, fontsize=7.7, linespacing=1.4)
    fig.subplots_adjust(left=0.035, right=0.985, top=0.87, bottom=0.30)
    save(fig, "18_target_audit_gate.png")


def chart_think_time_budget(d):
    """思考时间计费 × 六层预算分配图（2027-01-01 新增，第 19 类）。

    左 panel：同一 26 个确认任务、Qwen3.8、H20 k=1、S(60) 评分下，世界暂停与
    真实时钟 60 s 计费的快慢策略斜率交叉，直接呈现『思考时间不是免费变量』；
    右 panel：六篇工作把预算分别分配到时钟 / 解耦 / 权限 / 分支 / 蒸馏 / 比特
    六个层级时的原文已核实数字卡片。各行基准、指标与硬件口径不同，严禁跨行横比。
    """
    if "think_time_budget" not in d:
        return
    import textwrap
    from matplotlib.patches import FancyBboxPatch

    cfg = d["think_time_budget"]
    slope = cfg["slope"]
    axes = cfg["axes"]

    fig = plt.figure(figsize=(16.5, 8.9))
    gs = fig.add_gridspec(1, 2, width_ratios=[0.92, 1.38], wspace=0.22)
    ax = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    palette = {"orange": ORANGE, "blue": BLUE, "grey": GREY,
               "teal": TEAL, "purple": PURPLE, "pink": PINK}
    # 左：同一任务集在「暂停世界」与「真实时钟」两把尺子下的排名反转
    for it in slope:
        col = palette[it["color"]]
        is_hi = it["color"] != "grey"
        ax.plot([0, 1], [it["paused"], it["timed"]], color=col,
                lw=3.0 if is_hi else 1.7, alpha=0.92 if is_hi else 0.75, zorder=2)
        ax.scatter([0, 1], [it["paused"], it["timed"]], s=78 if is_hi else 48,
                   color=col, edgecolors="white", linewidths=1.2, zorder=4)
    for side, key, x_val, ha in (("left", "paused", -0.04, "right"), ("right", "timed", 1.04, "left")):
        ordered = sorted(slope, key=lambda it: it[key])
        placed = []
        for it in ordered:
            v = it[key]
            pos = v
            for p in placed:
                if abs(pos - p) < 0.045:
                    pos = p + 0.045
            placed.append(pos)
            col = palette[it["color"]]
            ax.text(x_val, pos, f"{v:.3f}", ha=ha, va="center", color=col,
                    fontsize=9.0, fontweight="bold" if it["color"] != "grey" else "normal")
            if abs(pos - v) > 0.001:
                ax.plot([x_val + (0.012 if side == "left" else -0.012),
                         x_val + (0.05 if side == "left" else -0.05)],
                        [pos, v], color=col, lw=0.8, alpha=0.8)
    for it in slope:
        col = palette[it["color"]]
        ax.text(-0.46, it["paused"], it["label"], ha="left", va="center",
                color=col, fontsize=8.5, fontweight="bold" if it["color"] != "grey" else "normal")
    ax.set_xlim(-0.50, 1.28)
    ax.set_ylim(0.20, 0.79)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["暂停世界\n(思考免费)", "真实时钟 60s\n(按 GPU 耗时计费)"],
                       fontsize=9.5, fontweight="bold", color=INK)
    ax.set_ylabel("S(60) 实时评分", color=INK, fontsize=9.5)
    ax.set_title("左：时钟接回来，『先想』立刻输给『直接答』", color=INK,
                 fontsize=11.3, fontweight="bold", loc="left", pad=8)
    style(ax)
    ax.grid(axis="x", visible=False)
    ax.text(0.01, -0.18, "决策效率：Slow 0.39–0.64 vs Fast·Text 0.92–1.00\n反超需 1.8–8× 更快算力或数分钟预算",
            transform=ax.transAxes, color=ORANGE, fontsize=8.6, fontweight="bold",
            linespacing=1.35, ha="left", va="top")
    ax.text(0.01, -0.34, textwrap.fill(cfg["callout"], width=44),
            transform=ax.transAxes, color=INK, fontsize=8.0, linespacing=1.3,
            ha="left", va="top",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8fafc", edgecolor=GRID, lw=0.8))

    # 右：六篇按预算分配层级排列（正轴自上而下，L1 时钟在上、L6 比特在下）
    ax2.set_xlim(0, 10)
    ax2.set_ylim(-0.12, 6.65)
    ax2.axis("off")
    for i, row in enumerate(axes):
        y = 5.45 - i * 1.08
        col = palette[row["color"]]
        bg = "#f8fafc"
        box = FancyBboxPatch((0.05, y - 0.12), 9.90, 0.98,
                             boxstyle="round,pad=0.02,rounding_size=0.10",
                             linewidth=1.0, edgecolor=GRID, facecolor=bg, alpha=0.95)
        ax2.add_patch(box)
        badge = FancyBboxPatch((0.18, y + 0.16), 0.82, 0.44,
                               boxstyle="round,pad=0.02,rounding_size=0.08",
                               linewidth=0, facecolor=col)
        ax2.add_patch(badge)
        ax2.text(0.59, y + 0.38, row["layer"], ha="center", va="center",
                 color="white", fontsize=9.6, fontweight="bold")
        ax2.text(1.18, y + 0.62, row["paper"], ha="left", va="center",
                 color=INK, fontsize=9.4, fontweight="bold")
        ax2.text(1.18, y + 0.30, "分配单位：" + row["unit"], ha="left", va="center",
                 color=GREY, fontsize=8.0)
        ax2.text(1.18, y - 0.02, textwrap.fill("实测：" + row["fact"], width=68),
                 ha="left", va="top", color=col, fontsize=8.0, linespacing=1.18,
                 fontweight="bold")
    ax2.set_title("右：同一个预算问题，被拆到六个互不等价的层级", color=INK,
                  fontsize=11.3, fontweight="bold", loc="left", pad=8)

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left", y=0.985)
    note = textwrap.fill(cfg["note"], width=130)
    fig.text(0.01, 0.008, note, color=INK, fontsize=7.6, linespacing=1.4)
    fig.subplots_adjust(left=0.035, right=0.985, top=0.87, bottom=0.30)
    save(fig, "19_think_time_budget.png")


def chart_memory_ledger_audit(d):
    """记忆索引口径 × 变速崩溃与账本修复图（2027-01-02 新增，第 20 类）。

    左 panel：arXiv:2612.50651 同一 RoboMME-Tempo 协议下标准节奏→变速节奏的
    斜率图（含两条「隔离扰动帧」对照虚线），把「时间索引把时钟误当事件」
    与「记忆接口而非感知/执行是主要失败源」同时可视化；
    右 panel：五篇工作分别把记忆建成哪一类账本及原文已核实数字卡片。
    异量纲数字严禁跨行横比。
    """
    if "memory_ledger_audit" not in d:
        return
    import textwrap
    from matplotlib.patches import FancyBboxPatch

    cfg = d["memory_ledger_audit"]
    slope = cfg["slope"]
    ledgers = cfg["ledgers"]

    fig = plt.figure(figsize=(16.8, 9.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[0.98, 1.42], wspace=0.18)
    ax = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    palette = {"orange": ORANGE, "blue": BLUE, "grey": GREY,
               "teal": TEAL, "purple": PURPLE, "pink": PINK}

    # 左：同一协议内标准节奏→变速节奏（端点标签按 min_gap 贪心错位并同色引线连回真实点）
    for it in slope:
        col = palette[it["color"]]
        ax.plot([0, 1], [it["std"], it["tempo"]], color=col,
                lw=1.7 if it["dashed"] else 3.0,
                ls="--" if it["dashed"] else "-",
                alpha=0.75 if it["dashed"] else 0.94, zorder=2)
        ax.scatter([0, 1], [it["std"], it["tempo"]], s=48 if it["dashed"] else 80,
                   color=col, edgecolors="white", linewidths=1.2, zorder=4)

    for side, key, x_val, ha in (("left", "std", -0.02, "right"), ("right", "tempo", 1.05, "left")):
        ordered = sorted(slope, key=lambda it: it[key])
        placed = []
        for it in ordered:
            v = it[key]
            pos = v
            for p in placed:
                if abs(pos - p) < 4.2:
                    pos = p + 4.2
            placed.append(pos)
            col = palette[it["color"]]
            ax.text(x_val, pos, f"{v:.2f}", ha=ha, va="center", color=col,
                    fontsize=8.9, fontweight="normal" if it["dashed"] else "bold")
            if abs(pos - v) > 0.05:
                ax.plot([x_val + (0.015 if side == "left" else -0.015),
                         x_val + (0.075 if side == "left" else -0.075)],
                        [pos, v], color=col, lw=0.8, alpha=0.85)

    # 行名按标准节奏排序错位，避免 87.81 / 44.06 两组同名标签重叠
    left_rows = sorted(slope, key=lambda it: it["std"])
    placed_lbl = []
    for it in left_rows:
        v = it["std"]
        pos = v
        for p in placed_lbl:
            if abs(pos - p) < 4.2:
                pos = p + 4.2
        placed_lbl.append(pos)
        col = palette[it["color"]]
        ax.text(-0.74, pos, it["label"], ha="left", va="center", color=col,
                fontsize=8.4, fontweight="normal" if it["dashed"] else "bold")
        if abs(pos - v) > 0.05:
            ax.plot([-0.12, -0.035], [pos, v], color=col, lw=0.8, alpha=0.85)

    ax.set_xlim(-0.78, 1.28)
    ax.set_ylim(28, 98)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["标准节奏 Std", "17 变速条件 Tempo"], fontsize=10, fontweight="bold", color=INK)
    ax.set_ylabel("成功率 (%)", color=INK, fontsize=9.5)
    ax.set_title("左：换节奏不改事件，时间索引却掉 12–18pp", color=INK,
                 fontsize=11.3, fontweight="bold", loc="left", pad=8)
    style(ax)
    ax.grid(axis="x", visible=False)
    ax.text(0.01, -0.17, "橙色实线＝时间索引/原生视频崩塌；蓝色/青色＝事件与真值参考稳定；灰色虚线＝隔离扰动帧对照",
            transform=ax.transAxes, color=GREY, fontsize=8.0, ha="left", va="top")
    ax.text(0.01, -0.30, textwrap.fill(cfg["callout"], width=52),
            transform=ax.transAxes, color=INK, fontsize=8.0, linespacing=1.3,
            ha="left", va="top",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8fafc", edgecolor=GRID, lw=0.8))

    # 右：五类账本异量纲文字卡片（不做同轴条形）
    ax2.set_xlim(0, 10)
    ax2.set_ylim(-0.10, 5.85)
    ax2.axis("off")
    for i, row in enumerate(ledgers):
        y = 4.65 - i * 1.12
        col = palette[row["color"]]
        box = FancyBboxPatch((0.05, y - 0.10), 9.90, 1.02,
                             boxstyle="round,pad=0.02,rounding_size=0.10",
                             linewidth=1.0, edgecolor=GRID, facecolor="#f8fafc", alpha=0.95)
        ax2.add_patch(box)
        ax2.add_patch(FancyBboxPatch((0.18, y + 0.40), 1.62, 0.42,
                                     boxstyle="round,pad=0.02,rounding_size=0.08",
                                     linewidth=0, facecolor=col))
        ax2.text(0.99, y + 0.61, row["kind"], ha="center", va="center",
                 color="white", fontsize=9.0, fontweight="bold")
        ax2.text(1.98, y + 0.61, row["paper"], ha="left", va="center",
                 color=INK, fontsize=9.3, fontweight="bold")
        ax2.text(1.98, y + 0.27, "记账单位：" + row["unit"], ha="left", va="center",
                 color=GREY, fontsize=7.9)
        ax2.text(1.98, y - 0.06, textwrap.fill("实测：" + row["fact"], width=84),
                 ha="left", va="top", color=col, fontsize=7.9, linespacing=1.18,
                 fontweight="bold")
    ax2.set_title("右：五类账本各记什么 · 异量纲不可跨行横比", color=INK,
                  fontsize=11.3, fontweight="bold", loc="left", pad=8)

    fig.suptitle(cfg["title"], color=INK, fontsize=15, fontweight="bold", x=0.01, ha="left", y=0.985)
    note = textwrap.fill(cfg["note"], width=132)
    fig.text(0.01, 0.008, note, color=INK, fontsize=7.6, linespacing=1.4)
    fig.subplots_adjust(left=0.035, right=0.985, top=0.87, bottom=0.31)
    save(fig, "20_memory_ledger_audit.png")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--archive", metavar="SLUG", help="把当日图表归档到 notes/<slug>/assets/charts/")
    args = ap.parse_args()
    if not DATA.exists():
        print("缺少 charts/data.json，跳过图表生成")
        return
    d = json.loads(DATA.read_text(encoding="utf-8"))
    # 生成前清空旧图（2026-12-19 进化）：assets/charts 只反映最新一期，
    # 历史笔记已各自归档到 notes/<slug>/assets/charts/，删除全局旧图不影响历史。
    # 否则昨日图表类型（如 05_metric_mismatch）会残留在今日主页。
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    for old in CHART_DIR.iterdir():
        if old.suffix in {".png", ".svg"}:
            old.unlink()
    print("生成图表:")
    for key, fn in [
        ("domain_distribution", chart_domain_distribution),
        ("success_compare", chart_success_compare),
        ("timeline", chart_timeline),
        ("radar", chart_radar),
        ("interface_ladder", chart_interface_ladder),
        ("metric_mismatch", chart_metric_mismatch),
        ("wm_insertion_map", chart_wm_insertion_map),
        ("speedup_logbar", chart_speedup_logbar),
        ("supervision_funnel", chart_supervision_funnel),
        ("metric_reversal", chart_metric_reversal),
        ("contact_clock_ladder", chart_contact_clock_ladder),
        ("rsi_gate_ruler", chart_rsi_gate_ruler),
        ("spatial_state_ladder", chart_spatial_state_ladder),
        ("embodiment_state_stack", chart_embodiment_state_stack),
        ("supervision_vs_inference", chart_supervision_vs_inference),
        ("skill_interface_stack", chart_skill_interface_stack),
        ("rl_signal_supply_map", chart_rl_signal_supply_map),
        ("target_audit_gate", chart_target_audit_gate),
        ("think_time_budget", chart_think_time_budget),
        ("memory_ledger_audit", chart_memory_ledger_audit),
    ]:
        if key in d:
            fn(d)
    if args.archive:
        dest = ROOT / "notes" / args.archive / "assets" / "charts"
        dest.mkdir(parents=True, exist_ok=True)
        # 归档前清空目标目录旧图，避免重复运行时残留失效图表（2026-12-19）
        for stale in dest.iterdir():
            if stale.suffix in {".png", ".svg"}:
                stale.unlink()
        for f in sorted(CHART_DIR.iterdir()):
            if f.suffix in {".png", ".svg"}:
                shutil.copy2(f, dest / f.name)
        print(f"  ✓ 已归档 {len(list(dest.iterdir()))} 个图表到 {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
