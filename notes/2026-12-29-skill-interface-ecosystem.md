---
date: 2026-12-29
slug: skill-interface-ecosystem
title: "技能共享的单位变了：从共享权重与轨迹，到共享可重绑定的接口契约"
domain: D10
tags: [技能共享生态, Harness, 参数化工具, 原子动作, 免训练操作, 开源基准]
papers:
  - "arXiv:2612.42300"
  - "arXiv:2612.41662"
  - "arXiv:2612.42238"
  - "arXiv:2612.42946"
  - "arXiv:2612.42814"
  - "arXiv:2612.41875"
verified: true
---

## 一、本期一句话

今天这组 12 月 25–26 日提交的六篇工作把「技能共享与开源生态」从「开源更大的模型权重与更多遥操作轨迹」重新定义为**共享可重绑定的接口契约**：把共享/冻结的单位下移到原子动作词表、可组合控制原子、参数化工具与固定高层函数，把场景相关的位姿、目标值、工作区与安全边界留给现场绑定，于是**冻结底层模型权重甚至完全免训练，也能在跨任务、跨本体、跨场地迁移中拿到 +26.0–+31.6pp 的同协议增益**。

## 二、本期主线

过去两年具身智能的开源叙事几乎只有一种语法：放出更大的 VLA checkpoint、放出更多小时数的遥操作数据集、放出更强的仿真基准，然后期待「共享的模型」像基础模型那样自然泛化到新机器人与新房间。这个默认假设在本期被六篇工作从六个不同位置同时松动。

它们并不试图再训练一个「更通用」的底座，而是把可复用的资产写成**有明确边界的接口**：

- **JoyBench 1.0（`arXiv:2612.41875`）在数据侧**定义 11 个共享原子动作，把 1,000+ h 人类第一人称演示与 20 个长时程仿真任务对齐——共享的不是轨迹，而是「任务—动作对」的词表与记账口径。
- **AtomBFM（`arXiv:2612.42238`）在控制侧**把人形全身控制拆成可独立指定目标值、可在线组合与扩展的控制原子，用 41,187 条参考动作预训练出协调先验，再把具体目标值留给在线指定。
- **Uni-MemRSI（`arXiv:2612.41662`）在进程侧**把「可复用的参数化 Python 工具」与「场景相关的参数绑定」显式拆开，Astra planner 权重固定，多视图几何只负责把参数绑到当前观测，跨回合记忆只存成功流程与失败诊断。
- **LazyRUA（`arXiv:2612.42814`）在调用侧**让一次 27B planner 调用驱动多轮本地感知与动作，用轻量控制器更新紧凑规划表征，只在没有合格局部程序时才回头重规划。
- **DexHarness（`arXiv:2612.42300`）在系统侧**用「预训练共享工具 + 后训练任务技能库」两阶段培养一个 coding agent harness，全程冻结 GPT-6.3 Astra 权重，把 15 项 DexBench 任务均值从 44.7% 推到 76.3%。
- **CRANE（`arXiv:2612.42946`）把这条路线推到极端**：现成 VLM 完全免训练，固定代码负责演示动作回放、逆运动学与安全路由，每场地约 10 分钟手导工作区录制、每物体 1 次演示，在两台不同 SO-101 与不同场地之间零重训迁移。

把六篇放在同一天读，才能看到单看任何一篇都看不到的东西：**它们其实在共同回答同一个工程问题——「共享什么、冻结什么、现场绑定什么」**。按场景依赖度从低到高排开，正好构成 L1 数据侧词表 → L2 控制侧原子 → L3 进程侧工具/记忆 → L4 系统侧技能库与免训练 harness 的四层接口栈；越靠下越倾向「冻结中枢、现场绑定」。这是本雷达第 13 天，也是 D10「技能共享与开源生态」首次作为主领域，至此手册 10 类子领域全部覆盖。

## 三、文献卡片

### 卡片 1 · DexHarness: Harness Learning for Dexterous Manipulation

