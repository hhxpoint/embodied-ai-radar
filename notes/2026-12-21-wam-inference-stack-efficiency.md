---
date: 2026-12-21
slug: wam-inference-stack-efficiency
title: "省掉哪一半：世界动作模型推理栈上的四条成本裁剪路线"
domain: D09
tags: [World Action Models, Inference Efficiency, Speculative Inference, Spiking Networks, Real-time Control, 具身智能]
papers:
  - "arXiv:2612.29375"
  - "arXiv:2612.29342"
  - "arXiv:2612.29141"
  - "arXiv:2612.29037"
  - "arXiv:2612.28804"
verified: true
---

## 一、本期一句话

同一天（2026-12-17）出现的五篇工作，把「世界动作模型（WAM）太贵」这个问题从一句抱怨拆成了一张可操作的清单：WAMology 用 200+ 策略、300 万+ 闭环试验画出「哪些组件在什么工况下真的有用」，而 SwiftWAM、Spec-WAM、DirectAct、SpikeWAM 则分别把训练配方、反馈调度、动作头和视觉编码器/搜索这四层成本砍掉——本期主张是：**WAM 的效率突破不是把模型统一变小，而是先证明某个计算在目标工况下是冗余的，再只删那一层**。

## 二、本期主线：为什么这五篇必须放一起读

过去半年，机器人学习的主线叙事是「给策略接上视频生成先验，它就能想象未来、泛化到没见过的场景」。这条叙事的代价被集中到了推理端：WAM 通常建立在数十亿参数的预训练视频/视觉语言骨干上，每个控制步都要重新编码图像、迭代去噪、再规划轨迹，高频闭环因此成了奢侈品。SwiftWAM 的摘要把矛盾写得很直接：robot-use agents（RUA）泛化广但跑得慢，WAM 适合快速执行却因多十亿参数骨干的推理延迟难以在消费级 GPU 上做高频闭环。

但「贵」本身不是一个可优化的目标——你必须知道贵在哪一层。这正是 WAMology 的价值：它不做新模型，而是把 WAM 拆成视频预训练、联合视频损失、动作对未来的条件化三个组件，在统一条件下一次只动一个变量。它的结论不是「视频预测有用/没用」，而是**有用性依赖于基准与数据规模**：删掉视频损失在 LIBERO 上几乎不影响，在 DROID 训练后零样本测 RoboLab 却让成功率从 38% 掉到 3%。

另一边四篇论文各选了一个裁剪点，且彼此不知道对方在自己那层做了什么：SwiftWAM 认为骨干预训练可省（从零训练 0.63B/0.85B）；Spec-WAM 认为重复计算可省（执行期间预生成草稿，观测到达后批量验证，免训练）；DirectAct 认为迭代去噪可省（把动作内容嵌入置零，直接监督整块动作，单次前向）；SpikeWAM 认为稠密编码与重启规划可省（脉冲前向-逆模型 + sigma-delta 增量感知 + 有预算的种群搜索）。

把它们放在同一天读，才能看到一个单看任何一篇都看不到的结构：**这四篇其实是在用工程手段对 WAMology 的组件图做四路下注**——每一注都赌「被我删掉的那部分，在目标工况下不是承重墙」。本期真正的主线不是「更快」，而是「承重判断」。

## 三、文献卡片

### 卡片 1：WAMology — 给「可删性」画地图

