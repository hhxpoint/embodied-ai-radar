# 具身智能前沿雷达

<p align="center"><b>每天同步具身智能新突破 · 扎实文献支撑 · 深度思考 · 图文并茂</b><br><sub>Embodied AI / VLA / World-Action Model / Humanoid / Agentic Robotics</sub><br><sub>每日 12:00（北京时间）自动更新 · 归档见 <code>notes/</code></sub></p>

> 一手文献核对 + 论文原始主图 + 自绘分析图表 + 独立深度判断。所有数字可回溯到 arXiv 原文或官方来源。

## 数据速览

<table><tr>
<td width="50%"><img src="assets/charts/01_domain_distribution.png" alt="已收录笔记 · 按子领域分布"></td>
<td width="50%"><img src="assets/charts/02_success_compare.png" alt="显式空间状态接入后的成功率增益 · 六组均为各文自身协议内基线→方法（不可横比）"></td>
</tr></table>
<table><tr>
<td width="50%"><img src="assets/charts/03_paradigm_timeline.png" alt="具身空间智能范式演进 · 从专用深度估计到「可度量的显式空间状态」"></td>
<td width="50%"><img src="assets/charts/04_capability_radar.png" alt="本期代表工作 · 多维能力对照（定性归纳）"></td>
</tr></table>
<p align="center"><img src="assets/charts/13_spatial_state_ladder.png" alt="第 13 类 · 显式空间状态三层栈：能力已过剩，接口与持久状态才是瓶颈" width="78%"></p>

<sub>图表由 <code>make_charts.py</code> 生成，数据源 <code>charts/data.json</code>，每个数字可溯源至当日笔记。</sub>

## 最新一期

### [空间能力已经过剩，卡点在那层状态：五篇工作把具身空间智能拆成编码、接口与记忆三层](notes/2026-12-26-explicit-spatial-state.md)

`2026-12-26` · 具身推理与空间智能 · 约 17765 字

> 2026 年 12 月 23–24 日提交的五篇工作，第一次把「具身空间智能」拆成可分别审计的三层——**L1 度量编码、L2 显式几何接口、L3 持久化空间记忆**——并给出同一个反直觉结论：通用 VLM 的单图公制度量编码已经超过五个专用深度模型（GPT-6.3 Astra [Max] AbsRel 0.0824、δ₁ 92.95% vs 最强专用模型 DA3 的 0.1615、74.08%），真正决定任务成败的不再是「看得准不准」，而是**空间信息以什么显式状态形式、由哪一层时钟与权限接入动作和记忆**：给策略直接多喂几何只涨 +4.5pp，加时间戳反而掉 −8.2pp，而把几何变成 SE(3) 关键帧、actor–target 关系或事件链接的实例历史，同一协议内增益可达 +38 至 +55pp。

## 全部笔记

| 日期 | 标题 | 主领域 | 字数 |
| --- | --- | --- | ---: |
| 2026-12-26 | [空间能力已经过剩，卡点在那层状态：五篇工作把具身空间智能拆成编码、接口与记忆三层](notes/2026-12-26-explicit-spatial-state.md) | 具身推理与空间智能 | 17765 |
| 2026-12-25 | [练习场写出的程序，走出练习场还灵吗：五篇工作给 RUA 的递归自我改进搭起迁移考场](notes/2026-12-25-rua-self-improvement-transfer.md) | Agentic Robotics 与 Harness | 24827 |
| 2026-12-24 | [让接触成为一等公民：五篇同日工作正在为具身操作重写感知、表征、控制与时钟](notes/2026-12-24-contact-first-class.md) | 机器人操作与灵巧手 | 17193 |
| 2026-12-23 | [100% 成功率之后：具身智能开始为『后果』而不是『动作误差』记账](notes/2026-12-23-consequence-over-action-error.md) | 数据集、Benchmark 与评测 | 18934 |
| 2026-12-22 | [把人类视频编译成机器人动作：五个抽象层，一场关于『监督信号该长什么样』的静默分歧](notes/2026-12-22-human-video-supervision.md) | 数据集、Benchmark 与评测 | 12520 |
| 2026-12-21 | [省掉哪一半：世界动作模型推理栈上的四条成本裁剪路线](notes/2026-12-21-wam-inference-stack-efficiency.md) | 效率与边缘部署 | 11034 |
| 2026-12-20 | [可微世界模型插进控制回路：人形机器人全身控制的四条路线在同一周汇合](notes/2026-12-20-differentiable-wm-humanoid-control.md) | 人形机器人与全身控制 | 11556 |
| 2026-12-19 | [视觉先验已经够强，卡住机器人的是那层'接口'：从 WAIM 到 Sage-DexMan 的接口层之争](notes/2026-12-19-vision-prior-action-interface.md) | 世界模型与世界动作模型 (WAM) | 10481 |
| 2026-12-18 | [动作表征才是被低估的杠杆：同一周四篇论文如何反驳『堆参数、堆数据』的具身智能默认路线](notes/2026-12-18-action-representation-lever.md) | 视觉-语言-动作模型 (VLA) | 10247 |
| 2026-12-17 | [当机器人学会写代码：Agentic Robotics 与 Harness 工程正在重塑具身智能](notes/2026-12-17-agentic-robotics-harness-rise.md) | Agentic Robotics 与 Harness | 10414 |

共 10 篇 · 最近更新 2026-12-26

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