- **arXiv**：`arXiv:2612.42300`（2026-12-25 提交，技术报告落款 2026-12-24）
- **机构**：KRAFTON AI、Yonsei University、KAIST、Ludo Robotics（arXiv HTML 首页 `ltx_authors` 逐字核对）
- **主页 / 代码**：https://krafton.ai/blog/dexharness/（摘要与 abs 页 Comments 均声明在项目页公开代码；论文 HTML 未给出独立仓库 URL）
- **一句话定位**：把基础模型的「预训练 + 后训练」范式迁移到 **agent harness 学习**本身，在不更新底层前沿模型权重的前提下，把灵巧手操作成功率提升 +31.6pp。
- **核心方法**：预训练阶段由 coding agent 跨任务分析执行轨迹，提炼共享操作原则与 Table 3 中的 **6 个通用工具**（含 expect_touch 预期接触标志与异常接触停机）；后训练阶段并行针对每项任务独立优化策略（技能以 When/Do/Check/Adjust 结构写出），再汇总成一个共享技能库，推理时由模型按技能索引自行决定查阅哪些技能。两阶段全程保持 GPT-6.3 Astra 权重冻结，与底层模型的接口是固定机器人接口。
- **关键数字（均来自 arXiv 原文摘要 / §4.1 / §5 / Figure 1）**：
  - 15 项 DexBench 任务均值：Base harness **44.7%** → 预训练后 **60.7%** → 后训练加入任务技能库 **76.3%**（+31.6pp 为派生量）；对照 FastWAM Joint 18.9%、OpenWAM α 24.8%（Figure 1，参考动作模型为全划分已发表结果）。
  - 同一 DexHarness **不做任何重优化**迁到 GPT-6.2 Astra：DexBench 19.7%→42.3%（+22.6pp 派生）；HandsOn 8 项任务 56.3%→67.5%（正文 §5.1）。
  - 真机（7-DoF Franka Research 3 + 12-DoF RobotEra XHand1，2 项任务各 5 次，3 个 RGB 视角 + 本体感受 + 指尖接触力）：仅适配硬件相关工具与参数，均值 40%→70%（+30.0pp 派生，正文 §5.2）。
  - 单任务示例：拾起袋子从双手改为单手捏褶皱，5%→75%；拧螺栓从 55%→80%（§4.2–4.3）。

![图 1：DexBench 15 项任务逐项成功率（Figure 1）。图源：arXiv:2612.42300 原文 Figure 1。这张图证明了 44.7%→76.3% 的 +31.6pp 不是单一任务拉高，而是 15 项任务中 11 项出现 +10–+90pp 提升、其余 4 项本来已达 85–100% 的系统性增益；同时空心圆（Base Harness）与实心圆（DexHarness）在同一冻结权重下对照，把增益干净地归因到共享工具与技能库而非模型参数。](assets/2612.42300__fig1.png)

### 卡片 2 · Uni-MemRSI: Recursive Self-Improvement through Generalizable Memory for Robot-Use Agents

- **arXiv**：`arXiv:2612.41662`（2026-12-25 提交）
- **机构**：Unix AI、Harbin Institute of Technology、Zhejiang University、Southeast University（HTML `ltx_authors` 逐字核对；部分作者仅列邮箱未列单位，按原文如实呈现）
- **主页 / 代码**：https://upstream001.github.io/Uni-MemRSI-page/（项目页，正文与引用中出现；未见独立仓库 URL）
- **一句话定位**：非参数化递归自我改进（RSI）框架，把「可复用操作工具」与「场景依赖的参数绑定」显式分离，让成功流程跨布局复用而不重放陈旧坐标。
- **核心方法**：回合内，Astra planner 在持久 Python 会话中组合与修订参数化工具，多视图几何（交叉视图像素匹配、三角测量、射线—平面求交）把工具参数绑到当前观测；跨回合，MemRSI 分开保存「最新成功工作流及其工具」与「独立的失败诊断」，成功只更新成功参考、确认失败只更新失败诊断，从而避免一次失败污染已验证流程。可选的主动立体接口从腕相机 RGB 重建局部几何，用于遮挡下的抓取选择与间隙检查。整个过程的 planner 权重固定。
- **关键数字（arXiv 原文摘要 / 正文 / Figure 2）**：
  - RoboDojo 上 **1,700 回合**均分四项能力得均分 **94.35**、成功率 **93.15%**（摘要与正文 §1）。
  - 任务级记忆在 5 个任务的匹配布局评测中，把汇总成功率从 **40%（20/50）** 提到 **66%（33/50）**，+26.0pp 为派生量；关键插入 3/10→10/10、fold_clothes 4/10→9/10、标准笔记本+耳机变体 3/10→4/10（正文）。
  - 失败恢复示例：逆运动学在运动开始前拒绝初始目标时，工具自动把目标抬高 **1.2 mm** 重试；同一共享技能 `deposit(θ)` 以不同 θ 绑定左右臂与不同偏航角（Figure 1/2）。

![图 2：通过参数绑定实现技能复用（Figure 1）。图源：arXiv:2612.41662 原文 Figure 1。这张图证明了「共享技能」的可迁移单位不是轨迹也不是权重，而是带参数槽的工具：`deposit(arm, bxy, yaw, pitch)` 同一个共享函数，以 θ₁=(left, p₁, −38°, 60°) 与 θ₂=(right, p₂, +62°, 60°) 分别完成蓝色箱中的玩具车与两台运动相机放置，且两次调用都在松爪前验证到达释放位姿。](assets/2612.41662__fig1.png)

### 卡片 3 · AtomBFM: A Humanoid Behavior Foundation Model with Composable and Extensible Control Atoms

