#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
具身智能前沿雷达 · 入库同步脚本

用法:
    python sync_to_github.py --check   # 只校验，不推送
    python sync_to_github.py --push    # 校验 + 重建 README + git commit/push

职责:
    1. 校验 notes/*.md 的 frontmatter（date 与文件名一致、必填字段齐全）
    2. 重建 README.md 总索引（按日期倒序）与 docs/index.html（Pages 首页）
    3. git add/commit/push 到 main 分支
    4. push 失败时打印 gh api 兜底命令，不反复重试
"""
import argparse
import html
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTES = ROOT / "notes"
REPO = "hhxpoint/embodied-ai-radar"
BRANCH = "main"

REQUIRED_FIELDS = ["date", "slug", "title", "domain", "tags"]


def parse_frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return None, "缺少 frontmatter"
    fm = {}
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, None


FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.S)


def load_notes():
    notes = []
    errors = []
    for p in sorted(NOTES.glob("*.md")):
        if p.name.lower() == "readme.md":
            continue
        text = p.read_text(encoding="utf-8")
        m = FM_RE.match(text)
        if not m:
            errors.append(f"{p.name}: 缺少 frontmatter")
            continue
        fm, err = parse_frontmatter(text)
        if err:
            errors.append(f"{p.name}: {err}")
            continue
        for f in REQUIRED_FIELDS:
            if f not in fm or not fm[f]:
                errors.append(f"{p.name}: frontmatter 缺少字段 {f}")
        date_in_file = fm.get("date", "")
        m_date = re.match(r"(\d{4}-\d{2}-\d{2})", p.name)
        if not m_date:
            errors.append(f"{p.name}: 文件名必须以 YYYY-MM-DD 开头")
        elif date_in_file != m_date.group(1):
            errors.append(
                f"{p.name}: date({date_in_file}) 与文件名日期({m_date.group(1)})不一致"
            )
        body = m.group(2)
        wc = len(re.sub(r"\s", "", body))
        # 2026-12-20：抽取八段模板的「本期一句话」，让主页直接呈现当天主张
        om = re.search(r"##\s*一、本期一句话\s*\n+([^\n]+)", body)
        oneliner = om.group(1).strip() if om else ""
        if wc < 1500:
            errors.append(f"{p.name}: 正文中文字符数 {wc} 偏少（建议 ≥2500 字）")
        notes.append(
            {
                "path": p,
                "name": p.name,
                "date": date_in_file,
                "slug": fm.get("slug", ""),
                "title": fm.get("title", "").strip('"').strip("'"),
                "domain": fm.get("domain", ""),
                "tags": fm.get("tags", ""),
                "words": wc,
                "oneliner": oneliner,
            }
        )
    notes.sort(key=lambda x: x["date"], reverse=True)
    return notes, errors


DOMAIN_NAMES = {
    "D01": "视觉-语言-动作模型 (VLA)",
    "D02": "世界模型与世界动作模型 (WAM)",
    "D03": "Agentic Robotics 与 Harness",
    "D04": "人形机器人与全身控制",
    "D05": "机器人操作与灵巧手",
    "D06": "跨本体泛化与迁移",
    "D07": "具身推理与空间智能",
    "D08": "数据集、Benchmark 与评测",
    "D09": "效率与边缘部署",
    "D10": "技能共享与开源生态",
}


CHART_LABELS = {
    "01_domain_distribution": "已收录笔记 · 按子领域分布",
    "02_success_compare": "本期关键成功率 · 方法 vs 基线（口径不同不可横比）",
    "03_paradigm_timeline": "具身智能范式演进时间线",
    "04_capability_radar": "本期代表工作 · 多维能力对照（定性归纳）",
    "05_metric_mismatch": "指标背离图",
    "06_interface_ladder": "接口层消融阶梯图",
    "07_wm_insertion_map": "世界模型插入位置矩阵",
    "08_speedup_logbar": "成本裁剪倍数图",
    "09_supervision_funnel": "监督蒸馏漏斗图",
    "10_metric_reversal": "度量反转图",
    "11_contact_clock_ladder": "接触时钟阶梯：把触觉权限放在哪一层时间尺度",
    "12_rsi_gate_ruler": "RSI 的闸门与尺子：收益不是 harness 的固有属性",
    "13_spatial_state_ladder": "显式空间状态三层栈：编码已过剩，接口与持久状态才是瓶颈",
    "14_embodiment_state_stack": "本体作为一等状态变量：四层显式化增益与「更努力≠更对」对照",
    "15_supervision_vs_inference": "训练期监督 vs 推理期生成：成本—收益的极端不对称",
    "16_skill_interface_stack": "技能共享的四层接口契约：共享什么 vs 现场绑定什么",
    "17_rl_signal_supply_map": "RL 的信号补给线与权限错配：奖励从哪来，谁有权否决",
    "18_target_audit_gate": "靶子审计四道闸门 × 同一执行换尺子的排名反转",
    "19_think_time_budget": "思考时间要收费：预算从「统一加码」到「按层分配」",
    "20_memory_ledger_audit": "记忆不是容器是账本：时间索引在变速下崩塌，事件/因果索引稳住",
}


def chart_label(stem):
    """图表中文标题：优先取 data.json 当期 title，回退到静态中文名（2026-12-24 进化）。"""
    data_path = ROOT / "charts" / "data.json"
    if data_path.exists():
        try:
            d = json.loads(data_path.read_text(encoding="utf-8"))
            key_map = {
                "02_success_compare": "success_compare_title",
                "03_paradigm_timeline": "timeline_title",
                "11_contact_clock_ladder": "contact_clock_ladder",
                "12_rsi_gate_ruler": "rsi_gate_ruler",
                "13_spatial_state_ladder": "spatial_state_ladder",
                "14_embodiment_state_stack": "embodiment_state_stack",
                "15_supervision_vs_inference": "supervision_vs_inference",
                "16_skill_interface_stack": "skill_interface_stack",
                "17_rl_signal_supply_map": "rl_signal_supply_map",
                "18_target_audit_gate": "target_audit_gate",
                "19_think_time_budget": "think_time_budget",
                "20_memory_ledger_audit": "memory_ledger_audit",
            }
            k = key_map.get(stem)
            if k and k in d:
                v = d[k]
                return v.get("title", v) if isinstance(v, dict) else v
        except Exception:
            pass
    return CHART_LABELS.get(stem, stem)


def build_readme(notes):
    total = len(notes)
    latest = notes[0]["date"] if notes else "—"
    lines = []
    lines.append("# 具身智能前沿雷达")
    lines.append("")
    lines.append(
        '<p align="center"><b>每天同步具身智能新突破 · 扎实文献支撑 · 深度思考 · 图文并茂</b><br>'
        "<sub>Embodied AI / VLA / World-Action Model / Humanoid / Agentic Robotics</sub><br>"
        "<sub>每日 12:00（北京时间）自动更新 · 归档见 <code>notes/</code></sub></p>"
    )
    lines.append("")
    lines.append("> 一手文献核对 + 论文原始主图 + 自绘分析图表 + 独立深度判断。所有数字可回溯到 arXiv 原文或官方来源。")
    lines.append("")

    # 富图表区：从 assets/charts 自动发现已生成的图表
    charts_dir = ROOT / "assets" / "charts"
    chart_files = sorted(charts_dir.glob("*.png")) if charts_dir.exists() else []
    if chart_files:
        lines.append("## 数据速览")
        lines.append("")
        # 前两张并排，第3/4张并排，其余（如指标背离图）居中单列突出展示
        # 2026-12-18：首页纳入第5张「指标背离图」，它是当日最有信息量的图表
        if len(chart_files) >= 2:
            lines.append('<table><tr>')
            for cf in chart_files[:2]:
                lines.append(
                    f'<td width="50%"><img src="assets/charts/{cf.name}" alt="{chart_label(cf.stem)}"></td>'
                )
            lines.append('</tr></table>')
            rest = chart_files[2:4]
            if rest:
                lines.append('<table><tr>')
                for cf in rest:
                    lines.append(
                        f'<td width="50%"><img src="assets/charts/{cf.name}" alt="{chart_label(cf.stem)}"></td>'
                    )
                lines.append('</tr></table>')
            for cf in chart_files[4:]:
                lines.append(
                    f'<p align="center"><img src="assets/charts/{cf.name}" alt="{chart_label(cf.stem)}" width="78%"></p>'
                )
        else:
            for cf in chart_files:
                lines.append(f"![{chart_label(cf.stem)}](assets/charts/{cf.name})")
        lines.append("")
        lines.append(
            "<sub>图表由 <code>make_charts.py</code> 生成，数据源 <code>charts/data.json</code>，每个数字可溯源至当日笔记。</sub>"
        )
        lines.append("")

    lines.append("## 最新一期")
    lines.append("")
    if notes:
        n = notes[0]
        lines.append(f"### [{n['title']}](notes/{n['name']})")
        lines.append("")
        lines.append(
            f"`{n['date']}` · {DOMAIN_NAMES.get(n['domain'], n['domain'])} · 约 {n['words']} 字"
        )
        if n.get("oneliner"):
            lines.append("")
            lines.append(f"> {n['oneliner']}")
    else:
        lines.append("（暂无笔记）")
    lines.append("")
    lines.append("## 全部笔记")
    lines.append("")
    lines.append("| 日期 | 标题 | 主领域 | 字数 |")
    lines.append("| --- | --- | --- | ---: |")
    for n in notes:
        title = n["title"].replace("|", "\\|")
        lines.append(
            f"| {n['date']} | [{title}](notes/{n['name']}) | "
            f"{DOMAIN_NAMES.get(n['domain'], n['domain'])} | {n['words']} |"
        )
    lines.append("")
    lines.append(f"共 {total} 篇 · 最近更新 {latest}")
    lines.append("")
    lines.append("## 这个仓库做什么")
    lines.append("")
    lines.append(
        "- **同步**：每天检索最近 7 天具身智能领域的新突破，一手来源优先（arXiv / 官方技术报告 / 开源仓库）。"
    )
    lines.append(
        "- **核实**：每篇论文打开 arXiv 原文逐字核对标题、机构、日期与关键数字，拒绝编造。"
    )
    lines.append(
        "- **深度**：每篇回答「发生了什么 / 为什么 / 意味着什么」，给出跨论文判断与独立观点，不是摘要翻译。"
    )
    lines.append(
        "- **图文**：每篇嵌入 ≥2 张论文原始主图（arXiv 原生 PNG）+ ≥2 张自绘分析图表，图文互证。"
    )
    lines.append("- **去重**：维护已收录清单，同论文/同主题不重复。")
    lines.append("- **进化**：每天把新图源/新画法/新经验沉淀进手册与脚本，仓库越跑越好。")
    lines.append("")
    lines.append("## 目录")
    lines.append("")
    lines.append("| 路径 | 内容 |")
    lines.append("| --- | --- |")
    lines.append("| [`notes/`](notes/) | 每日深度总结（含论文原图与图表，按日期） |")
    lines.append("| [`PLAYBOOK.md`](PLAYBOOK.md) | 运行手册：选题/核实/深度思考/图文规范/去重/进化机制 |")
    lines.append("| [`assets/charts/`](assets/charts/) | 自绘分析图表（PNG + SVG） |")
    lines.append("| [`charts/data.json`](charts/data.json) | 图表数据源（每个数字可溯源） |")
    lines.append("| [`fetch_paper_figs.py`](fetch_paper_figs.py) | 论文原始主图抓取工具 |")
    lines.append("| [`make_charts.py`](make_charts.py) | 分析图表生成工具 |")
    lines.append("| [`sync_to_github.py`](sync_to_github.py) | 校验 + 重建富图表主页 + 入库脚本 |")
    lines.append("")
    lines.append("## 自动化")
    lines.append("")
    lines.append(
        "WorkBuddy automation 每天 12:00（北京时间）触发：读手册 → 选题去重 → 读一手文献 → 写总结 → 记账 → 入库 → 回读核验。"
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("_本仓库内容仅供学习研究参考，引用请标注原始论文与链接。_")
    lines.append("")
    return "\n".join(lines)


def build_index_html(notes):
    # 2026-12-18：Pages 首页加入数据速览图表区，与 README 保持一致
    charts_dir = ROOT / "assets" / "charts"
    chart_files = sorted(charts_dir.glob("*.png")) if charts_dir.exists() else []
    chart_html = ""
    if chart_files:
        cards = "\n".join(
            f'<figure><img src="../assets/charts/{cf.name}" alt="{html.escape(chart_label(cf.stem), quote=True)}">'
            f'<figcaption>{html.escape(chart_label(cf.stem))}</figcaption></figure>'
            for cf in chart_files[:5]
        )
        chart_html = (
            '<section class="charts"><h2>数据速览</h2>'
            f'<div class="grid">{cards}</div>'
            '<p class="sub">图表由 make_charts.py 生成，数据源 charts/data.json，每个数字可溯源至当日笔记。</p>'
            '</section>'
        )
    rows = []
    for n in notes:
        title = n["title"].replace("<", "&lt;").replace(">", "&gt;")
        domain = DOMAIN_NAMES.get(n["domain"], n["domain"])
        oneliner = n.get("oneliner", "").replace("<", "&lt;").replace(">", "&gt;")
        lead = f'<div class="lead">{oneliner}</div>' if oneliner else ""
        rows.append(
            f'<article class="note"><div class="meta">{n["date"]} · {domain}</div>'
            f'<h2><a href="notes/{n["name"]}">{title}</a></h2>'
            f'<div class="words">约 {n["words"]} 字</div>{lead}</article>'
        )
    body = "\n".join(rows) if rows else "<p>暂无笔记</p>"
    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>具身智能前沿雷达</title>
<style>
:root{{--bg:#0e1117;--fg:#e6edf3;--muted:#8b949e;--card:#161b22;--accent:#58a6ff;--border:#30363d}}
@media(prefers-color-scheme:light){{:root{{--bg:#fff;--fg:#1f2328;--muted:#59636e;--card:#f6f8fa;--accent:#0969da;--border:#d0d7de}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font-family:-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;line-height:1.6}}
.wrap{{max-width:820px;margin:0 auto;padding:48px 20px}}h1{{font-size:30px;margin:0 0 8px}}
.sub{{color:var(--muted);margin-bottom:40px}}.note{{border:1px solid var(--border);background:var(--card);border-radius:10px;padding:20px 22px;margin-bottom:16px}}
.note .meta{{color:var(--accent);font-size:13px;font-weight:600}}.note h2{{font-size:19px;margin:8px 0 4px}}
.note h2 a{{color:var(--fg);text-decoration:none}}.note h2 a:hover{{color:var(--accent)}}
.note .words{{color:var(--muted);font-size:13px}}.note .lead{{color:var(--fg);font-size:14px;margin-top:8px;opacity:.85}}footer{{color:var(--muted);font-size:13px;margin-top:40px;border-top:1px solid var(--border);padding-top:16px}}
.charts{{margin:32px 0 40px}}.charts h2{{font-size:20px;margin:0 0 16px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px}}
.grid figure{{margin:0;border:1px solid var(--border);background:var(--card);border-radius:10px;padding:12px;text-align:center}}
.grid figure img{{max-width:100%;height:auto;border-radius:6px}}
.grid figcaption{{color:var(--muted);font-size:12px;margin-top:8px;word-break:break-all}}
</style></head><body><div class="wrap">
<h1>具身智能前沿雷达</h1>
<p class="sub">每天同步具身智能新突破 · 扎实文献支撑 · 深度思考 · 图文并茂 · 每日 12:00 自动更新</p>
{chart_html}
<h2>全部笔记</h2>
{body}
<footer>共 {len(notes)} 篇 · 内容仅供学习研究参考，引用请标注原始论文与链接。</footer>
</div></body></html>
"""


def git(*args, check=True):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode != 0:
        print(f"[git] 命令失败: git {' '.join(args)}")
        print(r.stdout.strip())
        print(r.stderr.strip())
        sys.exit(1)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只校验")
    ap.add_argument("--push", action="store_true", help="校验+重建索引+推送")
    args = ap.parse_args()
    if not args.check and not args.push:
        ap.print_help()
        sys.exit(0)

    NOTES.mkdir(exist_ok=True)
    notes, errors = load_notes()
    if errors:
        print("== 校验未通过 ==")
        for e in errors:
            print("  ✗", e)
        sys.exit(1)
    print(f"== 校验通过：{len(notes)} 篇笔记，全部字段与日期一致 ==")

    readme = build_readme(notes)
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "index.html").write_text(build_index_html(notes), encoding="utf-8")
    print("== 已重建 README.md 与 docs/index.html ==")

    if args.push:
        git("add", "-A")
        status = git("status", "--porcelain")
        if not status.stdout.strip():
            print("== 无改动，跳过提交 ==")
            return
        msg = f"daily: sync {notes[0]['date']} - {notes[0]['slug']}"
        git("commit", "-m", msg)
        r = git("push", "origin", BRANCH, check=False)
        if r.returncode != 0:
            print("== git push 失败，改用 gh api 兜底脚本 ==")
            print(r.stderr.strip())
            print("请运行: python gh_push.py  （逐文件走 Contents API，新增/更新/二进制自动处理）")
            sys.exit(2)
        print("== 已推送到 %s/%s ==" % (REPO, BRANCH))


if __name__ == "__main__":
    main()
