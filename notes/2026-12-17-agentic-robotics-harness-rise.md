---
date: 2026-12-17
slug: agentic-robotics-harness-rise
title: "当机器人学会写代码：Agentic Robotics 与 Harness 工程正在重塑具身智能"
domain: D03
tags: [Agentic Robotics, Harness, Code-as-Action, VLA, 具身智能, sim2real]
papers:
  - "arXiv:2612.17172"
  - "arXiv:2611.34778"
  - "arXiv:2612.17072"
  - "arXiv:2611.31201"
  - "arXiv:2611.37948"
  - "arXiv:2612.06431"
verified: true
---

## 本期一句话

最近两周的一批工作正在把具身智能从「端到端吐动作」推向一个新范式：让大模型写代码、做规划、调工具（大脑），底层 VLA/WAM 负责精准执行（小脑），中间那层被称为 Harness 的脚手架决定系统成败——而且这个「大脑 + 外骨骼」的分层，正在用远少于从头训练的成本，换来跨本体、跨场景的泛化。

## 本期主线

如果把 2025 年之前的具身主旋律概括成「把 VL 模型改造成端到端动作模型」，那么本期这六篇论文共同指向一个转折：**与其把所有能力塞进一个巨大权重里，不如把模型按照能力分工拆开，再用一层显式的工程结构把它们组织起来。**

这条线索上有三个彼此咬合的关键词。

第一是 **Code as Action（代码即动作）**。北大 DAGroup 的 PyRUA-Coder 1.0 把机器人的动作表示从「一串末端位姿」换成「一段可执行代码」，于是空间关系、时间序列、组合逻辑天然写在代码里，大量显式思维链变得多余；模型不再需要每一步都重新推导「往哪走、先做什么」。

第二是 **Harness 工程**。Google 联合 8 所机构用 47 万次 rollout 做了一次「暴力美学」式的消融，证明同一套 VLM + VLA，只改外围调度脚手架，成绩能差几十个百分点；南洋理工 MMLab 的 Embo-Harness 则反方向拆解「前沿模型直接当策略」到底靠什么能力——结论是靠空间感知的质变，而非细粒度动作理解。这两个工作一个把 Harness 变成科学，一个把 Harness 变成可解释的工程配方。

第三是 **从权重到技能（weights → skills）**。OpenSauce 把「调试经验」蒸馏成可共享的显式任务技能，让另一台机器人不重新训练、不重新采数据就能复用——它甚至比 VLA/WAM 跨平台迁移得更好，而适配成本低两个数量级。

把这三者放在一起读会发现一个统一的判断：**具身智能当前最大的边际收益，可能不在把模型做得更大，而在「怎么组织模型、怎么表示动作、怎么复用经验」这层结构上。** 这正是本期的主线。

## 文献卡片

### 卡片一 · PyRUA-Coder 1.0：用代码替代位姿，纯仿真训练打通真机