- **arXiv**：`arXiv:2612.42238`（2026-12-25 提交）
- **机构**：Shanghai Innovation Institute College of Future Information Technology、Fudan University、New York University Abu Dhabi、Humanoid Robot (Shanghai) Co., Ltd.（HTML `ltx_authors` 逐字核对）
- **主页 / 代码**：论文未给出独立项目页或仓库链接（HTML 中出现 `huggingface.co/datasets/bones-studio/seed` 为引用数据集，非本文发布物）
- **一句话定位**：把人形行为基础模型（BFM）的控制接口改造成「可组合、可扩展的控制原子」，让用户在线选择、组合与修改每个原子的目标值。
- **核心方法**：每个原子代表一个可独立指定目标值的控制量（如右手腕位置、根节点朝向、躯干高度、身体宽度、腕距、左右肘角）；预训练阶段从参考动作采样「部分原子命令」并配 Whole-body 参考奖励，学出全身协调先验；后训练阶段**无参考动作**，直接从机器人模型（关节限位、根节点范围）构造静态/动态目标，用在线仿真任务奖励优化目标执行，并以对冻结预训练策略 π_pre 的 KL 正则保住全身协调。扩展新控制量无需动作演示，只需按同一流程追加原子。
- **关键数字（arXiv 原文摘要 / 正文 / Table 3）**：
  - 运动跟踪预训练使用重定向到 Unitree G1 的 **41,187** 条参考动作；留出 **11,603** 条动作作跟踪测试集（正文）。
  - 扩展原子静态控制误差：Top height **29.77 ± 0.01 cm → 0.70 ± 0.09 cm**，Body width 38.41→0.61 cm，Wrist distance 29.34→0.52 cm（Table 3(a)）。
  - 29-DoF Unitree G1 真机三任务：Wrist target reaching **10/10**、Top height during locomotion **10/10**、Online wrist control **9/10**（正文真机表）。
  - 消融：直接「从零后训练」静态/动态位置误差 74.74 cm / 74.56 cm，而 AtomBFM-post 为 2.08 cm / 1.38 cm（正文）。

![图 3：AtomBFM 两阶段学习框架（Figure 2）。图源：arXiv:2612.42238 原文 Figure 2。这张图证明了「共享协调先验」与「现场目标绑定」的分工：预训练用参考动作采样部分原子命令学 π_θ，后训练用机器人模型构造命令、以任务奖励 r_t^post 优化并加冻结 π_pre 的 KL 正则，使新目标值可在线组合而不毁掉全身协调。](assets/2612.42238__fig1.png)

### 卡片 4 · CRANE: Training-Free Robot Manipulation with a VLM Agent, One Wrist Camera, and One Demonstration per Object

- **arXiv**：`arXiv:2612.42946`（2026-12-26 提交）
- **机构**：Oakland University（Computer Science and Engineering）、University of Florida（Department of Computer & Information Science & Engineering，HTML `ltx_authors` 逐字核对）
- **主页 / 代码**：https://github.com/sunnyraj10411/CRANE（摘要末句与 HTML 正文一致，含搭建说明）
- **一句话定位**：完全免训练的 agent harness 方案——现成 VLM + 单个腕相机 + 每物体 1 次演示 + 一次手导工作区录制，就能在低成本 SO-101 上超过已发表微调 VLA。
- **核心方法**：一次性现场设置（Setup）包含约 10 分钟手导工作区录制（确定每 3 cm 方格的安全地板/天花板高度、关节限位）、腕相机桌面扫描及每物体 1 次演示；运行时现成 VLM（Qwen / GPT / Claude 类，无训练）读取任务提示与「腕图 + 目标框 + 机械臂位姿 + 上一动作结果」，输出一个 JSON 动作；固定代码（Action functions + Translator）负责演示动作回放、逆运动学与安全路由，并拒绝任何超出录制工作区的移动。无外部相机、无深度传感器、无相机标定。
- **关键数字（arXiv 原文摘要 / 正文）**：
  - VLA-REPLICA 10 任务 **120/150 = 0.80**，10 项中 9 项最高；最强已发表微调 VLA 为 **0.53**（+27.0pp 为派生量；**注意基线为文献已发表值，非同平台重跑**）。
  - 第二台 SO-101 换不同腕相机，相同代码/提示/模型，7 项共享任务 **27/35**，第一台对应 **82/105**（摘要）。
  - 第二台搬到厨房台面、不重复任何设置：**41/50 = 0.82**，第一场地 **65/80 = 0.81**（摘要）。
  - 现场设置成本约 **~10 min** 手导录制 + 自动桌面扫描；安全地图按 3 cm 方格记录地板与天花板高度（Figure 2/3）。