- **标题**：WAMology: What Matters in World Action Modeling
- **arXiv**：[2612.29375](https://arxiv.org/abs/2612.29375)，2026-12-17 提交
- **机构**：arXiv HTML 首页仅列作者名（Elie Aljalbout、Moritz Reuss、Alperen Degirmenci、Jenai Xuning Yang、Yashraj Narang、Fabio Ramos），原文未标注单位，本期不作推测
- **项目主页/代码**：arXiv 页面未给出，待开放
- **定位**：不是新模型，而是 WAM 设计空间的受控消融底座——本期所有「省算力」主张的裁判。
- **核心方法**：从共享基线出发一次只改一个设计变量，覆盖 LIBERO 系列、RoboDojo、RoboLab、MolmoSpaces 四个基准；拆开视频预训练、联合视频损失、未来条件化三组件，另测耦合架构、观察历史、冻结 VLM 特征、VAE 空间压缩与语义目标。
- **关键数字**（均来自 arXiv 原文）：训练 200+ 策略、跑 300 万+ 闭环试验（摘要）；删视频损失使 RoboLab 从 38%→3%（摘要，DROID 训练零样本）；Figure 4 显示无视频损失的各检查点始终低于 8%，完整 WAM 升到 60.6%，无视频预训练停在约 35%（RoboLab-40）；1.3B 配方仅用 DROID 达 RoboLab 49.9%、MolmoSpaces 53.6%，均为第一，训练算力比次优模型少约 15×（摘要与 §6，2.5 vs 约 38 ZFLOPs）。

### 卡片 2：SwiftWAM — 把预训练骨干整个拿掉

- **标题**：SwiftWAM: Rolling Multi-Horizon Latent World-Action Models from Scratch for Real-Time Manipulation
- **arXiv**：[2612.29342](https://arxiv.org/abs/2612.29342)，2026-12-17 提交
- **机构**：Peking University（arXiv HTML 首页作者行标注）
- **项目主页**：https://dagroup-pku.github.io/SwiftWAM/ ；**代码**：https://github.com/DAGroup-PKU/SwiftWAM
- **定位**：证明「小 WAM 从零训练 + 一次去噪的滚动多时域规划」可以打过大模型预训练路线。
- **核心方法**：在冻结的紧凑视觉特征上从零训练 latent flow-matching WAM；每步用一次 denoising（1-NFE）同时推进密集近端（+1 到 +8）与稀疏远端（+16 到 +64）时隙，只把近端计划交给一个语言盲（language-blind）的腕部 Flow-IDM；原生支持特征规范化与全回合记忆；异步变体 SwiftWAM-Async 让 WM 更新与缓存计划解码重叠。
- **关键数字**（摘要/正文/Table 1–3/5）：RoboTwin 2.0 C2R 平均 78.7%（Introduction 为 78.73%），比同样 3D 重渲染数据上微调的约 3B π0.5 高 14.9pp；0.85B 在 LIBERO-Para 零增强下 80.7%，合成数据训练的 Async 达 97.1%；55M-WM 带全回合历史在 MIKASA 隐藏线索任务 66.4%（MME-VLA 21.0%）；单张 RTX 4090 上 0.63B Async 闭环 15–30 Hz，COBOT MAGIC 双臂 69 次受控试验 60.0–93.3% 成功。

![图源：arXiv:2612.29342 原文 Figure 1——这张 teaser 同时给出三层证据：顶部是单张 RTX 4090 上 30Hz 控制的双臂真机桌面清理，底部左侧是「冻结特征 + 1-NFE 滚动多时域 + 语言盲腕部 IDM」的紧凑结构，右侧三组柱状把 78.7 / 80.7 / 66.4 三个跨基准结果压在一张图里。它证明的不是「小模型也能跑」，而是「删掉大模型预训练骨干后，规划与记忆仍可作为独立能力保留」。](assets/2612.29342__fig1.png)

### 卡片 3：Spec-WAM — 不动权重，把等待时间拿去做草稿

- **标题**：Spec-WAM: Efficient World-Action Models with Feedback-Grounded Speculative Inference
- **arXiv**：[2612.29141](https://arxiv.org/abs/2612.29141)，2026-12-17 提交
- **机构**：Texas A&M University、Vanderbilt University（arXiv HTML 首页作者行标注）
- **项目主页/代码**：arXiv 页面未给出，待开放
- **定位**：把大模型里的推测式解码迁移到视频-动作联合生成，且完全不改预训练权重。
- **核心方法**：同一个预训练 WAM 的两个副本分别充当 Main 与 Drafter；机器人执行当前动作块时，Drafter 自回归起草下一段视频与动作；真实观测到达后，Main 用一次批量查询同时校验视频转移与动作前缀，通过的草稿直接复用，被拒的进入并行恢复通道。决策内部还把干净动作估计外推成待去噪状态，一次批量调用推进多个去噪步。
- **关键数字**（摘要/Table 2/§5.5）：三个 WAM 上、RoboTwin 2.0 未见指令下保持原生推理的成功率；Next Forcing 达 93.2% 成功、平均反馈-动作延迟 147 ms（Table 2 精确值 93.23% / 146.68 ms），约为需重训的 Faster-WAM 的一半；真机 Franka-FR3 上 OpenWAM 平均延迟 452.24→254.65 ms，即 1.78×（摘要/§5.5，Figure 5）。

![图源：arXiv:2612.29141 原文 Figure 2（抓取清单里的 fig1 实为原文 Figure 2）——这张流水线图证明 Spec-WAM 的省法不是「少算一步」，而是「把等待观测的时间变成草稿时间」：执行期 Drafter 预生成，反馈到达后 Main 只做视频转移检查与动作前缀复用，被拒时并行恢复。图中下半部分的两条校验链正是它敢复用草稿的依据。](assets/2612.29141__fig1.png)

### 卡片 4：DirectAct — 动作专家根本不需要去噪

- **标题**：DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising
- **arXiv**：[2612.29037](https://arxiv.org/abs/2612.29037)，2026-12-17 提交
- **机构**：Peking University、Southern University of Science and Technology、National University of Singapore（arXiv HTML 首页作者行标注）
- **项目主页**：未给出；**代码**：https://github.com/iPPLab/DirectAct
- **定位**：对「flow matching 必须迭代去噪」这一默认假设的正面反驳，且不改架构。
- **核心方法**：保留条件骨干与动作专家的全部结构，只把投影后的动作内容嵌入置零，用示教直接监督整块动作；无噪声采样、无速度积分、无教师蒸馏，单次前向出动作。在 Fast-WAM 与基于 π0.5 的 π-style VLA 两个 MoT 模型上，用相同数据与预算对照四种动作生成方式。
- **关键数字**（摘要/Table 1/Table 7）：Fast-WAM/RoboTwin 上，一步积分与 MeanFlow 均比十步基线低 12pp 以上，DirectAct 只低不到 0.25pp（91.03% vs 91.26%）；π-style VLA/LIBERO 上落后最佳方法 0.5pp；四项 Franka 真机任务与十步基线成功率相近；相对十步 flow matching，动作专家快 7.74–9.47×，但整策略只快 1.19–1.98×（Table 7：仿真 A100、真机 RTX 5090，训练用 TPU v5e-64 / v4-32）。

![图源：arXiv:2612.29037 原文 Figure 3——四项 Franka 真机任务（翻正支架、圆柱插孔、装篮、叠块）是 DirectAct 的「不掉点」证据。它证明单次前向的确定性动作头不是只在仿真里能用：在需要毫米级对准的两项任务上，DirectAct 与十步去噪基线同样完成了闭环。](assets/2612.29037__fig1.png)

### 卡片 5：SpikeWAM — 连「每帧重编码」都省掉

- **标题**：SpikeWAM: Spiking World-Action Model for Efficient Closed-Loop Planning
- **arXiv**：[2612.28804](https://arxiv.org/abs/2612.28804)，2026-12-17 提交
- **机构**：Nanyang Technological University、A*STAR（arXiv HTML 首页作者行标注）
- **项目主页**：https://empactlab.github.io/SpikeWAM ；**代码**：arXiv 页面未给出
- **定位**：把生物传感器运动控制的「状态化感知 + 内部预测」搬进 WAM，在固定算力预算下做目标达成。
- **核心方法**：脉冲前向-逆耦合架构——目标条件化的逆模块先提动作序列，循环脉冲前向模块用独立潜空间 rollout 评估候选；Spike Population Search 用首脉冲采样与成对代价比较驱动的膜电位更新，在收缩时域内以恒定搜索预算重优化未执行部分；冻结视觉编码器的 training-free sigma-delta 转换让后续观测只传稀疏电平变化。
- **关键数字**（摘要/Table 1/Table 2(a)）：四个 LeWM 目标达成任务 95.8%–100% 成功，比默认 LeWM 规划器高 10.0–31.0pp，想象转移数少 43.9×、建模能耗低 581×（13.4 mJ/episode）；多目标 OGBench-Scene 上目标变化状态比重训 LeWM 高 8.3 分、能耗低 443×；10 步观测延迟下 PushT 92.8%、Reacher 93.6%，无世界模型的解码器至多 9.6% 与 50.8%。

![图源：arXiv:2612.28804 原文 Figure 2（抓取清单里的 fig1 实为原文 Figure 2）——这幅总览图证明它的省法落在最底层：(a) 冻结 sigma-delta ViT 只对目标编码一次，后续观测只传稀疏变化；(b) 脉冲前向-逆模型用潜 rollout 打分；(c) 首脉冲竞赛与成对比较把搜索预算钉死。三块合起来才解释了 43.9× 与 581× 的来源。](assets/2612.28804__fig1.png)

## 四、横向对照

| 工作 | 裁剪的那一层 | 是否改权重 | 骨干规模/来源 | 关键数值与口径 | 验证场地 |
| --- | --- | --- | --- | --- | --- |
| WAMology (2612.29375) | 不裁剪，画必要性地图 | 训练新配方 | 1.3B DiT + 冻结 VLM；仅 DROID | RoboLab 49.9%、MolmoSpaces 53.6%；训练算力约少 15× | 4 个仿真基准 + 8 项真机零样本 |
| SwiftWAM (2612.29342) | 预训练骨干 + 多步去噪 | 从零训练 | 0.63B/0.85B，冻结紧凑视觉特征 | RoboTwin C2R 78.7%；单张 4090 上 15–30 Hz | 仿真 + COBOT MAGIC 双臂真机 |
| Spec-WAM (2612.29141) | 反馈等待期的重复计算 | 免训练 | 复用预训练 WAM 双副本 | 147 ms 反馈-动作延迟；真机延迟 1.78× | RoboTwin 2.0 + Franka-FR3 |
| DirectAct (2612.29037) | 动作头的迭代去噪 | 训练新目标 | 保留 Fast-WAM / π-style VLA 架构 | 动作专家 7.74–9.47×，整策略 1.19–1.98×；成功率损失 <0.25pp | RoboTwin + LIBERO + 4 项 Franka 真机 |
| SpikeWAM (2612.28804) | 稠密视觉编码 + 全量重启搜索 | 训练脉冲模块，视觉编码器冻结转换 | 脉冲前向-逆模型 + sigma-delta ViT | 想象转移 43.9×、能耗 581×；延迟 10 步仍 92.8%/93.6% | LeWM / OGBench 仿真，无真机 |

> 说明：五篇的基准、硬件、成功率口径完全不同，表中数值只能说明「各自相对自己的基线成立」，不能横向排名。

## 五、深度解读：算术没有错，但「加速」不是一个数

![自绘图表：成本裁剪倍数图。对数轴上的六根条分别来自五篇论文原文，优化对象从训练算力、参数量、真机反馈延迟到想象转移数与建模能耗。它揭示的趋势不是「谁最快」，而是「同一目标被拆成了六个互不等价的测量口径」：倍数越大通常说明优化的环节越局部。](assets/charts/08_speedup_logbar.png)

把六个数放在同一张对数轴上，最容易犯的错是读出「SpikeWAM 比 Spec-WAM 快 326 倍」这种结论。实际上 581× 是仿真中的 modelled energy（13.4 mJ/episode），1.78× 是 Franka 上端到端平均反馈延迟的下降；前者是局部环节的账，后者是机器人实际等待的账。DirectAct 更把这种落差直接摊开：动作专家快 9.47×，整策略只快 1.19–1.98×——因为动作头本来就不是整条策略的瓶颈。

**这正是跨论文判断的核心**：五篇论文表面上都在回答「怎么让 WAM 更便宜」，实际上它们对「瓶颈在哪」给出了互斥的答案。WAMology 说耦合架构几乎不影响成功率、主要影响计算成本，却又说视频损失在 DROID→RoboLab 上是承重墙；SwiftWAM 说预训练视频骨干可以完全不要，但保留滚动多时域预测与全回合记忆；Spec-WAM 说预测可以提前做、但要留验证与恢复；DirectAct 说去噪步数可以归零，但视频预测目标在 Fast-WAM 里仍然保留；SpikeWAM 说连视觉编码都可以增量化和脉冲化，但世界模型的内部 rollout 必须留着。把它们叠起来看，真正被反复保留的是「对未来的条件化 + 状态化记忆」，被反复削减的是「高保真视频生成 + 逐步重算」。这不是巧合：前者是决策信息，后者是表达手段。

![自绘图表：关键成功率对照。每组内部同任务同协议，但跨组基准不可比。最有信息量的不是最高的两根柱子，而是最左侧几乎等高的两根——DirectAct 用 91.03% 对 91.26% 证明「删掉十步去噪」几乎没有代价；最右侧 WAMology 则给出反例：删视频损失让 RoboLab 从 38% 掉到 3%。一正一反，说明「可删性」是工况属性，不是组件属性。](assets/charts/02_success_compare.png)

**第一性追问：为什么是现在？** 至少需要三个条件汇合。第一，组件必要性终于有了受控证据：WAMology 的 200+ 策略与 300 万+ 试验把「哪些组件在什么数据规模、什么扰动下承重」变成可查的表，而不是各家的默认配置；在此之前，删任何一层都像拆未知电路板。第二，需求侧的成本结构变了：RUA 泛化强但响应慢、WAM 快但重，消费级 GPU 上的高频闭环成为部署硬约束，SwiftWAM 直接把 15–30 Hz 写在摘要里，Spec-WAM 把 147 ms 写在摘要里——延迟已经从体验指标变成可用性指标。第三，供给侧的方法迁移成熟：LLM 社区的推测式解码、少步/一步生成、事件驱动计算，恰好都能映射到连续动作与视频潜变量上，于是同一天出现四条不同层的裁剪路线。三件事缺一，这些工作都只能停在口号。

**反直觉或反共识的判断**：主流直觉是「更强的世界模型需要更强的视频生成先验」。本期证据指向相反方向——在相当宽的工况里，视频生成的保真度与决策质量是解耦的。最硬的证据不是某个小模型赢了，而是两条反向曲线：DirectAct 拿掉全部迭代去噪，成功率只掉 0.23pp；WAMology 拿掉视频损失，LIBERO 几乎不动。也就是说，那些被大张旗鼓砍掉的算力，很多时候并不承载「智能」。但必须立刻补上另一半：同样删视频损失，在 DROID→RoboLab 上从 38% 掉到 3%，Figure 4 显示无视频损失的两个变体在整个 60k 步训练中始终低于 8%。所以真正反共识的表述不是「视频预测没用」，而是**「视频预测的必要性是条件分布的尾部属性：在分布内、数据足、扰动弱的工况下可删，在长尾、低数据、强视觉扰动下是承重墙」**。谁把这句话说成无条件结论，谁就会在别人基准上翻车。

**可迁移的方法论**：本期抽出的原则可以叫「组件—条件矩阵先行」。工程上不要先问「用哪个更快的模型」，先画一张二维表：行是模型里的计算组件，列是目标工况（数据规模、扰动强度、泛化类型、延迟预算），格子里填「删掉它掉多少点」。WAMology 提供了这张表的画法，其余四篇各自填了一格。第二条原则是「加速比必须分层上报」：局部环节 9.47× 和系统端到端 1.19× 都真实，但只报前者会误导选型；先测出瓶颈层，再决定哪一层的倍数值得花钱。

![自绘图表：本期代表工作多维能力对照。0–5 分为依据各论文方法与实验的定性归纳，非原始 benchmark 分数。它显示的分布本身就是一个判断：WAMology 在泛化与真机验证上满格但实时性低，SpikeWAM 在能耗上满格却没有真机验证，SwiftWAM 是唯一在低延迟与真机之间同时拿到较高分的工作——「效率」在这五篇里从来不是单一维度。](assets/charts/04_capability_radar.png)

## 六、对研究与工程的启示

1. **把「效率」写成向量而不是标量**。选型时至少分开记四个数：训练算力、参数量、反馈-动作延迟、端到端成功率。DirectAct 的 9.47× 与 1.19× 同时成立，只报一个都是失真。
2. **复现前先确认基准是否咬住你的工况**。WAMology 明确显示 LIBERO 与 RoboLab/DROID 对同一个组件的敏感性相反；在 LIBERO 上验证过的「可删」结论，迁移到真实桌面长尾场景前必须重测。
3. **免训练方案优先做对照基线**。Spec-WAM 不改权重、三个 WAM 上保持原生成功率，这类方案部署风险远低于重训；但它用两个 GPU 副本（Main/Drafter），延迟对比里没有计入这份硬件成本，工程评估时要补上。
4. **记忆与未来条件化是本期最稳的保留项**。SwiftWAM 的 55M-WM 加全回合历史在隐藏线索任务上从 21.0% 提到 66.4%，SpikeWAM 在 10 步观测延迟下仍保持 92.8%/93.6%：面对传感延迟，世界模型的价值是补上缺失信息，而不是生成好看的未来帧。
5. **真机验证要与仿真倍数分开采购**。SpikeWAM 的 581× 能耗是仿真建模估算，没有实体机器人；若你的目标是端侧电池供电，这个数只能当上界参考，不能当部署指标。

## 七、边界与未解问题

- **机构核实不完整**：WAMology 的 arXiv HTML 首页未列作者单位，本期如实标注「未标注」，没有根据作者履历猜测。
- **口径不可横比**：五篇覆盖 RoboTwin 2.0、LIBERO、MIKASA、RoboLab、MolmoSpaces、LeWM、OGBench 等不同基准，成功率、延迟、能耗的定义各异；本期所有对照图都在图内注明这一点。
- **SwiftWAM 的数字不能混用**：78.7% 是 RoboTwin 2.0 C2R 平均；97.1% 是合成数据训练的 SwiftWAM-Async 在 LIBERO-Para 上；15–30 Hz 对应 0.63B 变体，不是 0.85B。
- **Spec-WAM 的硬件账没算完**：Main/Drafter 双 GPU 副本是方案的一部分，单 GPU 下恢复通道只在草稿被拒后运行；论文报的 147 ms 与 1.78× 未把这份冗余硬件折算进去。
- **DirectAct 的加速比强烈依赖瓶颈位置**：动作专家 7.74–9.47× 而整策略 1.19–1.98×；若你的策略瓶颈在视觉编码或视频预测，换动作头不会带来同等收益。
- **SpikeWAM 无真机、能耗是 modelled 值**：581× 是仿真中的建模能耗折算（13.4 mJ/episode），不是整机功耗实测；延迟 10 步的鲁棒性也只在 PushT/Reacher 上测过。
- **WAMology 的基线部分自评**：论文 §4 说明 WAMology-1 为自评，对比基线取自各自 leaderboard 与论文，并非同一时刻同硬件的公平复现；15× 训练算力是估算口径（6·N·T）。
- **图注编号陷阱第四次命中**：本期抓取清单里 Spec-WAM 的 fig1 实为原文 Figure 2、SpikeWAM 的 fig1 实为 Figure 2、DirectAct 的 fig1 实为 Figure 3；正文图注一律以 caption_en 中的原文编号为准并已逐张开图核对。
- **未解问题**：「视频损失在多少数据规模、多强扰动之下从可删变成承重」目前只有散点，没有定量阈值；四条裁剪路线能否叠加（例如从零训练的小 WAM 再用推测式推理 + 直接动作头）也尚未有人做受控组合实验。

## 八、文献清单

1. Elie Aljalbout, Moritz Reuss, Alperen Degirmenci, Jenai Xuning Yang, Yashraj Narang, Fabio Ramos. *WAMology: What Matters in World Action Modeling*. arXiv:2612.29375 (2026-12-17). https://arxiv.org/abs/2612.29375
2. Hao Chen, Guodong Lv, Kewei Zhang, Wenbo Huang, Yintianrun Zhang, Daquan Zhou. *SwiftWAM: Rolling Multi-Horizon Latent World-Action Models from Scratch for Real-Time Manipulation*. arXiv:2612.29342 (2026-12-17). https://arxiv.org/abs/2612.29342 ｜项目页 https://dagroup-pku.github.io/SwiftWAM/ ｜代码 https://github.com/DAGroup-PKU/SwiftWAM
3. Siyuan Yang, Ping He, Soheil Kolouri, Zhengzhong Tu. *Spec-WAM: Efficient World-Action Models with Feedback-Grounded Speculative Inference*. arXiv:2612.29141 (2026-12-17). https://arxiv.org/abs/2612.29141
4. Yuanhao Guo, Junhao Tan, Hejun Zhang, Boxuan Dong, Bin Xiao, Junyi Hu, Zhenxiong Tan, Weihao Yu. *DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising*. arXiv:2612.29037 (2026-12-17). https://arxiv.org/abs/2612.29037 ｜代码 https://github.com/iPPLab/DirectAct
5. Zinan Liu, Zhaolin Men, Chengbo Yan, Qiutian Li, Yawei Li, Cheston Tan, Lin Wang. *SpikeWAM: Spiking World-Action Model for Efficient Closed-Loop Planning*. arXiv:2612.28804 (2026-12-17). https://arxiv.org/abs/2612.28804 ｜项目页 https://empactlab.github.io/SpikeWAM

> 论文原始图仅作学习研究引用，版权归原作者与 arXiv 论文所有；每张插图的图注均已标注原文 Figure 编号与 arXiv ID。
