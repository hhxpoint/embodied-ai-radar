# 具身智能前沿雷达

<p align="center"><b>每天同步具身智能新突破 · 扎实文献支撑 · 深度思考 · 图文并茂</b><br><sub>Embodied AI / VLA / World-Action Model / Humanoid / Agentic Robotics</sub><br><sub>每日 12:00（北京时间）自动更新 · 归档见 <code>notes/</code></sub></p>

> 一手文献核对 + 论文原始主图 + 自绘分析图表 + 独立深度判断。所有数字可回溯到 arXiv 原文或官方来源。

## 数据速览

<table><tr>
<td width="50%"><img src="assets/charts/01_domain_distribution.png" alt="已收录笔记 · 按子领域分布"></td>
<td width="50%"><img src="assets/charts/02_success_compare.png" alt="同一协议内「换记忆索引口径」的增益与反例 · 七组口径各异不可横比"></td>
</tr></table>
<table><tr>
<td width="50%"><img src="assets/charts/03_paradigm_timeline.png" alt="从「按时间戳堆缓冲」到「按事件、因果与空间建账」的具身记忆范式迁移"></td>
<td width="50%"><img src="assets/charts/04_capability_radar.png" alt="本期代表工作 · 多维能力对照（定性归纳）"></td>
</tr></table>
<p align="center"><img src="assets/charts/20_memory_ledger_audit.png" alt="第 20 类 · 记忆不是容器是账本：时间索引在变速下崩塌，事件/因果索引稳住" width="78%"></p>

<sub>图表由 <code>make_charts.py</code> 生成，数据源 <code>charts/data.json</code>，每个数字可溯源至当日笔记。</sub>

## 最新一期

### [记忆不是容器，是一套带索引口径的账本：具身智能正从「时间缓冲」转向「事件与因果索引」](notes/2027-01-02-memory-event-ledger.md)

`2027-01-02` · 数据集、Benchmark 与评测 · 约 16859 字

> 今天这六篇 2026-12-30～31 提交的论文共同把「机器人记不住」从**容量问题**改判为**账本索引口径问题**：只要任务事件顺序不变、只改执行节奏，主流时间索引记忆就会掉 12.2–17.5 个百分点，而改用事件节点、按需召回、反演目标或持久 3D 空间场后，几乎不掉分甚至超过外置相机方案——具身记忆的胜负手正在从「存多少」迁移到「按什么键记账、谁有权作废旧账」。

## 全部笔记

| 日期 | 标题 | 主领域 | 字数 |
| --- | --- | --- | ---: |
| 2027-01-02 | [记忆不是容器，是一套带索引口径的账本：具身智能正从「时间缓冲」转向「事件与因果索引」](notes/2027-01-02-memory-event-ledger.md) | 数据集、Benchmark 与评测 | 16859 |
| 2027-01-01 | [思考时间要收费：具身智能的计算预算正从『统一加码』变成『按相位、权限与比特分配』](notes/2027-01-01-think-time-budget.md) | 效率与边缘部署 | 16075 |
| 2026-12-31 | [先审靶子，再训策略：人形全身控制正在从「优化能力」转向「参考动作与评分尺的合法性审计」](notes/2026-12-31-audit-the-target-humanoid.md) | 人形机器人与全身控制 | 15243 |
| 2026-12-30 | [奖励从哪来：RL 重回具身主舞台的五条信号补给线与一层权限边界](notes/2026-12-30-rl-reward-supply.md) | 视觉-语言-动作模型 (VLA) | 17686 |
| 2026-12-29 | [技能共享的单位变了：从共享权重与轨迹，到共享可重绑定的接口契约](notes/2026-12-29-skill-interface-ecosystem.md) | 技能共享与开源生态 | 16568 |
| 2026-12-28 | [世界模型到底在训练时还是推理时起作用：一场受控归因把 WAM 的收益重新定位](notes/2026-12-28-world-model-supervision-vs-inference.md) | 世界模型与世界动作模型 (WAM) | 15879 |
| 2026-12-27 | [本体作为一等状态变量：跨本体泛化开始从「抹平差异」转向「显式建模并在线调节」](notes/2026-12-27-embodiment-as-state.md) | 跨本体泛化与迁移 | 15734 |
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

共 17 篇 · 最近更新 2027-01-02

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