![图 4：CRANE 系统总览（Figure 2）。图源：arXiv:2612.42946 原文 Figure 2。这张图证明了「免训练共享」的工程形态：灰色 Setup 每场地只做一次，紫色 VLM 完全不训练只输出 JSON，蓝色固定代码把高层动作翻译成经安全校验的关节运动并把「done / refused」反馈回腕相机观测；现场绑定全部集中在工作区安全地图与每物体一次演示，而非模型权重。](assets/2612.42946__fig2.png)

### 卡片 5 · LazyRUA: Why Plan Again When You Can Act?

- **arXiv**：`arXiv:2612.42814`（2026-12-26 提交）
- **机构**：The Hong Kong University of Science and Technology (Guangzhou)、The University of Hong Kong、Tongji University、Central South University、Tsinghua University、Sun Yat-sen University、Academy of Mathematics and Systems Science, CAS、Microsoft Research（PDF 首页机构脚注逐字核对）
- **主页 / 代码**：论文未给出独立项目页或代码仓库链接
- **一句话定位**：选择性重规划框架，让一次 27B planner 调用驱动多轮本地感知与执行，把「技能复用」从准确率问题改写为中枢调用的经济学问题。
- **核心方法**：轻量控制器在每个工具结果后更新一份紧凑的规划表征 Z（slots），用配对反事实监督学习「执行结果如何改变 planner 隐表征与操作选择」；若存在通过执行检查的局部程序（测量、确认抓取、由最新证据续接动作），就直接本地执行，只有无任何合格局部程序时才 Refresh 并回退 27B planner 重新初始化与生成程序。
- **关键数字（arXiv 原文摘要 / 正文 / Table 1–2 / Figure 1）**：
  - **400 个配对 LIBERO 回合**：Fast-RUA 89.75% → LazyRUA **88.75%**（−1.0pp 派生），保留 359 次成功中的 **355** 次（7 得 3 失）；planner 调用 **8.99 → 6.62 次/回合**（−26.3% 原文/派生一致），活跃时间 **15.04 → 13.38 s**（−11.0% 原文/派生一致）。
  - 达到 50% 完成度的调用预算从 **7 次降到 4 次/回合**（摘要）。
  - 与「只本地做观测与抓取」的变体比：调用 7.86→6.62（−496 次累计调用），成功率 87.75%→88.75%（+1.0pp，Figure 1）。

![图 5：计划复用与选择性重规划（Figure 2）。图源：arXiv:2612.42814 原文 Figure 2。这张图证明了共享规划的复用粒度可以是「程序槽 + 局部程序」而非整个轨迹：turn τ 由 27B planner 初始化 Z₀ 与程序，turn t 本地用新测量直接执行合格程序，turn t+1 无合格程序才 Refresh 回 27B，turn t+2 再恢复本地执行——中枢只在必要时被唤醒。](assets/2612.42814__fig1.png)

### 卡片 6 · JoyBench 1.0: A Benchmark and Paired Egocentric Dataset for Long-Horizon Robotic Manipulation

