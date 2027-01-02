---
date: 2027-01-02
slug: memory-event-ledger
title: "记忆不是容器，是一套带索引口径的账本：具身智能正从「时间缓冲」转向「事件与因果索引」"
domain: D08
tags: [具身记忆, Benchmark与评测, 长时序操作, VLA, 时间捷径, 空间记忆]
papers:
  - "arXiv:2612.50651"
  - "arXiv:2612.48606"
  - "arXiv:2612.49986"
  - "arXiv:2612.49995"
  - "arXiv:2612.50648"
  - "arXiv:2612.49708"
verified: true
---

## 一、本期一句话

今天这六篇 2026-12-30～31 提交的论文共同把「机器人记不住」从**容量问题**改判为**账本索引口径问题**：只要任务事件顺序不变、只改执行节奏，主流时间索引记忆就会掉 12.2–17.5 个百分点，而改用事件节点、按需召回、反演目标或持久 3D 空间场后，几乎不掉分甚至超过外置相机方案——具身记忆的胜负手正在从「存多少」迁移到「按什么键记账、谁有权作废旧账」。

## 二、本期主线

过去两年，长时序操作（long-horizon manipulation）的主流解法是把历史塞给策略：帧采样 + 时间戳调制、原生长视频上下文、全观察历史，或者干脆增大 VLA 的记忆窗口。这套做法隐含一个从未被认真检验的前提——**任务事件的顺序与节奏可以分开，时间戳近似等于事件索引**。只要评测基准的固定执行节奏不变，这个近似就一直是「免费且好用」的：策略可以从时间戳读出「第几步该做什么」，而不必真正理解「哪个事件已经发生」。

2026 年 12 月 30–31 日这批工作从四个方向同时把这个前提撬开了：

- **评测侧先造尺子**：RoboMME-Tempo（2612.50651）在保持事件顺序与脚本进度不变的前提下，只扰动墙钟节奏（等待 1–120 s、速度 0.25×–2×、卡顿 0.1–2.0 s），16 个任务 × 17 个条件 × 每条件 320 回合，把「时钟捷径」直接照出来；
- **训练侧反演账本**：MEMI（2612.48606）指出记忆不像动作那样可直接观测，人写摘要或关键帧作为训练目标可能是次优的，于是从示范动作**反向推断**支撑这些动作所需的记忆，用充分性 / 可预测性 / 必要性三约束定解；
- **系统侧重建索引**：OnCue（2612.49986）用「语言进度 + 子任务索引」按需取回历史视觉证据，MemoWrist（2612.49995）把短暂腕部扫描焙成持久 3D 空间记忆，TaskJev（2612.50648）把执行监控做成有界窗口 + 递归压缩的流式账本；
- **目标侧检验作废**：RoGE（2612.49708）把「用户改主意」与「环境变化」交叉，追问的正是账本里最难的一步——**哪些已经记下的进度必须被作废**。

把这六篇放在同一天读，不是因为它们都叫「memory」，而是因为它们从不同位置回答同一个工程问题：**当世界和目标都不再按固定节拍运行时，机器人靠什么确定「现在这笔账该记在哪个事件名下」**。

## 三、文献卡片

### 1. RoboMME-Tempo: Benchmarking and Mitigating Temporal Shortcuts in Robotic Memory

