# 具身智能前沿雷达

<p align="center"><b>每天同步具身智能新突破 · 扎实文献支撑 · 深度思考 · 图文并茂</b><br><sub>Embodied AI / VLA / World-Action Model / Humanoid / Agentic Robotics</sub><br><sub>每日 12:00（北京时间）自动更新 · 归档见 <code>notes/</code></sub></p>

> 一手文献核对 + 论文原始主图 + 自绘分析图表 + 独立深度判断。所有数字可回溯到 arXiv 原文或官方来源。

## 数据速览

<table><tr>
<td width="50%"><img src="assets/charts/01_domain_distribution.png" alt="01_domain_distribution"></td>
<td width="50%"><img src="assets/charts/02_success_compare.png" alt="02_success_compare"></td>
</tr></table>
<table><tr>
<td width="50%"><img src="assets/charts/03_paradigm_timeline.png" alt="03_paradigm_timeline"></td>
<td width="50%"><img src="assets/charts/04_capability_radar.png" alt="04_capability_radar"></td>
</tr></table>
<p align="center"><img src="assets/charts/07_wm_insertion_map.png" alt="07_wm_insertion_map" width="78%"></p>

<sub>图表由 <code>make_charts.py</code> 生成，数据源 <code>charts/data.json</code>，每个数字可溯源至当日笔记。</sub>

## 最新一期

### [可微世界模型插进控制回路：人形机器人全身控制的四条路线在同一周汇合](notes/2026-12-20-differentiable-wm-humanoid-control.md)

`2026-12-20` · 人形机器人与全身控制 · 约 11556 字

> 同一周里四篇论文把同一个组件——**可微世界模型**——分别插进了人形控制回路的训练想象、策略梯度、安全证书和接触残差四个位置，把"全身控制必须靠海量并行仿真加老师-学生蒸馏"的默认路线，拆成了四条成本更低、约束更显式的新路线。

## 全部笔记

| 日期 | 标题 | 主领域 | 字数 |
| --- | --- | --- | ---: |
| 2026-12-20 | [可微世界模型插进控制回路：人形机器人全身控制的四条路线在同一周汇合](notes/2026-12-20-differentiable-wm-humanoid-control.md) | 人形机器人与全身控制 | 11556 |
| 2026-12-19 | [视觉先验已经够强，卡住机器人的是那层'接口'：从 WAIM 到 Sage-DexMan 的接口层之争](notes/2026-12-19-vision-prior-action-interface.md) | 世界模型与世界动作模型 (WAM) | 10481 |
| 2026-12-18 | [动作表征才是被低估的杠杆：同一周四篇论文如何反驳『堆参数、堆数据』的具身智能默认路线](notes/2026-12-18-action-representation-lever.md) | 视觉-语言-动作模型 (VLA) | 10247 |
| 2026-12-17 | [当机器人学会写代码：Agentic Robotics 与 Harness 工程正在重塑具身智能](notes/2026-12-17-agentic-robotics-harness-rise.md) | Agentic Robotics 与 Harness | 10414 |

共 4 篇 · 最近更新 2026-12-20

## 这个仓库做什么

- **同步**：每天检索最近 7 天具身智能领域的新突破，一手来源优先（arXiv / 官方技术报告 / 开源仓库）。
- **核实**：每篇论文打开 arXiv 原文逐字核对标题、机构、日期与关键数字，拒绝编造。
- **深度**：每篇回答「发生了什么 / 为什么 / 意味着什么」，给出跨论文判断与独立观点，不是摘要翻译。
- **图文**：每篇嵌入 ≥2 张论文原始主图（arXiv 原生 PNG）+ ≥2 张自绘分析图表，图文互证。
- **去重**：维护已收录清单，同论文/同主题不重复。
- **进化**：每天把新图源/新画法/新经验沉淀进手册与脚本，仓库越跑越好。

## 目录

| 路径 | 内容 |
| --- | --- |
| [`notes/`](notes/) | 每日深度总结（含论文原图与图表，按日期） |
| [`PLAYBOOK.md`](PLAYBOOK.md) | 运行手册：选题/核实/深度思考/图文规范/去重/进化机制 |
| [`assets/charts/`](assets/charts/) | 自绘分析图表（PNG + SVG） |
| [`charts/data.json`](charts/data.json) | 图表数据源（每个数字可溯源） |
| [`fetch_paper_figs.py`](fetch_paper_figs.py) | 论文原始主图抓取工具 |
| [`make_charts.py`](make_charts.py) | 分析图表生成工具 |
| [`sync_to_github.py`](sync_to_github.py) | 校验 + 重建富图表主页 + 入库脚本 |

## 自动化

WorkBuddy automation 每天 12:00（北京时间）触发：读手册 → 选题去重 → 读一手文献 → 写总结 → 记账 → 入库 → 回读核验。

---

_本仓库内容仅供学习研究参考，引用请标注原始论文与链接。_