- **标题**：PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent
- **来源**：arXiv:2612.17172（[原文](https://arxiv.org/abs/2612.17172)）· 提交 2026-12-10 · 北大 DAGroup 等
- **项目主页**：https://dagroup-pku.github.io/PyRUA-Lean/coder/
- **一句话定位**：一个 27B 的开源 robot-use agent，全程只在仿真里训练，却能在从未见过的真实双臂机器人上零样本实时运行。
- **核心方法**：提出 Residual Contextual Reasoning（RCR），用「行级语义标注」替代独立的思维链——代码本身已表达空间/时序/组合逻辑，RCR 只补上代码表达不了的任务相关上下文。把直接的末端执行器（EEF）控制与高层函数调用统一在「代码」这一共享表示里，代码同时充当动作、推理与记忆。训练上用 Residual Context Distillation + 强化学习，全程无人类遥操作、无真机数据。
- **关键数字**（均来自 arXiv 摘要）：
  - 五个仿真 benchmark 上，token 消耗比同等规模的推理 agent 低 **18–45 倍**，每轮推理约 **1 秒**。
  - RCR 相对纯代码生成，在两个未见 benchmark 上零样本成功率分别提升 **6.6** 和 **12.1** 个百分点。
  - RoboTwin 2.0（未见过的机器人 + 物理引擎）成功率 **57.1%**，是所评测的最强 VLA/WAM 的 **3.8 倍**。
  - 据官方报道，LIBERO 88.5%、LIBERO-PRO 80.6%、RoboDojo 34.1%，均超过同规模闭源前沿模型；这些分数组来自项目页/报道，摘要未逐一列出，引用时需注明口径。

### 卡片二 · X-Harness：47 万次实验把「脚手架」变成一门科学

- **标题**：Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents
- **来源**：arXiv:2611.34778（[原文](https://arxiv.org/abs/2611.34778)）· 初版 2026-11-25，v2 2026-12-07 · Google 联合 Emory、USC、芝加哥大学、UCSB、OSU 等 8 所机构
- **一句话定位**：第一份系统研究「Agentic Robotics 的 Harness 到底该怎么设计」的大规模实证报告，并开源统一框架 X-Harness。
- **核心方法**：把 agentic robot 的六层策略 Harness 抽象成可插拔结构——平时把任务状态、视觉感知、重试逻辑编译成紧凑本地策略代码，以 16.7–25 Hz 原生频率驱动底层 VLA/WAM，正常执行 0 次大模型等待；测试前让 VLM 看失败回放自动修 bug 并冻结；物理看门狗检测到空抓/滑落/卡死时才唤醒 VLM 多轮接管。七组单变量对照实验回答三件事：VLM 的策略代码该长什么样、VLA 在哪些地方需要工具与代码帮忙、测试时何时该调用 VLM。
- **关键数字**（来自 arXiv 摘要）：
  - **470,000+** 次 rollout，横跨 **8** 个仿真基准、**6** 个 VLM、**15** 个冻结的 VLA/WAM checkpoint。
  - 七组对照研究；参考配方 X-Harness 在记忆、推理、域偏移三类任务上，不改任何模型权重，把基础策略最高拉升 **+42.8** 个百分点。
  - 据官方博客，实验耗费 28,000+ H100 GPU 小时、420 亿+ VLM token、逾 12 万美元 API；此组数据来自报道，非摘要原文。

### 卡片三 · OpenSauce：把「调试经验」做成可共享的技能，成本降两个数量级

- **标题**：From My Robot to Yours: Turning Local Experience into Transferable Robot Skills
- **来源**：arXiv:2612.17072（[原文](https://arxiv.org/abs/2612.17072)）· 初版 2026-12-10，v2 12-11 · 二十余家机构联合
- **项目主页**：https://robot-opensauce.github.io/ · Skill Hub：https://robot-opensauce.com/
- **一句话定位**：一个机器人技能共享平台，把「平台无关的任务技能」与「平台绑定的环境 MCP」解耦，让经验跨机器人复用。
- **核心方法**：让 coding agent 把开发者在本机调试、试错、改错的过程蒸馏成显式的 task skill；另一台机器人拿到技能后，只需给它自己平台的 MCP 接口说明，无需新数据、无需重训权重即可适配。技能保留了「为什么抬升前要再确认夹稳」这类决策过程，而不只是关节角度数值。在 8 个仿真平台 + 2 种真实机器人上验证 sim2sim / sim2real / real2real 迁移。
- **关键数字**（来自 arXiv 摘要）：
  - 相对从零开发，技能让适配时间减少 **33.5–46.5%**，token 用量减少 **29.8–47.7%**。
  - 平均测试成功率：sim2sim **41.1% → 93.3%**，sim2real **30.0% → 89.4%**，real2real **30.0% → 94.4%**。
  - 跨平台迁移 **100%**（最强 VLA/WAM 至多 61.3%）；场景扰动下 **83.3%**（最强基线至多 70.7%）。
  - 无需示范、无需 GPU 训练，适配成本 **0.88 vs 192（>100 倍更低）**；低成本开源权重模型适配技能时成本再降 **73.9%**。

### 卡片四 · Embo-Harness：前沿模型当策略，靠的是空间感知而非动作理解

- **标题**：Embo-Harness: Towards Understanding Frontier-Model-as-Policy Harness
- **来源**：arXiv:2611.31201（[原文](https://arxiv.org/abs/2611.31201)）· 提交 2026-11-23 · 南洋理工 MMLab 联合大晓机器人等
- **项目主页**：https://dravenalg.github.io/projects/Embo-Harness/
- **一句话定位**：系统拆解「前沿多模态模型直接当机器人策略」这件事到底靠什么能力，并给出六条经验配方。
- **核心方法**：对 agentic loop 的四个环节（prompting、planing、action execution、tool use）做消融，把六条实证发现凝练成配方：优先用模型原生的视觉推理与工具使用接口，而非手工规划的先验/技能/动作模板；在动作表示（用夹爪位姿）、分块步数（固定 8 步）、推理强度、视觉观测（加腕部相机）、短动作序列组合、策略精修上给出具体选择。
- **关键数字**（来自 arXiv 摘要）：
  - RoboLab-120 上成功率 **83.3%**，比最强已报基线高 **26.2** 个百分点；四个真实操作任务 20 次零样本试验成功 **15/20**。
  - 据项目解读，加腕部视角使成功率从 30.0% 升到 65.0%，画面进一步增强后达 83.3%；这组消融数字来自项目解读，摘要仅给最终 83.3%。
  - 受控干预显示：该模型更依赖**准确的空间目标估计**，而非显式的低层关节/轨迹生成——这是「靠空间智能」判断的直接证据。

### 卡片五 · CogACT2：2.4B 小模型 + 静态图像当教材

- **标题**：CogACT2: Pretraining Simple Vision-Language-Action Models for Strong and Generalizable Robotic Manipulation
- **来源**：arXiv:2611.37948（[原文](https://arxiv.org/abs/2611.37948)）· 提交 2026-11-27 · 微软亚洲研究院等
- **项目主页**：https://microsoft.github.io/CogACT2/ · 代码：https://github.com/microsoft/cogact2
- **一句话定位**：一个刻意保持简单的 2.4B VLA，用「把静态图像变成动作训练信号」的方法，证明小模型 + 好监督也能做强通用操作。
- **核心方法**：VLM + 动作 Transformer 的简洁架构，总参数仅 2.4B；用鲁棒标定把异构机器人动作统一到相机空间。核心是 ImageAct：利用场景几何（深度、相机参数、物体 bbox）为没有动作标注的静态图像反推出夹爪轨迹，再把虚拟机械臂渲染进画面，从而把海量静态图像变成运动学习素材。
- **关键数字**（来自官方报道，摘要确认方法但未列具体规模）：用近 **2,400 万**张图像生成动作样本，加约 **250 万**条机器人示范轨迹与人手数据训练；在多个仿真基准与三种真实机器人（双臂 + 灵巧手任务）上超过一批 SOTA 模型。训练细节数字以官方博客为准。

### 卡片六 · Ψ0.1：VLA + 世界模型的混合体，人形机器人自主跑五分钟

- **标题**：Ψ0.1: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation
- **来源**：arXiv:2612.06431（[原文](https://arxiv.org/abs/2612.06431)）· 提交 2026-12-03 · 含 Yue Wang、Di Huang 等（与 WE-Dream 同团队背景）
- **一句话定位**：把世界模型的泛化能力和 VLA 的实时性拼在一起的人形基础模型，可连续自主执行长达五分钟的全身移动操作。
- **核心方法**：三段式——predictor 是一个时间条件图像世界模型，根据语言指令和时间区间预测未来图像；planner 把已有 VLA 改造成同时接收当前观测与未来图像，在动作空间里把人形机器人从当前状态「导航」到目标状态；controller 把动作流实时送给全身控制器，支持踢、弯腰等解耦控制器难以完成的动作。为获得可操控性，用 800 小时 EgoDex 第一人称人类视频做可变长动作块预训练。
- **关键数字**（来自 arXiv 摘要）：七个真实任务上总体最佳，在含未见物体与布局的新场景中成功率比最强基线高 **25%**，跨任务切换的任务进度高 **43%**，支持长达 **五分钟** 的全身移动操作。

## 横向对照

| 工作 | 主领域 | 动作表示 | 是否改底层权重 | 数据/规模 | 泛化重点 | 实时性 |
| --- | --- | --- | --- | --- | --- | --- |
| PyRUA-Coder | D03/D01 | 可执行代码 + 残差上下文 | 训练一个新 agent | 纯仿真，无真机 | 跨本体/跨引擎零样本 | ~1s/轮 |
| X-Harness | D03 | 策略代码 + 工具调用调度 | 冻结 VLA/WAM，不改权重 | 47 万 rollout 消融 | 记忆/推理/域偏移 | 16.7–25 Hz 本地 |
| Embo-Harness | D03/D07 | 夹爪位姿 + 8 步分块 | 前沿模型直接当策略 | RoboLab-120 + 真机 | 空间目标估计 | 原生频率，按需唤醒 |
| OpenSauce | D10/D06 | 显式可共享 task skill | 不训权重，复用技能 | 8 仿真平台 + 2 真机 | 跨平台/跨场景 | 适配成本 >100× 更低 |
| CogACT2 | D01 | 动作 Transformer | 训练 2.4B 模型 | 2400 万图 + 250 万轨迹 | 双臂/灵巧手泛化 | 未强调 |
| Ψ0.1 | D04/D02 | 未来图像引导的动作块 | VLA 改造 + 世界模型 | 800h 人类视频预训练 | 长时序全身移动操作 | 实时全身控制 |

一眼能看出的规律：**越靠右（强调泛化与实时），越倾向「不改大权重 + 加显式结构」；真正从头训练的，反而是 CogACT2 这类刻意做小的模型。** 结构与权重，正在成为两条互补而非竞争的技术路线。

## 深度解读

**为什么这个方向现在成立？** 两个条件同时成熟。一是前沿 VLM 的空间推理与代码能力出现质变——Embo-Harness 的受控干预直接证明，前沿模型做机器人任务靠的是「准确估计空间目标」，而不是背下一堆关节轨迹；这意味着一个通用大脑已经够用，不必为每个机器人单独训一个策略。二是端到端 VLA 的天花板暴露——它执行丝滑，但一旦任务要多步记忆、常识推理，或物体位置稍变，成功率就断崖下跌（X-Harness 的动机）。当通用大脑够强、专用小脑够快，把它们拼起来的工程层自然成为价值洼地。

**它解决了旧范式的什么痛点？** 旧范式的核心矛盾是「泛化」与「精准」不可兼得：VLM 泛化强但报不准 3D 坐标，VLA 精准但困在训练分布。Harness 路线的答案是分层——VLM 只做它擅长的（识别物体、拆子目标、写策略代码、异常接管），VLA 只做它擅长的（25 Hz 平滑执行），中间用代码和工具衔接。PyRUA-Coder 更进一步，指出连「分层」都可能过度：如果动作本身就是代码，推理就内嵌在动作表示里，RCR 只补一层薄薄的语义上下文即可。

**关键分歧在哪？** 至少有三条。其一，**代码 vs 权重作为知识载体**：OpenSauce 押注显式技能（可读、可改、跨平台、成本极低），CogACT2 押注紧凑权重（2.4B 小模型 + 大规模监督），两者谁更能 scale 尚无定论。其二，**要不要人工先验**：Embo-Harness 明确主张「用模型原生视觉推理与工具能力，别塞手工先验」，而 PyRUA-Coder 的 RCR 恰恰是加了一层人为设计的语义标注——看似矛盾，实则都在回答「哪些结构该显式、哪些该让模型自己来」，只是切分点不同。其三，**世界模型的位置**：Ψ0.1 用未来图像做显式引导，GateWAM（arXiv:2612.04141，本期未展开）用置信度门控决定要不要听未来预测——说明「预测未来到底该不该进策略、进多少」仍是开放问题。

## 对研究与工程的启示

1. **先看 Harness，再谈换模型**。同一套模型成绩差几十个百分点（X-Harness），意味着调调度层的性价比远高于重新训底座。做机器人 agent 的团队应把 Harness 设计当成一等公民，做消融、做对照。
2. **动作表示是被低估的杠杆**。从位姿换成代码（PyRUA-Coder）后推理 token 降 18–45 倍，这不是调参能得到的收益。选题时值得把「表示」作为独立变量审视。
3. **泛化可以通过「不训权重」拿到**。OpenSauce 用显式技能实现跨平台 100% 迁移、成本低两个数量级——对没有大规模算力与遥操作数据的团队，这是最现实的路径。
4. **空间感知是前沿模型做具身的核心资产**。Embo-Harness 的消融提示：与其教模型关节角度，不如给它更好的观测（腕部相机）和更准的空间目标接口。
5. **小模型仍有空间**。CogACT2 用 2.4B + ImageAct 把静态图像变成训练教材，说明「堆参数」不是唯一解，数据构造方式本身就是研究选题。

## 边界与未解问题

- **口径不可比**：本期数字来自不同基准（LIBERO、RoboLab-120、RoboTwin 2.0、自建 benchmark），seen/unseen、ID/L1/L2 口径各异，横向数字不能直接比较；表格只做结构性对照，不做分数排名。
- **规模代价**：X-Harness 的 47 万次 rollout 与 12 万美元 API 成本不是普通团队能负担的，其结论的普适性需要在更低成本下复验。
- **仿真到真机的鸿沟**：PyRUA-Coder 的亮眼数字多在仿真，真机只报告「未见过的双臂机器人上零样本运行」，缺少大规模真机成功率统计。
- **技能共享的前提**：OpenSauce 的 100% 跨平台迁移依赖每个平台提供正确的 MCP 接口说明；接口描述的质量与覆盖范围决定上限，社区规模能否持续是未知数。
- **尚未开源**：Ψ0.1、部分 Harness 工作的权重/数据是否全部开放需以项目页为准，复现前先核实。

## 文献清单

1. Si et al., *PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent*, arXiv:2612.17172 — https://arxiv.org/abs/2612.17172
2. Lai et al., *Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents*, arXiv:2611.34778 — https://arxiv.org/abs/2611.34778
3. Li et al., *From My Robot to Yours: Turning Local Experience into Transferable Robot Skills* (OpenSauce), arXiv:2612.17072 — https://arxiv.org/abs/2612.17072
4. Wu et al., *Embo-Harness: Towards Understanding Frontier-Model-as-Policy Harness*, arXiv:2611.31201 — https://arxiv.org/abs/2611.31201
5. Liang et al., *CogACT2: Pretraining Simple Vision-Language-Action Models for Strong and Generalizable Robotic Manipulation*, arXiv:2611.37948 — https://arxiv.org/abs/2611.37948
6. Jing et al., *Ψ0.1: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation*, arXiv:2612.06431 — https://arxiv.org/abs/2612.06431
7. （背景对照）Wang et al., *Look Back, Look Ahead, Act Now: Bridging World Prediction and Robot Action* (GateWAM), arXiv:2612.04141 — https://arxiv.org/abs/2612.04141

> 说明：本期所有 arXiv 标题、机构、提交日期与标注为「来自摘要」的数字，均于 2026-12-17 打开 arXiv 原文逐字核对；标注为「来自项目页/官方博客/报道」的数字未作独立实验复现，引用时请保留口径说明。