- **arXiv**：[2612.50651](https://arxiv.org/abs/2612.50651) ｜ **提交日期**：2026-12-31
- **作者与机构**：Xuji Zhang（原文仅给作者邮箱 `zhangxuji@mail.ustc.edu.cn`，未设正式单位栏，不作机构推测）
- **项目主页 / 代码**：未见本工作专有项目页或代码仓库；正文引用公开基准 [RoboMME Leaderboard](https://robomme.github.io/leaderboard.html) 与 [GR-SAC](https://github.com/zhudongwork/GR-SAC)
- **一句话定位**：第一个系统扰动「执行节奏而保持事件语义」的记忆基准，并用对照实验把失败源精确定位到记忆接口。
- **核心方法**：在 16 个 RoboMME 任务上构造等待（1–120 s）、速度缩放（0.25×/2×）、卡顿（0.1–2.0 s）与组合四类 17 个时序条件，任务事件顺序与脚本进度对齐到已执行进度 u(t)，评测 8 个已发表系统（含无记忆 π0.5、时间索引 FrameSamp+Modul、变化剪枝 TokenDrop+Modul、循环 TTT+Expert、符号 GroundSG+QwenVL、关键帧 MemER、5.71B 原生视频 SimpleMemVLA、GroundSG+Oracle 参考）。提出 Time-Decoupled State Graph（TDSG）：把记忆表示为任务状态图上的离散节点，用**不接受时间戳与视频片段**的两帧视觉裁判（Qwen3-VL-4B LoRA）推进状态转移，快照按节点索引而非时间索引。
- **关键数字（来源：arXiv 摘要 / Table 2 / §6）**：
  - 每行 320 base ep × 17 条件 = 5,440 回合，12 行共 64,320 个独立回合；部件消融覆盖 59,840 回合（正文）
  - FrameSamp+Modul 标准 44.06% → Tempo 31.86%（下降 12.21pp，原文）；隔离扰动帧对照 44.06% → 42.93%（仅 −1.13pp，Table 2）
  - SimpleMemVLA (5.71B) 87.81% → 70.29%（下降 17.52pp，原文）；隔离扰动帧对照 87.81% → 87.52%（仅 −0.29pp，Table 2）
  - GroundSG+Oracle 参考 81.56% → 81.60%（−0.04pp，Table 2）；MemER 39.69% → 41.04%（−1.35pp，Table 2）
  - 过滤或重定时被扰动的记忆输入分别恢复 +11.07pp 与 +17.23pp（正文 §4.2）
  - TDSG 标准 65.94% → Tempo 64.39%（T/S = 97.7%，原文报告降 1.54pp）；把 FrameSamp+Modul 的 Tempo 31.86% 提到 64.39%（摘要）；在 120 s 等待 / 0.25× 慢速 / 组合三档分别超 SimpleMemVLA +36.9 / +29.1 / +14.7pp（正文，尽管 SMVLA 总体均值 70.29% 仍更高）
  - 标准 800 回合 RoboMME：TDSG 67.13% vs 复现 FrameSamp+Modul 46.38%（+20.65pp 于 799 匹配回合，正文）；同骨干超过各基线 21.46–32.54pp

![RoboMME-Tempo 原文 Figure 3：等待时长、速度缩放与卡顿三种扰动下各记忆系统的成功率曲线；时间索引 FrameSamp+Modul 与原生视频 SimpleMemVLA 随扰动强度陡降，而 GroundSG+Oracle 与 TDSG 保持稳定，证明失败集中在记忆接口而非感知或动作执行。图源：arXiv:2612.50651 原文 Figure 3](assets/2612.50651__fig2.png)

### 2. MEMI: Reverse-Engineering What Robots Should Remember

- **arXiv**：[2612.48606](https://arxiv.org/abs/2612.48606) ｜ **提交日期**：2026-12-30
- **作者与机构**：Sooyoung Ryu、Yinpei Dai、Yilun Du、Chelsea Finn、Yuejiang Liu；Seoul National University / University of Michigan / Harvard University / Stanford University（arXiv HTML 首页逐字）
- **项目主页 / 代码**：HTML 未见本工作专有项目页或代码仓库；正文引用 [RoboMME Leaderboard](https://robomme.github.io/leaderboard.html)
- **一句话定位**：把「机器人该记什么」从人工规定改写为从示范动作反演的逆问题。
- **核心方法**：记忆不像动作那样可直接观测，因此人工摘要 / 模型生成关键帧作为训练目标未必最优。MEMI 从完整示范的观测—动作序列倒推每一步需要保留的记忆，以三条原则约束这个欠定问题：充分性（足以复现示范动作）、可预测性（能从经验稳定重建）、必要性（排除与下游动作无关的信息）。实现上用两个推理模型角色：标注器 α_φ 从完整示范推断记忆目标，策略 π_θ 由上一时刻记忆与当前观测更新记忆并预测动作；用预测误差迭代联合优化两套 prompt。
- **关键数字（来源：arXiv 摘要 / §4.1 / Table 1）**：
  - 覆盖 16 个 RoboMME、5 个 MIKASA-Robo 与 2 个真机任务（摘要）
  - GPT-6 Astra 在 RoboMME 上端到端 97.0%（无底层控制器），从仅优化策略 prompt 的 89.9% 提升（派生 +7.1pp，正文 §4.1）；配真值底层控制器达 99.4%（摘要）
  - 仅 5 轮 prompt 精化后，Claude Haiku 5.5 作为高层规划器在 RoboMME 达人类水平（正文 §4.1，原文未给精确数值，不引用具体分数）
  - 真机 TrackCube / DrawPattern 各 10 回合：FullHist 2/10 + 0/10 = 2/20，Init 4/10 + 7/10 = 11/20，**MEMI 7/10 + 10/10 = 17/20**（Table 1；摘要表述为 55% → 85%）

![MEMI 原文 Figure 2：左侧前向策略学习用给定记忆标注 m̃ 逐步更新记忆并预测动作；右侧逆向记忆建模由整段示范的观测与动作反推每一步真正需要的记忆 m̃，把不可观测的记忆变成可由三约束定解的训练目标。图源：arXiv:2612.48606 原文 Figure 2](assets/2612.48606__fig1.png)

### 3. Remember What Matters: On-Demand Memory for Long-Horizon Robotic Manipulation（OnCue）

- **arXiv**：[2612.49986](https://arxiv.org/abs/2612.49986) ｜ **提交日期**：2026-12-31
- **作者与机构**：Yaoting Huang、Yifu Yuan、Yue Wang、Yutong Li、Shuoheng Zhang、Hongyao Tang、Pengyi Li、Yi Ma、Yan Zheng、Jiangye Hao；Tianjin University（arXiv HTML 首页脚注逐字）
- **项目主页 / 代码**：[github.com/quark404/OnCue](https://github.com/quark404/OnCue)；[huggingface.co/QwQ2/OnCue](https://huggingface.co/QwQ2/OnCue)（HTML 元数据与正文）
- **一句话定位**：用「语言记进度、子任务索引取视觉证据」把全历史灌入改成按需召回。
- **核心方法**：分层记忆框架——语言描述记录任务进度，子任务索引寻址对应阶段的历史视觉记忆，场景级 / 物体级记忆分别保留布局、外观与位置。高层 Planner 生成当前子任务、挑选相关已完成阶段做视觉记忆检索，并预测当前观测中任务相关物体的边界框以备将来存储；完成分类器监测子任务结束并触发语言 + 视觉记忆更新；低层执行器把当前图像、子任务、召回视觉记忆一起送入 VLA（原文 Figure 2 给出 Qwen3-VL-4B-Instruct + Diffusion Transformer 实现）。
- **关键数字（来源：arXiv 摘要 / §1 / §4.1）**：
  - RMBench 平均成功率 84.0%，超过最强基线 16.2pp（摘要）；RoboTwin-MeM 95.8%，超过最强基线 19.8pp（摘要）
  - RMBench Press Button 任务：主要需要阶段与计数信息的语言记忆，OnCue 把成功率从 3% 提到 87%（派生 +84pp，正文 §1 / §4.1）
  - 两个真机平台三项多阶段任务平均成功率 88.3%（摘要）
  - 消融：去掉视觉记忆、仅保留语言记忆时对应任务跌回 3%，说明语言账本不能替代视觉证据（正文 §1）

![OnCue 原文 Figure 2：高层 Planner 依全局目标、观测与语言记忆输出子任务、相关阶段索引与物体框，再从任务记忆（VLM 编码）与物体记忆（Fourier + DINOv3）按需检索并注入 VLA，完成分类器闭环更新记忆。图源：arXiv:2612.49986 原文 Figure 2](assets/2612.49986__fig2.png)

### 4. MemoWrist: Spatial Memory for Real-Time Robot Manipulation with a Single Wrist Camera

- **arXiv**：[2612.49995](https://arxiv.org/abs/2612.49995) ｜ **提交日期**：2026-12-31
- **作者与机构**：Hsuan-I Ho、Yu-Chiang Frank Wang（NVIDIA）；Can Zhang、GimHee Lee（NUS）（arXiv HTML 首页逐字）
- **项目主页 / 代码**：[memowrist.github.io](https://memowrist.github.io)（摘要与 HTML）；HTML 未见本工作专有代码仓库，正文引用 [InternManip](https://github.com/InternRobotics/InternManip)
- **一句话定位**：用一次约 30 秒腕部扫描建立持久 3D 空间记忆，让单腕相机在看不见目标时仍能按位置行动。
- **核心方法**：执行前用单腕 RGB-D 相机做短扫描，沿扫描轨迹重建 3D 空间记忆 M 并渲染为 BEV 记忆图；VLA 骨干把当前腕部 RGB、语言指令与 BEV 记忆拼接，几何感知骨干另接腕部与记忆 pointmap 及机器人状态；时间对齐执行控制器把推理与运动重叠，按 15 Hz 命令率执行并把每个动作块锚定到观测时刻。记忆作为即插即用输入适配 π0.5 与 PointmapVLA；另建 LIBERO-RAND、Glyph、VegiReal2Sim 三个随机布局基准。
- **关键数字（来源：arXiv 摘要 / Table 1 / Table 2 / Table 5 / §2.3）**：
  - FR3 + RTX 4090 实测执行率 π0.5 14.6 Hz、PointmapVLA 14.8 Hz，命令率 15 Hz（Table 1 / §2.3）
  - 真机 30 个未见布局：腕部 π0.5 基线 56.7% → MemoWrist(π0.5) 93.3%（派生 +36.6pp），MemoWrist(PointmapVLA) 96.7%（Table 5 / 摘要）
  - LIBERO-RAND（5 seeds）Easy：MemoWrist(π0.5) 92.0±2.4 vs 腕部+外置相机 π0.5 88.4±5.9；Hard：70.4±6.2 vs 腕部 π0.5 6.8±3.9（派生 +63.6pp）、腕部+外置相机 73.6±8.8（Table 2）
  - 环境变化地板高度 ±8 cm：MemoWrist(π0.5) 85.0±2.1 vs 腕部+外置相机 π0.5 71.0±2.5；外置相机视角旋转 45°：88.4±3.6 vs 36.0±4.2（Table 2）
  - PointmapVLA 骨干 LIBERO-RAND Easy 96.8±1.1 / Hard 85.2±3.0 / ±8 cm 86.2±2.6 / 45° 97.2±1.1（Table 2）

![MemoWrist 原文 Figure 3：单腕相机约 30 s 扫描重建 3D 空间记忆 M，渲染成 BEV 记忆图与可选 pointmap 一并送入 VLA 骨干，与实时腕部 RGB、指令共同预测动作块并以 15 Hz 执行。图源：arXiv:2612.49995 原文 Figure 3](assets/2612.49995__fig1.png)

### 5. TaskJev: Streaming Execution Monitoring for Hierarchical Robotic Agents

- **arXiv**：[2612.50648](https://arxiv.org/abs/2612.50648) ｜ **提交日期**：2026-12-31
- **作者与机构**：Jingqiu Wu、Lei Yao、Yirui Zhou、Lap-Pui Chau（The Hong Kong Polytechnic University, Hong Kong, China）；Yi Wang（China Telecom Singapore Innovation Research Institute, Singapore）（arXiv HTML 首页脚注逐字）
- **项目主页 / 代码**：HTML 未见本工作专有仓库；关联 [OmniJev](https://github.com/tinnel123666888/OmniJev) 与 [JEV-27B-VL](https://huggingface.co/autotrust/JEV-27B-VL)
- **一句话定位**：把分层智能体「周期性问 VLM 进度」换成常驻流式验证器，用有界窗口 + 递归压缩管住长时序账本。
- **核心方法**：基于已有机器人操作数据训练流式验证器，从视觉历史连续评估「继续执行 / 子目标完成 / 失败干预」，可靠区分 Wait、Success、Failure 三态。长上下文上保留近期细节在有界注意力窗口内，对更早状态做递归压缩形成持久缓存 (S, C, K, V)；以 1 Hz 采样、3 s 预热，连续两次判断概率 ≥ 0.8 时触发子目标推进或 VLM 重规划。
- **关键数字（来源：arXiv 摘要 / Table II / Table III）**：
  - LIBERO-10：周期 VLM 监控 84.33% → Agent+TaskJev 90.67%（派生 +6.34pp），VLM 调用 14.55 → 7.84 次/模拟分钟（派生 −46.1%，Table II）
  - RoboVoLo：部分分 42.34% → 50.02%、完整成功率 24.17% → 28.75%，VLM/min 7.22 → 5.31（Table II）
  - RoboCerebra：部分分 75.7% → 77.6%，VLM/min 7.80 → 3.25（Table II）
  - AgileX Piper 真机三任务各 30 回合：Agent+TaskJev 21.11%（19/90）vs Agent 13.33%（12/90），原文称相对提升 58.3%；成功回合墙钟 142.26 s vs 227.92 s，VLM 调用 4.58 vs 7.58 次/回合（Table III）

![TaskJev 原文 Fig. 2：VLM 编排器下方的 TaskJev 以带时间戳观测更新持久缓存 (S,C,K,V)，其中 S 为压缩历史上下文；每次判断以临时副本送入 MSO 头输出 Wait/Success/Failure 概率 p_t，驱动子目标切换与重规划。图源：arXiv:2612.50648 原文 Fig. 2](assets/2612.50648__fig1.png)

### 6. RoGE: Benchmarking Robot Adaptation in a Changing World

- **arXiv**：[2612.49708](https://arxiv.org/abs/2612.49708) ｜ **提交日期**：2026-12-31
- **作者与机构**：Xuanya Zhu、Feifan Song、Wenqing Wang、Xiatian Zhu（University of Surrey）；Haosen Yang（Imperial College London）；Da Li（University of York）（arXiv HTML 首页逐字）
- **项目主页 / 代码**：[12xyzz.github.io/RoGE](https://12xyzz.github.io/RoGE/)；[github.com/12xyzz/RoGE](https://github.com/12xyzz/RoGE)（HTML 正文）
- **一句话定位**：从机器人自己的执行前缀分叉，交叉「目标是否修订 × 环境是否变化」，专测哪些旧账必须作废。
- **核心方法**：在 RoboCasa365 上从每个系统自身执行的共享前缀 τ 分叉，把原始 / 修订目标与三类环境条件（无变化、干扰型变化、便利型变化）交叉，评估目标理解、环境感知与「目标 × 环境联合适配」。用动作回放与受控 oracle 实验区分执行误差与「没响应变化」的能力缺陷。
- **关键数字（来源：arXiv 摘要 / §4.1 / §5.1 / §5.2 / Table 5）**：
  - 36 个厨房任务设置、540 个配置、3,240 次试验、1,080 次联合变化（原文 Figure 1 / §5）
  - Oracle 校验：Full oracle 100%；目标噪声 σ=60 mm 降到 54.65%；忽略目标更新 50%、忽略环境变化 58.33%、选择性回放 77.31%（§4.1 Table）
  - 总体成功率：最强 VLA PRTS 15.74%，最强 WAM Awomo-0.5I 16.20%，Agentic 系统 HexaShell 41.20%；HexaShell 在 36 个配置共耗约 5M token、修订目标下平均 6.63 s 做出首个决策（§5.1）
  - 仅取 B0 成功前缀：16 个 VLA / WAM 中有 12 个「环境变化 vs 目标修订」成功率差超过 50pp；PRTS 与 Awomo-0.5I 环境变化下 90% / 75%，目标修订下均仅 20%；HexaShell 为 80.8% vs 69.2%（§5.2 / Figure 3）
  - 匹配覆盖的 17 个设置中联合分支 Joint 成功：PRTS 13/34、Awomo-0.5I 5/34、HexaShell 24/34（Table 5）

![RoGE 原文 Figure 1：从共享执行前缀出发交叉目标与环境条件（以炉灶旋钮为例），同一环境变化在不同目标下可分别为干扰或便利；下方给出目标理解、目标—环境联合适配、环境感知三维度与 36 设置 / 3,240 试验 / 1,080 联合变化的规模。图源：arXiv:2612.49708 原文 Figure 1](assets/2612.49708__fig1.png)

## 四、横向对照

| 工作 | 记忆/账本单位 | 索引键 | 是否改底层权重 | 评测规模与真机证据 | 实时性与成本 | 关键证据定位 |
| --- | --- | --- | --- | --- | --- | --- |
| RoboMME-Tempo / TDSG (2612.50651) | 任务状态图离散节点 + 节点索引快照 | 事件节点（无时间戳） | 不重训基线；TDSG 用 Qwen3-VL-4B LoRA 裁判 | 16 任务 × 17 时序条件、64,320 回合；纯仿真 | 两帧视觉裁判，未报端到端 Hz | 节奏扰动下 Oracle −0.04pp、时间索引 −12.2～−17.5pp |
| MEMI (2612.48606) | 由动作反演的文本记忆字段 | 充分性 / 可预测性 / 必要性 | 不训权重，联合迭代标注器与策略 prompt | 16 RoboMME + 5 MIKASA + 2 真机任务（17/20） | 未报延迟；依赖 GPT-6 Astra 等推理模型 | 全历史 FullHist 真机 2/20 反低于 Init 11/20 |
| OnCue (2612.49986) | 语言进度 + 场景/物体级视觉记忆 | 子任务索引 + 物体框 | Qwen3-VL-4B-Instruct + DiT 执行器实现 | RMBench / RoboTwin-MeM；两平台真机 88.3% | 未报墙钟 Hz；按需检索减少无关视觉注入 | Press Button 仅语言 3% → 语言+视觉 87% |
| MemoWrist (2612.49995) | 扫描重建的持久 3D 空间记忆（BEV + pointmap） | 机器人基座 XYZ 空间坐标 | 微调 VLA 骨干（π0.5 / PointmapVLA） | LIBERO-RAND / Glyph / VegiReal2Sim；真机 30 布局 | 15 Hz 命令率，实测 14.6–14.8 Hz；约 30 s 扫描 | 真机 93.3% vs 腕部 56.7%；环境 ±8 cm 85.0% vs 外置相机 71.0% |
| TaskJev (2612.50648) | 有界窗口 + 递归压缩的流式验证缓存 | Wait / Success / Failure 三态 + 子目标 | 训练专用验证器，冻结共享 π0.5 与 Qwen-3.8-Max 规划器 | RoboVoLo / LIBERO-10 / RoboCerebra；Piper 真机 90 回合 | 1 Hz 判断；历史增长时评分延迟近似恒定 | LIBERO-10 VLM/min 14.55→7.84，真机 13.33→21.11% |
| RoGE (2612.49708) | 执行前缀 × 目标 × 环境的分叉账本 | 当前目标 + 环境状态 | 不改权重，系统级评测 17 个冻结模型 | 36 设置 / 3,240 试验；RoboCasa365 仿真 | HexaShell 首次决策 6.63 s、约 5M token | 12/16 VLA/WAM 目标修订比环境变化掉 >50pp |

## 五、深度解读

### 把六篇摘要删掉之后，真正站得住的判断是什么

![自绘分析图表 · 第 20 类：同一 RoboMME-Tempo 协议下的标准→变速斜率对照与五类记忆账本分工卡片](assets/charts/20_memory_ledger_audit.png)

上图左 panel 是全篇最硬的一块证据：同一批冻结策略、同一组任务，只把「墙钟怎么走」改掉，FrameSamp+Modul 掉 12.21pp、SimpleMemVLA 掉 17.52pp；但只要把被扰动的记忆帧隔离掉，两者立刻回到 42.93% 与 87.52%，而 GroundSG+Oracle 从头到尾只动 −0.04pp。这构成一段排除法推理：**感知输入会变的帧被拿掉后性能就恢复，说明策略本体没坏、动作头没坏、环境物理没变，坏的是「记忆接口把哪一帧对应到哪一个任务状态」这条映射**。换句话说，时间索引记忆在标准基准上拿到的高分，有相当一部分是在读时钟而不是在读事件——基准的固定节拍替它把「事件对齐」这份活免费干了。

右 panel 的五类账本则展示了修复路径的分工：TDSG 解「事件键」，MEMI 解「该记什么」，OnCue 解「什么时候取哪一页」，MemoWrist 解「不在视野里的东西存在哪」，TaskJev 解「账本增长时如何有界压缩」。它们不是同一个模块的五个竞品，而是同一套记账系统里五个不同层次的操作。

#### 1. 第一性追问：为什么是现在，而不是两年前

这件事现在成立，至少需要三个条件同时汇合，缺一个都只是论文里的边角观察：

**条件一：VLA 的「单步视觉—动作映射」已经越过阈值，剩余失败集中迁移到非马尔可夫状态记账。** RoboMME-Tempo 的无记忆 π0.5 基线在标准与变速下分别只有 15.94% 与 16.97%，几乎不受节奏影响；MEMI 中 GPT-6 Astra 配真值底层控制器能到 99.4%。两端同时说明，当下限制长时序成功的既不是底层控制精度，也不是视觉识别，而是「上一步到底发生了什么、这一步还作不作数」的账本。只有当单步能力足够强，把记忆接口单独拎出来做受控扰动才可能有干净的归因。

**条件二：评测开始系统扰动与时间语义无关的 nuisance 变量。** 过去基准改变的是物体数量、光照、布局或指令扰动，这些变化本身就要求行为改变，因而无法区分「没看懂变化」和「靠时钟抄捷径」。RoboMME-Tempo 的关键设计是**保持事件顺序与脚本进度不变，只改墙钟**，RoGE 则反过来**保持共享前缀不变，只交叉目标与环境**。两者一静一动，才把「记忆口径」从混杂因素里分离出来成为可测变量。

**条件三：推理模型与大规模示范数据让「反演不可观测量」第一次可解。** 记忆之所以长期依赖人工摘要或关键帧，是因为它不像动作那样有监督标签。MEMI 能用标注器 + 策略双角色、靠预测误差迭代联合精化 prompt，前提是推理模型已具备从整段轨迹反推隐含状态的能力，且 RoboMME / MIKASA 这类带状态依赖的任务集足够密集。没有这个条件，「从动作反演记忆」只能停留在方法论口号。

#### 2. 跨论文综合判断：单看任何一篇都看不到的三处暗线

**暗线 A：MEMI 的 97.0% 与 RoboMME-Tempo 的「记忆是主要失败源」并不矛盾，反而互为边界。** 表面看，MEMI 用 GPT-6 Astra 已把 RoboMME 推到 97.0%（无控制器）/ 99.4%（有控制器），「几乎解完了」；而 TDSG 在同一基准上只有 67.13%。但如果把两者读成「谁更强」就错了：MEMI 的解法是把记忆建模压到强推理模型的 prompt 与文本字段里，代价是每个决策都调用前沿推理模型；TDSG 解的是**在固定 Qwen3-VL-4B LoRA 裁判 + π0.5 这类轻量执行器条件下，如何把记忆接口做成不依赖前沿推理规模也能抗变速**。前者用模型能力绕开了接口脆弱性，后者用显式结构修补接口本身。把它们并列，才能看清今日具身记忆的真实取舍：**要么用推理算力买通用性，要么用事件结构买稳定性，二者并非同一条缩放曲线上的两点**。

**暗线 B：「多给历史」在两篇论文里都出现了负向证据，而且负得很有信息量。** MEMI 真机 Table 1 中，直接把全部观察历史喂给策略的 FullHist 只有 2/20（DrawPattern 0/10），甚至明显低于只给了初始记忆标注的 Init 11/20；RoboMME-Tempo 里参数量 5.71B、原生视频上下文的 SimpleMemVLA 在标准节奏 87.81% 全场最高，却在变速下掉 17.52pp，反倒输给 65.94%→64.39% 的 TDSG。这两个负例来自不同团队、不同模态、不同协议，却指向同一个结论：**历史不是越多越好，未经索引的历史会同时带来干扰帧冲刷与时钟捷径两个副作用**。OnCue 的 Press Button 消融（语言记忆独用 3% vs 语言+按需视觉 87%）则从另一面补上：按需也不等于只存文本，视觉证据在特定任务上不可替代。

**暗线 C：RoGE 的「目标修订比环境变化更难」与记忆账本的「作废权限」是同一个问题的两种说法。** 16 个 VLA/WAM 中有 12 个在环境变化下表现尚可、目标一改就塌超过 50pp，而 Agentic 的 HexaShell 差距缩到 11.6pp（80.8% vs 69.2%）。为什么？环境变化通常只要求账本里**追加或替换一条观测**（抽屉关了、碗挪了），原有任务进度仍然有效；目标修订则要求**把已经记下的若干完成步骤标记为作废**，甚至需要撤销已经执行的物理动作。一个只会追加、不会作废的日志系统，天然擅长前者、崩在后者。HexaShell 的优势不是「更会规划」这种泛泛说法，而是它的代码化 / 语言化账本具备重写与回滚能力——代价是 6.63 s 首决策延迟与约 5M token。这与 TaskJev 的三态验证（Success 之后仍可触发 Failure 干预）在机制上同构：**记忆系统必须允许「已提交状态」被推翻**。

![自绘分析图表 · 关键成功率对照：七组全部取自同一协议内的换口径比较，含两组时间索引/原生视频反例](assets/charts/02_success_compare.png)

#### 3. 反直觉或反共识观点（有证据支撑）

**反共识一：给机器人「加时间戳 / 加长记忆窗口」在不少工况下是负收益，而不是常规增强项。** 主流直觉是长时序失败源于记不住，所以补时间信息、扩上下文即可。RoboMME-Tempo 给出的对照恰恰相反：时间索引正是捷径的载体，一旦评测不再替它锁定节拍，44.06% 掉到 31.86%；MEMI 的真机全历史 FullHist 2/20 还输给带结构化初始记忆的 Init 11/20。更尖锐的是，TDSG 的视觉裁判**被明确剥夺了时间戳与视频片段**，只吃两帧与节点索引快照，反而拿到 97.7% 的节奏保持率。去掉时间信息比加上时间信息更稳，这是对「时序建模 = 加位置编码 / 时间戳」这一默认工程反射的直接反驳。

**反共识二：单腕相机 + 持久 3D 记忆可以在环境变化与长时序任务上反超外置多相机方案。** 常规部署假设视野越广越好，固定外置相机是长时序操作的默认基础设施。MemoWrist 的 Table 2 显示，在地板高度 ±8 cm 变化下，单腕 + 3D 记忆的 π0.5 达 85.0%，而腕部 + 外置相机的 π0.5 只有 71.0%；外置相机视角转 45° 时更是 88.4% vs 36.0%。原因不复杂：外置相机的广视野绑定在固定机位坐标系上，环境一变整套映射失效；腕部扫描重建的基座坐标系 3D 记忆随机器人走，视野虽窄却拥有稳定的空间键。**「少装一个相机」不是降级部署，而是换掉了记忆坐标系的锚点**。

**反共识三：更强的记忆监督标注（人工摘要 / 全历史）可能不如从动作反演出来的稀疏字段。** MEMI 的立场直接顶着「多标注、多监督」的工程惯性：因为记忆无法被直接观测， prescribed annotation 只是人类对「机器人应该记什么」的猜测，未必是策略真正需要的充分统计量；真机结果里 FullHist 输给 Init、MEMI 又大幅赢过 Init，说明关键不是信息量而是字段选择。

#### 4. 可迁移的方法论

从这六篇里可以抽出两条能搬到别的具身问题上的原则：

**原则一（逆问题化）**：凡是不可直接观测、却由下游行为间接决定的中间量（记忆、信念、技能前提、安全性证据），不要先拍脑袋规定它的表示，而应**从可观测的下游行为反推**，再用「充分性 / 可预测性 / 必要性」三条约束把欠定问题收窄，并用下游预测误差迭代修正标注器。MEMI 的做法可直接迁移到「机器人该维护哪些世界状态」「该向人类问哪一句澄清」等问题。

**原则二（先扰动无关变量，再谈能力）**：评测一个系统是否真的理解了任务语义，最省力的办法不是加难任务，而是**系统扰动与语义无关的 nuisance 变量**——执行节拍、相机机位、地板高度、目标是否作废、历史长度。掉分即证明它在抄捷径。RoboMME-Tempo 的节奏扰动与 RoGE 的共享前缀交叉是这一方法的两个范本；它同样适用于导航（扰动行走速度）、力控（扰动接触时序）与多机协作（扰动通信延迟）。

![自绘分析图表 · 具身记忆范式演进时间线：从时间索引缓冲到事件、因果与空间三账本联动（年份为定性示意）](assets/charts/03_paradigm_timeline.png)

![自绘分析图表 · 六篇代表工作的多维能力定性对照（评分为归纳示意，非论文原始分数）](assets/charts/04_capability_radar.png)

## 六、对研究与工程的启示

1. **把「记忆接口」当成独立模块做回归测试，不要只在标准节拍上刷分。** 最低成本的落地动作是在现有 VLA 记忆栈上追加三个免费扰动：在回合中插入 1–120 s 等待、把执行速度缩到 0.25×、随机卡顿 0.1–2.0 s，同时记录「隔离扰动帧」后的恢复幅度。若恢复幅度超过 10pp，说明瓶颈在接口而非策略，优先改事件索引而不是加数据或扩参数。
2. **记忆键优先选「事件 / 空间坐标 / 子任务」，慎用时间戳与绝对帧号。** TDSG 的两帧视觉裁判刻意不看时间戳、MemoWrist 用机器人基座 XYZ 做空间键、OnCue 用子任务索引寻址，三者共同指向「键必须与任务语义或物理坐标绑定」。若系统需要时间信息，也应把它局限在动作层的局部秒表，而非记忆检索主键。
3. **为账本显式设计「作废与回滚」权限，否则目标修订场景必然崩。** RoGE 中 12/16 个 VLA/WAM 的目标—环境差距 >50pp，说明单纯追加式日志不够。工程上至少要有「当前目标哈希 → 已完成子任务有效性」的校验，以及在目标变化时把旧账标为无效并触发重规划的通路；TaskJev 允许 Success 后再次判 Failure，提供了可借鉴的三态接口。
4. **信息增益要按「字段」而不是「容量」评估。** MEMI 的真机 2/20 vs 11/20 vs 17/20、OnCue 的 Press Button 3% vs 87% 都表明，与其扩大上下文窗口，不如先做一次字段消融：删掉哪些字段会掉分、加上哪些字段会涨分。MEMI 的充分性 / 可预测性 / 必要性三约束可作为字段设计的验收清单。
5. **部署侧别默认外置相机更稳：先算清记忆坐标系锚在哪里。** 面对机位扰动、环境几何变化和长时序遮挡，单腕扫描 + 3D 空间记忆在 MemoWrist 上以 15 Hz 实时性拿到 93.3% 真机成绩；若你的场景允许一次短扫描，这套方案在基础设施成本和鲁棒性上可能优于固定多相机。

## 七、边界与未解问题

- **口径不可横比**：本期七组成功率分属 RoboMME-Tempo、RoboMME、RMBench、Press Button、真机 30 布局与 LIBERO-10，底座模型（π0.5、GPT-6 Astra、Qwen3-VL-4B）、任务集与仿真/真机设置均不同；Δpp 除原文报告外为派生量，不能把 TDSG 64.39% 与 MEMI 97.0% 读成同一把尺子上的强弱排名。
- **MEMI 与 RoGE 的代价未在同一口径下计量**：MEMI 97.0% 依赖 GPT-6 Astra 前沿推理模型，RoGE 中 HexaShell 的 41.20% 伴随约 5M token 与 6.63 s 首决策延迟；二者都没给出与 TDSG / TaskJev 同硬件、同预算的端到端成本对照，因此「事件结构 vs 推理算力」的交叉点尚未被测出。
- **变速鲁棒性覆盖仍很窄**：只有 RoboMME-Tempo 系统测了节奏扰动，且为 16 个 RoboMME 仿真任务；MEMI、OnCue、MemoWrist、TaskJev 均未报告同协议下的节奏扰动结果，RoGE 是目标/环境变化而非执行节拍变化。TDSG 在 120 s 等待、0.25× 慢速、组合三档超过 SimpleMemVLA，但 SimpleMemVLA 的总体 Tempo 均值 70.29% 仍高于 TDSG 64.39%，说明「事件索引稳」不等于「绝对分数最高」。
- **3D 空间记忆有前置成本与假设**：MemoWrist 需要约 30 s 腕部扫描与已标定相机系统，Real→Sim 迁移 43.3% 明显低于 Sim→Real 60.0%，跨材质 / 跨光照的扫描重建鲁棒性尚未验证；PointmapVLA 骨干的在线 3D 重建被原文明确指出不适合实时部署。
- **真机证据规模偏小**：MEMI 真机 2 个任务各 10 回合，TaskJev Piper 3 个任务各 30 回合、总成功率仅 21.11%，OnCue 两平台 3 项任务，RoGE 与 RoboMME-Tempo 为纯仿真；跨场景、跨操作手的统计显著性仍待更大样本确认。
- **开源不完整**：OnCue 与 RoGE 给出完整代码仓库，MemoWrist 给项目页但 HTML 未见代码仓库，RoboMME-Tempo、MEMI、TaskJev 均未见本工作专有代码仓库（后者仅关联 OmniJev / JEV-27B-VL）；TDSG 的 LoRA 裁判与 MEMI 的迭代 prompt 复现细节需要等代码放出才能独立核验。

## 八、文献清单

1. Xuji Zhang. *RoboMME-Tempo: Benchmarking and Mitigating Temporal Shortcuts in Robotic Memory.* arXiv:2612.50651, 2026-12-31. https://arxiv.org/abs/2612.50651
2. Sooyoung Ryu, Yinpei Dai, Yilun Du, Chelsea Finn, Yuejiang Liu. *MEMI: Reverse-Engineering What Robots Should Remember.* arXiv:2612.48606, 2026-12-30. https://arxiv.org/abs/2612.48606
3. Yaoting Huang, Yifu Yuan, Yue Wang, Yutong Li, Shuoheng Zhang, Hongyao Tang, Pengyi Li, Yi Ma, Yan Zheng, Jiangye Hao. *Remember What Matters: On-Demand Memory for Long-Horizon Robotic Manipulation.* arXiv:2612.49986, 2026-12-31. https://arxiv.org/abs/2612.49986 ｜ 代码：https://github.com/quark404/OnCue
4. Hsuan-I Ho, Can Zhang, Yu-Chiang Frank Wang, GimHee Lee. *MemoWrist: Spatial Memory for Real-Time Robot Manipulation with a Single Wrist Camera.* arXiv:2612.49995, 2026-12-31. https://arxiv.org/abs/2612.49995 ｜ 项目页：https://memowrist.github.io
5. Jingqiu Wu, Lei Yao, Yirui Zhou, Lap-Pui Chau, Yi Wang. *TaskJev: Streaming Execution Monitoring for Hierarchical Robotic Agents.* arXiv:2612.50648, 2026-12-31. https://arxiv.org/abs/2612.50648
6. Xuanya Zhu, Feifan Song, Wenqing Wang, Haosen Yang, Da Li, Xiatian Zhu. *RoGE: Benchmarking Robot Adaptation in a Changing World.* arXiv:2612.49708, 2026-12-31. https://arxiv.org/abs/2612.49708 ｜ 项目页：https://12xyzz.github.io/RoGE/ ｜ 代码：https://github.com/12xyzz/RoGE