- **arXiv**：`arXiv:2612.41875`（2026-12-25 提交）
- **机构**：JoyBench Team — JD.com、Peking University、Xi'an Jiaotong University（HTML 文末脚注 `1 JD.com, 2 Peking University, 3 Xi'an Jiaotong University` 逐字核对；摘要指出依托 JD Cloud 真实场景与资源）
- **主页 / 代码**：论文未给出独立项目页或代码仓库链接
- **一句话定位**：把 1,000+ h 人类第一人称演示与 20 个长时程家庭操作仿真任务，通过 **11 个共享原子动作**对齐的数据—基准耦合体，为「数据侧共享什么」立下口径。
- **核心方法**：FastSim 统一多后端仿真平台（100+ 家庭场景、4,000+ 标注资产）配置驱动地自动生成布局、机器人演示与物理评测，联合评分全任务成功、子目标依赖与执行质量；20 个多阶段任务分固定基座 10 项、单房间移动 5 项、跨房间移动 5 项；人类第一人称演示覆盖 135 种家庭任务类型，与仿真任务通过 11 个共享原子动作对齐（Pick up / Place / Navigate / Insert / Open / Close / Press / Reach-extend / Wait / Rotate-flip / Turn body）。
- **关键数字（arXiv 原文摘要 / 正文 / Figure 4）**：
  - **20** 个仿真任务类型 / **77** 个任务—动作对；**135** 个人类任务类型 / **286** 个任务—动作对；**11** 个共享原子动作；**1,000+ h** 标注第一人称演示；**100+** 场景、**4,000+** 资产（摘要与 Figure 4）。
  - 原子动作分布高度倾斜：Pick up 在仿真 20 类/26.0%、人类 110 类/38.5%；Place 20 类/26.0% vs 100 类/35.0%；Navigate 10 类/13.0% vs 50 类/17.5%（Figure 4）。
  - 最强基线 **π0.5 总成功率仅 15.1%**；闭环 GPT-6-Astra 智能体擅长简单抓放但受困于精度关键操作，**没有任何方法完成任何一项移动操作任务**（摘要）。

![图 6：仿真与人类任务类型的原子动作覆盖对比（Figure 4）。图源：arXiv:2612.41875 原文 Figure 4。这张图证明了「共享原子词表」本身既是接口也是瓶颈：11 个动作里 Pick up / Place / Navigate 三项就占了仿真 77 对中的 64.9%（50/77，派生）、人类 286 对中的 90.9%（260/286，派生），而 Insert / Open / Press 等精度关键动作在人类侧分别只有 5 / 3 / 2 类；这直接解释了 π0.5 只有 15.1%、智能体在移动与精度任务上全面失守。](assets/2612.41875__fig4.png)

## 四、横向对照

| 工作 | 共享 / 冻结的单位 | 现场绑定的单位 | 是否改底层权重 | 数据 / 设置规模 | 泛化证据（同协议口径） | 实时性 / 成本 | 代码与权重 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DexHarness `2612.42300` | 6 共享工具 + 共享指令 + 覆盖 15 任务的技能库；GPT-6.3 Astra 冻结 | 具体任务技能选择、硬件相关工具与参数 | 否（只训 harness） | 15 项 DexBench（泛化划分随机场景子集，每任务 20 未见场景） | 44.7→76.3%；GPT-6.2 19.7→42.3%；HandsOn 56.3→67.5%；真机 40→70% | 两阶段 coding agent 训练；推理走模型调用工具 | 项目页声明公开代码（`krafton.ai/blog/dexharness/`），无独立仓库 URL |
| Uni-MemRSI `2612.41662` | 参数化 Python 工具 + 成功流程/失败诊断；Astra planner 权重固定 | 多视图几何在线求解目标位姿与偏航、工具参数 θ | 否（非参数化 RSI） | RoboDojo 1,700 回合 | 总均分 94.35 / SR 93.15%；匹配布局 40%(20/50)→66%(33/50)；关键插入 3/10→10/10 | 记忆降重复任务运行时间；1.2 mm IK 重试 | 项目页含视频与结果，未见仓库链接 |
| AtomBFM `2612.42238` | 41,187 参考动作预训练出的全身协调先验 + 可组合控制原子 | 在线指定/修改/扩展每个原子的目标值 | 是（预训练 + 免参考后训练，π_pre 冻结作 KL 锚） | 41,187 参考动作；11,603 测试动作；Isaac Lab + 29-DoF G1 | Top height 29.77→0.70 cm；G1 真机 10/10、10/10、9/10 | 在线目标组合与修改；未报推理延迟 | 未见代码与权重公开 |
| CRANE `2612.42946` | 固定高层动作函数 + 确定性 IK / 安全路由；现成 VLM 免训练 | 每场地 ~10 min 手导安全地图、桌面扫描、每物体 1 次演示 | 否（完全免训练） | VLA-REPLICA 10 任务 150 试次；2 台 SO-101 | 120/150=0.80 vs 已发表微调 VLA 0.53；第二臂 27/35；新场地 41/50=0.82 vs 65/80=0.81 | 每场地一次性设置；单腕相机无标定 | github.com/sunnyraj10411/CRANE（含搭建说明） |
| LazyRUA `2612.42814` | 27B planner + 局部程序库 + 紧凑槽表征 Z（planner 冻结） | 每次工具结果的在线测量与程序选择 | 否（只训轻量控制器） | 400 配对 LIBERO 回合 | 89.75→88.75%（−1.0pp），保留 355/359 成功；调用 8.99→6.62（−26.3%）；活跃时间 15.04→13.38 s（−11.0%） | 50% 完成调用预算 7→4 次/回合 | 未见代码链接 |
| JoyBench `2612.41875` | 11 个共享原子动作 + 任务—动作对齐口径 | FastSim 配置驱动布局、场景与资产实例化 | 不适用（基准与数据集） | 20 仿真任务 / 100+ 场景 / 4,000+ 资产 / 1,000+ h 演示 / 135 人类任务类型 | π0.5 15.1% overall；无方法完成移动操作 | 全任务 + 子目标依赖 + 执行质量联合评分 | 未见独立仓库链接 |

![图 7：第 16 类自绘分析图 · 技能共享的四层接口契约与同协议增益/代价。左 panel 按场景依赖度排列 L1–L4，蓝色为共享/冻结、橙色为现场绑定；右 panel 为各文同一协议内的基线→方法哑铃图，保留 LazyRUA 的 −1.0pp 反例。数据源：charts/data.json，每个数字含 `_src`。](assets/charts/16_skill_interface_stack.png)

## 五、深度解读

### 5.1 第一性追问：为什么「共享接口契约」恰好在 2026 年 12 月成立？

这不是一次偶然的集体灵感，而是三个条件在同一时间窗汇合的结果。

**条件一：通用 VLM/VLA 的高层规划与视觉定位能力越过了「够用阈值」。** DexHarness 敢全程冻结 GPT-6.3 Astra，CRANE 敢把 Qwen/GPT/Claude 原封不动接进控制回路，Uni-MemRSI 敢固定 Astra planner 权重，前提都是「模型已经能读懂腕相机目标框、写出结构化动作、判断任务进度」。当底层能力尚在爬坡时，共享的必然是权重本身；一旦越过阈值，可复用的价值就从「模型参数」转移到「模型与物理世界之间的接口」。

**条件二：部署异质性使「共享权重」的边际收益快速衰减。** 机器人领域天然存在运动学、手指数、相机数量与安装角、房间布局、安全边界的离散差异。DexHarness 的迁移横跨 GPT-6.2/6.3、HandsOn 与 Franka+XHand1 真机；CRANE 的两台 SO-101 甚至用了不同舵机电压（7.4 V vs 12 V）、不同相机型号与视角。在这种分布下，把场景差异压进同一个权重张量是低效的；把差异显式赶进「现场绑定」一侧，权重或代码才能保持可搬动。

**条件三：接口层迭代的成本结构远优于权重层。** 写/改一个 Python 工具、一条 When/Do/Check/Adjust 技能、一份 3 cm 安全地图或一组原子目标值，迭代周期是分钟到小时级，且可用 coding agent 并行搜索（DexHarness 的后训练就是按任务并行）或用反事实监督廉价训练轻量控制器（LazyRUA）；而微调 VLA 要重采演示、重跑 GPU 小时。当「改外围」比「改底座」便宜一个数量级且收益相当甚至更高时，生态的共享单位必然沿着成本梯度迁移。

### 5.2 跨论文综合判断：共同假设与隐藏分歧

**共同假设**：六篇都默认「控制逻辑 / 技能结构」与「场景参数 / 物理实例」可以分离，而且这个分离点可以**被显式写下来**——写成原子动作词表、控制原子、参数化工具的参数槽、技能库的 When/Do/Check/Adjust、或固定高层函数与工作区安全地图。这与前几期「本体作为一等状态变量」（12-27）、「显式空间状态三层栈」（12-26）形成呼应：连续三天指向同一件事——**具身智能正在把过去藏在端到端权重里的隐式状态，逐层拆成有名字、有权限、可校验的接口**。

**隐藏分歧一：冻结线画在哪一层。** JoyBench 停在 L1 数据侧词表（共享 11 个原子动作，但策略本身仍要训练且 π0.5 只有 15.1%）；AtomBFM 下探到 L2 控制侧原子，但代价是必须预训练 + 后训练，底层策略权重在动；Uni-MemRSI 与 LazyRUA 把冻结线放到 L3 进程侧工具与规划表征；DexHarness 与 CRANE 则推到 L4 系统侧，把底座彻底冻结甚至免训练。**越靠下越「冻结中枢、现场绑定」，同时越依赖上层模型已经足够强**。这不是谁取代谁，而是一条随底座能力移动的冻结线。

**隐藏分歧二：接口是「学出来的」还是「定死的」。** DexHarness 用 coding agent 学工具与技能、AtomBFM 用参考动作与 RL 学原子先验、LazyRUA 用配对反事实监督学轻量控制器；而 CRANE 明确把高层函数与 IK/安全路由写成固定代码、JoyBench 手工定义 11 个原子动作。有趣的是，两者在各自场景都拿到了大增益——说明**接口的「显式性」比「是否由梯度学出」更关键**，学习只决定接口内容的丰富度，不决定接口是否存在。

**互相印证而非独立重复**：DexHarness 的 44.7%→60.7%→76.3% 把「共享工具」和「任务绑定」两段收益拆开记账，恰好给 Uni-MemRSI 的「工具复用 + 参数绑定」提供了同方向的量化佐证；而 Uni-MemRSI 在 planner 权重固定下拿到的 +26.0pp，又反证了 DexHarness 冻结 Astra 不是能力妥协，而是接口设计的主动选择。

### 5.3 反直觉 / 反共识观点（三条，均有证据）

1. **「更强的开源生态不一定是放出更大的模型，可能是放出更薄的接口。」** 主流直觉把开源等同于权重与数据规模，但本期增益最大的两项（DexHarness +31.6pp、CRANE +27.0pp 相对已发表基线）都发生在底层权重完全不动的情况下；DexHarness 甚至把同一份 harness 直接搬到上一代 GPT-6.2 Astra（19.7%→42.3%）而**无需针对该模型重优化**。这意味着接口的跨代际复用价值可能高于权重本身。
2. **「免训练 + 每物体一次演示，可以在标准基准上反超微调 VLA。」** CRANE 在 VLA-REPLICA 10 任务上 120/150 = 0.80，对比已发表最强微调 VLA 0.53，且同一套代码/提示/模型换臂、换场地都保持 0.77–0.82 区间。当然这条证据必须挂上「基线非同平台重跑」的口径警示（见第七节），但它至少动摇了「每个新机器人/新场景必须微调 VLA」的行业默认前提。
3. **「共享接口的目标函数不是单点成功率，而是每次中枢调用的边际价值。」** LazyRUA 主动接受成功率 89.75%→88.75% 的 −1.0pp 回退，换来 planner 调用 −26.3%、活跃时间 −11.0%、50% 完成预算 7→4 次。若按「成功率最大化」的单一尺子，这个设计会被判为退步；按「部署成本 × 成功率」的尺子，它是最优。这与 12-25 发现的「换一把 anytime 尺子就换第一名」是同一个计量学问题的两次显影。

### 5.4 可迁移方法论：接口契约先于共享资产

把六篇抽象成一条工程原则：**设计任何跨场景、跨本体、跨代际的具身系统时，先写下「共享/冻结什么、现场绑定什么、绑定证据从哪来、失败时更新哪一侧」四栏契约，再决定要不要训练模型。**

- 绑定证据可以来自多视图几何（Uni-MemRSI）、腕相机目标框与手导安全地图（CRANE）、机器人模型关节限位与任务奖励（AtomBFM）、或局部程序执行检查（LazyRUA）——**证据来源决定了系统能安全迁移到多远**。
- 失败更新必须分侧：Uni-MemRSI 的「成功只更新成功参考、确认失败只更新失败诊断」是极低成本却高价值的工程纪律，避免把一次偶发失败写进可复用工具而污染后续所有场景。
- 评测必须给出「接口的复用账」：不只报成功率，还要报共享工具/程序数、现场一次性设置耗时、中枢调用次数与跨代际/跨本体零重训证据。否则「共享」只是一个修辞。

![图 8：已收录笔记按子领域分布（第 13 天）。本期 D10 首次作为主领域，10 类子领域至此全部覆盖；D02/D03/D08 各 2 篇，其余各 1 篇，共 13 篇。数据源：charts/data.json，按 PLAYBOOK 第九节已收录清单逐条计数。](assets/charts/01_domain_distribution.png)

![图 9：同一协议内的关键成功率/成本对照（六组口径各异不可横比）。数据源：charts/data.json，每个数字附 `_src`。](assets/charts/02_success_compare.png)

![图 10：技能共享单位的四阶段演进时间线（定性示意，年份非精确节点）。数据源：charts/data.json。](assets/charts/03_paradigm_timeline.png)

![图 11：本期六篇代表工作的五维能力雷达（0–5 为定性归纳示意，非论文原始分数）。数据源：charts/data.json。](assets/charts/04_capability_radar.png)

## 六、对研究与工程的启示

1. **立项时先画「冻结线」而不是先选底座。** 若目标是快速跨场地/跨本体部署，优先评估「现成 VLM + 固定高层函数 + 现场一次性标定」能否达标（CRANE 路线），再决定是否需要训练/微调；只有当精度关键操作或连续控制裕度不足时，才把冻结线下移到 L2/L3（AtomBFM / Uni-MemRSI）甚至动权重。
2. **把接口做成可记账、可回滚的版本化资产。** DexHarness 的 When/Do/Check/Adjust 技能、Uni-MemRSI 的成功参考与失败诊断分离、LazyRUA 的局部程序执行检查，本质上都是「带生效条件与验证器的代码」。建议按「工具/技能 + 适用条件 + 验证信号 + 失败回滚」四元组入库，而不是存一段不可解释的轨迹。
3. **评测要加三列新指标**：共享资产复用率（跨任务/跨本体被调用的比例）、现场一次性绑定成本（分钟数、演示次数、标定设备）、中枢调用经济账（planner calls/回合、活跃秒数）。这会直接改变选型结论——LazyRUA 的 −1.0pp 只有在第三列存在时才可被正确评价。
4. **数据侧共享先统一「动作词表」再谈规模。** JoyBench 的 11 个原子动作把 1,000+ h 人类第一人称演示与 20 个仿真任务接上，但其分布高度倾斜（Pick up / Place / Navigate 占人类 286 对中的 90.9%，由 Figure 4 的 110+100+50 派生）。做跨源数据对齐时，应先统计长尾原子覆盖率，再决定是补数据还是补动作词表，避免「小时数很大、可用监督很窄」。
5. **把安全边界当作接口的一部分而非后处理。** CRANE 把每 3 cm 安全地板/天花板高度与工作区拒绝逻辑写进 Translator，Uni-MemRSI 把 IK 拒绝后的 1.2 mm 重试写进工具本身——两者都把物理可执行性前移到接口契约里，这是低成本平台能免训练稳定运行的前提。

## 七、边界与未解问题

- **基线口径不可等同同平台重跑**：CRANE 的 0.53 来自 VLA-REPLICA 已发表最强微调 VLA 结果，并非在作者同一套两台 SO-101 与同一腕相机上重跑；+27.0pp 是派生差值，方向有参考价值但不可当作严格受控增益。其第二臂 27/35 与第一臂 82/105 同样是不同任务子集（7 项共享任务）与不同分母。
- **DexHarness 的评测划分有细微不对等**：Figure 1 明确说明 harness 各变体在泛化划分的同一随机子集上评测，而六个参考动作模型用的是全划分已发表结果；15 项任务中 3 项已达 85–100%（增益 0）、1 项（Threading a leg）两端均为 0%，且真机仅 2 任务×5 次，样本量小。
- **「共享技能库」的规模表述须准确**：DexHarness 原文 Table 3 给出 6 个预训练共享工具，并说明后训练汇总成共享技能库、覆盖 15 项 DexBench 任务，但并未给出「15 个技能」这一精确数量；本笔记与图表均按「6 共享工具 + 覆盖 15 项任务的技能库」表述，不臆造技能条数。
- **跨论文数字不可纵向横比**：六组成功率/成本来自不同任务集、基座、仿真器与真机平台，所有 Δpp、Δ 次数与百分比变化均为派生量并已在 `charts/data.json` 的 `_src` 与图底脚注标注；第 16 类图与能力雷达中的层序、定性评分为归纳示意，不是原始分数。
- **开源与可复现性不均衡**：仅 CRANE 给出明确代码仓库（`github.com/sunnyraj10411/CRANE`）；DexHarness 在项目页声明公开代码但论文 HTML 未给独立仓库 URL；Uni-MemRSI 有项目页；AtomBFM、LazyRUA、JoyBench 在论文中未见独立代码/权重链接。生态叙事要成立，后续需要统一的接口契约规范与可复现评测包。
- **共性未解难题**：JoyBench 上「没有任何方法完成任何一项移动操作任务」且 π0.5 仅 15.1%，说明**接口契约解决了「可迁移」但远未解决「长时程精度与移动操作」**；LazyRUA 的 −1.0pp 也表明省调用并非免费；Uni-MemRSI 与 LazyRUA 主要证据在 RoboDojo/LIBERO 仿真，跨本体真机证据仍薄。

## 八、文献清单

1. Dongjae Jeon, Hyunseung Kim, Kangwook Lee. *DexHarness: Harness Learning for Dexterous Manipulation*. arXiv:2612.42300, 2026-12-25. https://arxiv.org/abs/2612.42300 ｜ 项目页：https://krafton.ai/blog/dexharness/
2. Zefan Feng, Yaoyu Yang, Tianqi Ni, Zhi Tao, Sifan Zhou, Fengyu Yang. *Uni-MemRSI: Recursive Self-Improvement through Generalizable Memory for Robot-Use Agents*. arXiv:2612.41662, 2026-12-25. https://arxiv.org/abs/2612.41662 ｜ 项目页：https://upstream001.github.io/Uni-MemRSI-page/
3. Chao Yang, Yiqing Sun, Hao Huang, Chong Yu, Zhengquan Mao, Boyang Xing, Tao Chen. *AtomBFM: A Humanoid Behavior Foundation Model with Composable and Extensible Control Atoms*. arXiv:2612.42238, 2026-12-25. https://arxiv.org/abs/2612.42238
4. Sunny Raj, Sumit Kumar Jha. *CRANE: Training-Free Robot Manipulation with a VLM Agent, One Wrist Camera, and One Demonstration per Object*. arXiv:2612.42946, 2026-12-26. https://arxiv.org/abs/2612.42946 ｜ 代码：https://github.com/sunnyraj10411/CRANE
5. Waikit Xiu, Zhiwei Chen, Boyuan Zheng, Jiye Liu, Yuanhao Bai, Zhongtao Rao, Ziyu Lin, Qiang Lu, Mingyang Zhao, Haoang Li, Xinhu Zheng. *LazyRUA: Why Plan Again When You Can Act?*. arXiv:2612.42814, 2026-12-26. https://arxiv.org/abs/2612.42814
6. JoyBench Team (Dongjiang Li, Chenshuo Wang, Yang Zhang, et al.). *JoyBench 1.0: A Benchmark and Paired Egocentric Dataset for Long-Horizon Robotic Manipulation*. arXiv:2612.41875, 2026-12-25. https://arxiv.org/abs/2612.41875

> 论文原始主图引用仅作学习研究，图注均已标注 arXiv 原文 Figure 编号与来源。全部自绘图表数据源见 `charts/data.json`（每个数字含 `_src`），当日快照归档于 `notes/2026-12-29-skill-interface-ecosystem/assets/charts/`。
