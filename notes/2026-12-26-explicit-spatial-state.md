---
date: 2026-12-26
slug: explicit-spatial-state
title: "空间能力已经过剩，卡点在那层状态：五篇工作把具身空间智能拆成编码、接口与记忆三层"
domain: D07
tags: [空间智能, 显式空间状态, SE(3)等变, 空间记忆, VLA]
papers:
  - "arXiv:2612.39846"
  - "arXiv:2612.40603"
  - "arXiv:2612.40587"
  - "arXiv:2612.41439"
  - "arXiv:2612.39390"
verified: true
---

## 一、本期一句话

2026 年 12 月 23–24 日提交的五篇工作，第一次把「具身空间智能」拆成可分别审计的三层——**L1 度量编码、L2 显式几何接口、L3 持久化空间记忆**——并给出同一个反直觉结论：通用 VLM 的单图公制度量编码已经超过五个专用深度模型（GPT-6.3 Astra [Max] AbsRel 0.0824、δ₁ 92.95% vs 最强专用模型 DA3 的 0.1615、74.08%），真正决定任务成败的不再是「看得准不准」，而是**空间信息以什么显式状态形式、由哪一层时钟与权限接入动作和记忆**：给策略直接多喂几何只涨 +4.5pp，加时间戳反而掉 −8.2pp，而把几何变成 SE(3) 关键帧、actor–target 关系或事件链接的实例历史，同一协议内增益可达 +38 至 +55pp。

![已收录笔记按子领域分布；D07（具身推理与空间智能）首次成为主领域](assets/charts/01_domain_distribution.png)

*图说：十天十篇笔记的子领域分布（数据来自 `charts/data.json` 与各日归档快照，按领域聚合计数）。今日 D07 首次作为主领域，与 12-25 的 D03 RUA 迁移考场、12-24 的 D05 接触一等公民、12-23 的 D08 后果记账形成递进：前几期追问「谁有权执行」，本期追问「行动所依据的空间状态本身该怎么表示」。*

## 二、本期主线

过去两周这条雷达已经连续记下几个「不是模型不够强，而是接口/权限/时钟没对」的证据：12-18 是动作表征，12-19 是视觉先验接到动作的那一层接口，12-23 是开环误差与闭环后果背离，12-24 是触觉被放在哪一层时钟，12-25 是 RUA 的冻结产物换个尺子就换冠军。今天这组论文把同一把手术刀对准了**空间**。

表面上五篇工作做的完全是不同事：一篇给 VLM 出公制度量重建考卷，一篇给人形机器人做几何关系动作模型，一篇用单条示范给冻结 VLA 加 SE(3) 关键帧引导，一篇建了跨越 6–11 周的真实办公室「老练机器人」基准，一篇给零样本目标导航做持久的「空间—传送门」记忆。但把它们按「空间状态被显式化到哪一层」排开，会看到一条非常干净的分层栈：

- **L1 · 度量编码（把空间变成可计算、可公度量的量）**：Spatial Coding First Exam（arXiv:2612.39846）让 VLM 把单张未标定 RGB 重建为可执行的 Blender 3D 程序，在 6 个数据集、120 个真实场景上联合考几何、语义与外观，并证实 GPT-6.3 Astra [Max] 在宏观 AbsRel 与 δ₁ 两项上同时压过全部五个专用深度模型。
- **L2 · 显式几何接口（把量变成策略能消费的条件变量）**：GRAM（arXiv:2612.40603）把立体 pointmap 里的信息拆成 actor、target、relation、proposal 四类 token，直接为 flow matching 动作专家生成 action proposals；EquiKey（arXiv:2612.40587）反其道而行，把几何压成一条稀疏的 SE(3) 等变 keypose 序列，作为**冻结** VLA 的高层时间调度目标。
- **L3 · 持久化空间记忆（让状态跨地点、跨会话存活）**：Seasoned Place（arXiv:2612.41439）用「事件链接的实例历史」回答「这个东西为什么被挪走了」，SPM-Nav（arXiv:2612.39390）用「Space 状态 + 经通行验证的 Portal」回答「这片区域我已经搜过、能不能直接穿过去」。

为什么这五篇必须放一起读？因为**单看任何一篇都会得出错误的主因归因**：只看 Spatial Coding Exam，会以为「几何能力够了，机器人自然就会了」；只看 GRAM，会以为「把几何 token 塞进策略就行」；只看 Seasoned Place，会以为「加时间历史就行」。五篇并排，加上各自表格里的消融链，才把真正的命题逼出来：**L1 能力已跨过可用阈值，L2 的接口切分与 L3 的状态持久化才是当下瓶颈；而「把更多信息喂进去」与「把信息变成有权限的状态」是两件完全不同的事。**

![具身空间智能范式演进：专用深度估计器 → VLA 用 2D 视觉目标反演动作 → 通用 VLM 原生度量编码跨过阈值 → 显式接口 + 持久空间状态](assets/charts/03_paradigm_timeline.png)

*图说：范式演进的定性归纳（时间线为阶段示意，非精确定年；节点依据见 `charts/data.json` 的 `_src`）。十二月的拐点不是「又多了一个 3D 模块」，而是通用 VLM 的度量编码第一次跨过了专用模型的阈值，同时端到端 VLA 的 2D 捷径被定量证伪，于是「显式状态该怎么分层」才成为可解的工程问题。*

## 三、文献卡片

### 卡片 1 · Spatial Coding First Exam：通用 VLM 的原生度量编码跨过专用模型阈值

- **标题**：Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space（空间编码第一考：评测 VLM 在度量空间中的原生空间编码能力）
- **arXiv**：2612.39846（[abs](https://arxiv.org/abs/2612.39846) / [HTML v1](https://arxiv.org/html/2612.39846v1)），提交 2026-12-23
- **机构**：arXiv HTML 正文未给出作者单位（按手册不按作者履历推测，如实留白）
- **项目主页 / 代码**：[项目页](https://ganwanshui.github.io/Spatial-Coding-First-Exam/) / 未见公开代码仓库
- **定位**：L1 能力边界裁定者——不再用 VQA 或深度估计单项考空间，而是要求 VLM 把真实场景直接写成可执行的三维程序，在公制尺度下联合核验几何、语义与外观。
- **核心方法**：给定单张 RGB 与明确写清度量单位、坐标约定、语义类别的任务指令，VLM 输出可执行 Blender 代码并估计相机内参；执行代码得到渲染结果后，用执行反馈与渲染 RGB 预览迭代改代码，最后从目标视角渲染，把深度图、语义图、RGB 与参考逐项比对。评测覆盖驾驶、室内、桌面三类环境共 120 个真实场景、6 个数据集，12 个 VLM 配置；配套 Sim2Sim2Sim 与 Real2Sim2Real 实验，验证重建场景里规划出的轨迹能否落到物理机器人上。
- **关键数字**（均来自 arXiv 原文，口径随注）：
  - **总体与深度精度（§4.2 / §4.4、Figure 6）**：GPT-6.3 Astra [Max] 在 12 个 VLM 配置中以总体重建分 **79.51** 排第一；六数据集等权宏观 AbsRel **0.0824**、δ₁ **92.95%**，而五个专用深度模型中最强的 Depth Anything 3（DA3）为 **0.1615**、**74.08%**——AbsRel 低 **48.95%**、δ₁ 高 **18.87pp**（原文报告值）。
  - **下游导航（Table C2，Room 五场景 15 trials）**：RGB-only 重建的成功率 **5/15 = 33.3%**，深度辅助重建 **9/15 = 60.0%**（+26.7pp，派生差值），Native GT Oracle 为 **15/15**；摘要同时说明三个仿真域里深度辅助均降低平均几何误差、提升聚合下游任务成功率。
  - **真机迁移（Real2Sim2Real）**：摘要与正文给出液体倾倒等湿实验与手机摆放等仿真验证；Table C2 附近正文明确报告某组三任务成绩为 RGB **0/3** vs 深度辅助 **3/3**（口径为三任务，不等同于上面 Room 十五条试次）。

![Spatial Coding First Exam 原文 Figure 2：单张 RGB + 度量指令 → VLM 迭代生成可执行 Blender 三维程序 → 目标视角渲染并按深度/语义/RGB 离线评分](assets/2612.39846__fig1.png)

*图源：arXiv:2612.39846 原文 Figure 2（Overview of Spatial Coding First Exam）。图意：这张流程图证明了「空间编码」被重新定义成**可执行的程序**而不是隐特征——注意 (a) 中模型自己估计相机内参、靠执行反馈与渲染预览闭环改代码，(b) 中真值标注与评分被严格隔离在离线侧。它支撑了本期 L1 判断：公制几何已可由通用 VLM 原生产出，但距离 GT Oracle 仍隔着「深度辅助能否进入下游」这一层接口。*

### 卡片 2 · GRAM：给视觉目标 VLA 硬塞几何没用，得把关系拆成动作提案

- **标题**：GRAM: Geometric Relational Action Model for Robotic Manipulation（GRAM：面向机器人操作的几何关系动作模型）
- **arXiv**：2612.40603（[abs](https://arxiv.org/abs/2612.40603) / [HTML v1](https://arxiv.org/html/2612.40603v1)），提交 2026-12-24
- **机构**：香港科技大学（HKUST）、小鹏机器人（XPENG Robotics）（arXiv HTML 首页逐字核实）
- **项目主页 / 代码**：[项目页](https://xpeng-robotics.github.io/gram/) / 未见公开代码仓库
- **定位**：L2 稠密接口代表——证明视觉目标条件会让策略学到 2D 捷径，且**捷径在额外喂入几何后仍占主导**，必须把交互实体的几何显式解耦为关系与动作提案。
- **核心方法**：三阶段统一模型。① 几何感知：FoundationStereo 从双目估计 pointmap；② 关系建模：target token 经语义匹配定位指令相关物体，actor token 由本体感觉状态定位双手，两组 token 各自从几何隐空间检索特征，两两枚举构造 relation token；③ 动作提案：proposal token 查询 relation token 生成 action proposals，为动作生成提供锚点，所有 token 表示共同条件 flow matching 动作专家。同时提出 RoboCasa-Geom，在横向位置 X、深度 Y、高度 Z 上做内插/外推、组合泛化与相对关系泛化，共 1,549 个测试用例（24 个任务）。
- **关键数字**（均来自 arXiv 原文，口径随注）：
  - **仿真主表（Table 1，RoboCasa-Geom 高度轴 Z）**：基线 DIAL **58.0%** → GRAM **71.1%**（+13.1pp，派生）；高度组合轴 Z×Y 47.4% → **62.2%**、Z×X 50.1% → **61.1%**；而纯深度轴 Y 65.3% → 65.3%、纯横向轴 X 59.9% → 61.3% 几乎不动。**增益高度集中在高度及其组合轴**，与真机关系高度任务互相呼应。
  - **真机（Table 2，IRON 人形机器人关系高度任务，每用例 10 trials）**：DIAL 平均 **40.0%** → GRAM **78.0%**（+38.0pp，派生）；原文称所有模型在约 **60k** 条遥操作轨迹上训练，且轨迹几乎全在 **90/100 cm** 桌高采集，未做微调。
  - **关键消融（Table 3，独立消融协议，勿与 Table 1 绝对值横比）**：DIAL **31.0%** → DIAL + 几何特征 **35.5%**（仅 +4.5pp，派生）→ 对 visual-goal 施加 0.5 dropout **55.0%**（较 DIAL +24.0pp，派生）→ 完整 GRAM **69.0%**（+38.0pp，派生）。

![GRAM 原文 Figure 2：双目 FoundationStereo pointmap → actor/target 定位 → 两两枚举 relation token → proposal token 生成动作提案 → 条件 flow matching 动作专家](assets/2612.40603__fig1.png)

*图源：arXiv:2612.40603 原文 Figure 2（Framework overview of GRAM）。图意：这张框架图把「几何」从一坨特征图拆成了**有主体、有对象、有关系、有提案**的显式结构——注意 actor token 来自本体感觉、target token 来自语义匹配，二者都去检索同一个几何隐空间，再两两枚举构造关系。它证明了 L2 的关键不是「有没有几何」，而是「几何有没有被组织成策略可查询的条件变量」。*

### 卡片 3 · EquiKey：冻结 VLA，只用一个不到 3M 参数的 SE(3) 关键帧预测器做一次示范适配

- **标题**：EquiKey: Object-Centric SE(3)-Equivariant Keypose Guidance for One-Shot VLA Adaptation（EquiKey：面向 VLA 单样本适配的以物体为中心 SE(3) 等变关键帧引导）
- **arXiv**：2612.40587（[abs](https://arxiv.org/abs/2612.40587) / [HTML v1](https://arxiv.org/html/2612.40587v1)），提交 2026-12-24，Comments 注明 **Accepted at ICLR 2027**
- **机构**：浙江大学 Grasp Lab、中国香港大学、Torch Kernel Co., Ltd.（arXiv HTML 首页逐字核实）
- **项目主页 / 代码**：[项目页](https://ycsh15151.github.io/EquiKey-Page) / 未见公开代码仓库
- **定位**：L2 稀疏接口代表——与 GRAM 构成「稠密关系 token vs 稀疏高层目标」的正面切分，主打**不改 VLA 主干、单条示范适配新任务**。
- **核心方法**：从一条新任务示范自动构造 keypose 监督，训练一个**参数量 < 3M** 的以物体为中心、SE(3) 等变的关键帧序列预测器 EquiKey；执行时按时间调度把这些关键帧作为高层几何目标，条件一个预训练的 keypose-conditioned VLA（EquiKey-VLA）生成稠密连续动作，VLA 主干全程冻结；训练中用模态 dropout 提升对预测误差的鲁棒性。等变性保证物体整体平移/旋转时关键帧同步变换，从而把单示范里学到的三维构型迁移到新位姿。
- **关键数字**（均来自 arXiv 原文，口径随注）：
  - **仿真（Table 1，RoboTwin 2.0 十个 one-shot OOD 任务，每任务 100 rollouts）**：Easy **77.1%**、Hard **76.9%**，分别比最强 VLA 基线高 **42.5pp / 44.6pp**，比最强任务专用 one-shot 适配基线高 **26.5pp / 33.6pp**（原文摘要以百分比表述，口径为均值差）；Easy 的 π0.5 基线为 **34.6%**。
  - **真机（Table 2，UR5，Task-OOD 3 任务×20 rollouts）**：Ours **73.3%** vs 最强基线 π0.5+LoRA **18.3%**（+55.0pp，派生）；同表 π0 10.0%、π0.5 11.7%、X-VLA 3.3%、FLA 15.0%、FTM 15.0%；空间 OOD（Area-OOD）Ours **66.7%**，最强基线 13.3%。
  - **消融（Table 3，RoboTwin Easy / Hard）**：Oracle 关键帧 **85.7 / 84.1**，Ours **77.1 / 76.9**；非等变预测器 **42.1 / 40.8**（−35.0pp / −36.1pp，派生）；Dual Stream 73.8 / 75.4；Action Expert 59.7 / 61.4；w/o Keypose **34.6 / 32.3**；w/o Dropout 72.7 / 71.1；Reach Scheduler **61.3 / 59.0**；Interp. Planning **55.6 / 53.5**。

![EquiKey 原文 Figure 2：单条示范自动构造 keypose 监督 → 预训练 EquiKey-VLA → 新任务仅训练轻量 EquiKey 预测器](assets/2612.40587__fig2.png)

*图源：arXiv:2612.40587 原文 Figure 2（Framework of the proposed method）。图意：这张方法图证明了「冻结主干 + 轻量几何接口」的可行性——把适配对象从整个 VLA 收缩到 <3M 参数的 SE(3) 等变 keypose 预测器，稀疏关键帧作为高层目标由时间调度器逐段交给冻结的 VLA 生成稠密动作。它与 GRAM 的 Figure 2 放在一起，恰好是 L2 的两种极端切分。*

### 卡片 4 · Seasoned Place：把「时间」和「事件」拆开考，时间戳在 OOD 下反成噪声

- **标题**：Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots（Seasoned Place：面向「老练机器人」的空间理解基准）
- **arXiv**：2612.41439（[abs](https://arxiv.org/abs/2612.41439) / [HTML v1](https://arxiv.org/html/2612.41439v1)），提交 2026-12-24
- **机构**：首尔大学（Seoul National University）、韩国科学技术院（KAIST）（arXiv HTML 首页逐字核实）
- **项目主页 / 代码**：[项目页](https://seasoned-place.github.io) / 原文声明发布 SEMI / SPARSE 359 captures，未见统一代码仓库链接
- **定位**：L3 记忆基准——不考单次建图，而考机器人在同一物理场所长期驻留后，能否用「活动事件」把物体状态的因果历史接起来。
- **核心方法**：在实验室办公室（6 周）与共享会议室（11 周）两个真实房间、按脚本重现 15 类事件，用 RGB-D + LiDAR + IMU 采集 **180 个按时间排序的 sessions、600K RGB-D 帧、362 个持久实例、约 5,500 次变化**，提供每会话 6DoF 位姿、完整网格、实例身份与事件标注。五个任务分两组：CT1/CT2 只用当前会话或会话对（语义建图、跨会话对应与变化）；ST1/ST2/ST3 额外给历史 ℋ₁:p（当前建图、补全部分地图、推断中间事件）。ID 为 18 个原始时间戳 pair，OOD 为 24 个把时间戳从别的事件 pair 重新指派的 pair，专门打断「时间戳—事件」对应。
- **关键数字**（均来自 arXiv 原文，口径随注）：
  - **几何质量（§3）**：留出 LiDAR 点到地图的 RMS 距离 **11–12 mm**（原文用它给出 1 cm 级细节不可分辨的边界）；实例网格中位 point-to-mesh 距离 **2.7 mm**，未用视角的 silhouette IoU **0.91**。
  - **ST2 OOD 变化物体容器准确率（Table 5，24 个 OOD pair，329 个变化物体，两房间合并）**：LLM **47.7%** → LLM + time **39.5%**（−8.2pp，派生）→ LLM + time + events **79.9%**（+40.4pp，派生）；摘要直接确认 39.5% → 79.9%。
  - **ID 对照（Table 5，18 个 ID pair，218 个变化物体）**：LLM + time 达 **62.3%**，而 +events 为 **62.3%**（无增益）——说明在熟悉例行公事下时间戳够用，事件结构只在时序被打乱时才显出必要性。

![Seasoned Place 原文 Figure 2：办公室与会议室按时间排序的 180 个 session（按前序事件着色）、跨会话同一实例弧线连接、以及独立扫描重建的实例网格与物体坐标系](assets/2612.41439__fig1.png)

*图源：arXiv:2612.41439 原文 Figure 2（Seasoned Place Benchmark）。图意：这张基准总览图证明了 L3 记忆的对象不是「一帧帧画面」而是**带事件颜色、带持久实例身份的时间链**——被挪动的物体用事件色框出，弧线把同一实例跨会话连起来，右侧给出独立扫描重建的实例网格与物体坐标系。它直接解释了为什么单纯喂时间戳会在 OOD 下掉分：时间戳不含「谁让这个东西变了」。*

### 卡片 5 · SPM-Nav：把搜过的区域与验证过的通道固化成 Space–Portal 记忆

- **标题**：SPM-Nav: Persistent Space–Portal Memory for Zero-Shot Object Navigation（SPM-Nav：面向零样本目标导航的持久空间—传送门记忆）
- **arXiv**：2612.39390（[abs](https://arxiv.org/abs/2612.39390) / [HTML v1](https://arxiv.org/html/2612.39390v1)），提交 2026-12-23，Comments 注明 **Accepted by ICLR 2027**
- **机构**：复旦大学（Fudan University, Shanghai, China，arXiv HTML 首页逐字核实）
- **项目主页 / 代码**：原文未见项目页或代码链接
- **定位**：L3 导航记忆——解决零样本长时搜索中「换了个视角、隔了一段时间就把搜过的证据和进度丢了」的碎片化问题。
- **核心方法**：在线 RGB-D 感知与建图之上维护持久化 Space–Portal Memory：**Space** 聚合区域级持久搜索状态（区域语义、目标正证据、负证据、历史观测、搜索进度），跨位置与视角保留；**Portal** 编码经通行验证的 Space 间转移，保存可复用的区域连通性；Adaptive Space Search 依据累积 Space 状态动态调节局部检查深度、前沿选择与「保连通性」的 Transit，选出的导航目标交给预训练 PointNav 策略执行，观测与目标验证持续回写记忆，形成闭环。
- **关键数字**（均来自 arXiv 原文，口径随注）：
  - **三套基准成功率（摘要 / Table 1–2）**：HM3D-v1 **70.6%**、HM3D-v2 **83.8%**、MP3D **55.7%**（SPL 分别 34.8 / 37.6 / 24.7）。
  - **MP3D 核心消融（Table 2，2,195 validation episodes，11 个场景 21 类目标）**：匹配的无 LLM 前沿基线 SR **38.3%**、SPL 14.8、Avg. Steps 351.47 → Full SPM-Nav SR **55.7%**（+17.4pp，派生）、SPL **24.7**、Avg. Steps **301.86**；去持久记忆 53.6%、去 Portals **49.7%**（−6.0pp，派生）、去自适应搜索 52.4%。
  - **重访诊断（§4.2，HM3D-v1 诊断子集）**：状态保留 **65/65** vs 去持久记忆 **0/68**；重访步数 0.000 vs 2.7；再激活率 0.00% vs 36.76%。

![SPM-Nav 原文 Figure 1：从依赖瞬时前沿线索的碎片化搜索经验，到持久 Space 状态 + 经通行验证的可复用 Portal 转移](assets/2612.39390__fig1.png)

*图源：arXiv:2612.39390 原文 Figure 1（From Fragmented Search Experience to Persistent Space–Portal Memory）。图意：这张对照图证明了 L3 记忆需要**两类不同状态**——Space 保存「这一片搜过什么、还信什么」，Portal 保存「这两片之间确实走得通」。它把「跨重访复用搜索经验」从隐式的地图叠加，变成可审计、可消融的状态对象，也解释了去 Portals 后 SR 会掉 6.0pp。*

## 四、横向对照

| 维度 | Spatial Coding Exam | GRAM | EquiKey | Seasoned Place | SPM-Nav |
| --- | --- | --- | --- | --- | --- |
| 空间状态层级 | L1 度量编码 | L2 稠密关系接口 | L2 稀疏几何接口 | L3 事件链接实例历史 | L3 Space–Portal 记忆 |
| 状态/动作表示 | 可执行 Blender 3D 程序 + 相机内参 | actor/target/relation/proposal token → action proposals → flow matching 动作 | SE(3) 等变稀疏 keypose 序列 → 冻结 VLA 稠密动作 | 会话地图 + 持久实例身份 + 事件标记 ΔS | 区域搜索状态 + 通行验证 Portal → PointNav 目标 |
| 是否改主干权重 | 评测 VLM，不改权重 | 统一模型端到端训练（约 60k 遥操作轨迹） | **VLA 主干冻结**，仅训 <3M 参数预测器 | 评测基准，提供 LLM 基线 | 免训练，预训练 PointNav 策略 |
| 数据/协议规模 | 120 场景 / 6 数据集 / 12 VLM 配置 | RoboCasa-Geom 1,549 用例；真机每用例 10 trials | 单条示范；RoboTwin 10 任务×100 rollouts；真机 Task-OOD 3×20 | 2 房间 / 180 sessions / 362 实例 / 约 5,500 变化 / 600K RGB-D 帧 | HM3D-v1/v2 + MP3D 2,195 validation episodes |
| 泛化/记忆口径 | 单图跨驾驶/室内/桌面；Sim2Sim2Sim + Real2Sim2Real | X/Y/Z 内插外推、组合与相对关系；真机关系高度 | one-shot 任务级 OOD 与空间 OOD | ID 18 pair vs OOD 24 pair（打断时间戳—事件对应） | 零样本目标导航，跨视点与重访状态保留 |
| 关键对照（同协议内） | 深度辅助 33.3%→60.0%（Table C2）；AbsRel 0.1615→0.0824 | DIAL 58.0→71.1（Z 轴）；真机 40.0→78.0；Table 3 31.0→35.5→55.0→69.0 | π0.5 34.6→77.1（Easy）；真机 18.3→73.3；非等变 42.1、去 keypose 34.6 | LLM+time 39.5→+events 79.9（OOD All）；+time 相对 LLM 47.7 为 −8.2pp | 匹配基线 38.3→55.7（MP3D SR）；去 Portals 49.7 |
| 真机验证 | 有（液体倾倒等 Real2Sim2Real） | 有（IRON 人形） | 有（UR5） | 有（真实房间长期采集） | 无（纯仿真） |
| 开源状态 | 仅项目页 | 仅项目页 | 仅项目页（ICLR 2027） | 项目页 + 声明发布 359 captures | 未见项目页/代码 |

*注：所有跨行数字口径互不相同（任务、回合数、基座、仿真/真机均不同），**不可横向比较绝对值**；表中「→」均为各论文自身同一实验协议内的基线→方法或消融链，派生 Δpp 已在卡片与 `charts/data.json` 的 `_src` 中标注。*

![六组同协议内成功率对照：显式空间状态接入后的增益，全部为各文自身基线→方法，不可横比绝对值](assets/charts/02_success_compare.png)

*图说：`02_success_compare.png` 把六组最能代表 L2/L3 增益的同协议对照并排。它们跨越仿真与真机、操作与导航、机器人与 LLM 基线，绝对值不可比；但方向高度一致——只要接入的是**有结构的显式状态**而非裸特征，增益稳定落在 +17.4 至 +55.0pp。*

## 五、深度解读

### 5.1 第一性追问：为什么「显式空间状态」恰好在现在成立？

不是因为社区忽然想起了 3D，而是两个此前彼此独立的条件在同一周汇合。

**条件一，度量编码的成本塌缩。** Spatial Coding First Exam 给出的不是「VLM 也会估深度」这种定性 observation，而是硬指标上的反超：GPT-6.3 Astra [Max] 从单张未标定 RGB 写出的 Blender 程序，六数据集等权 AbsRel 0.0824、δ₁ 92.95%，同时优于全部五个专用深度模型；最强的 DA3 是 0.1615、74.08%，AbsRel 高 48.95%、δ₁ 低 18.87pp。这意味着「公制几何」从必须外挂专用感知栈的稀缺资源，变成了通用模型可以顺手产出的中间产物。一个能力一旦从稀缺变廉价，瓶颈必然向下游迁移——迁移到「谁消费它、以什么形式消费」。

**条件二，端到端 VLA 的 2D 捷径被定量证伪。** GRAM 的 Table 3 是全期最锋利的一组数：给 DIAL 直接加几何特征，成功率只从 31.0% 爬到 35.5%（+4.5pp）；但只要对 visual-goal 施加 0.5 dropout，哪怕还没上完整关系结构，就已经跳到 55.0%（+24.0pp）；完整 GRAM 69.0%（+38.0pp）。这条链说明空间泛化失败的根因不是感知缺几何，而是**条件变量被 2D 视觉目标独占了**——策略沿着「未来画面长什么样」走捷径，几何输入被旁路。EquiKey 从另一侧补刀：π0.5 能认出物体、也会复用熟悉的运动原语，却仍推断不出单条示范所需的精确三维构型；把 SE(3) 关键帧作为显式高层目标交给它，真机 Task-OOD 从 18.3% 翻到 73.3%。

两个条件一合，命题就变了：L1 已经够用，L2 的接口切分与 L3 的状态持久化才是可拿分的杠杆。这也解释了为什么本期最强增益集中在 L2/L3，而不是 L1。

![第 13 类自绘图表：显式空间状态三层栈（左侧同协议增益哑铃图 + 右侧三条反直觉消融链）](assets/charts/13_spatial_state_ladder.png)

*图说：`13_spatial_state_ladder.png` 是本期新增的第 13 类自绘图表。左 panel 按 L1/L2/L3 分层展示七组同协议内的基线→显式状态增益；右 panel 用三条独立消融链把「多喂几何几乎无效（+4.5pp）」「加时间戳反而降精度（−8.2pp）」「稀疏几何目标不能取代 VLA 控制（−15.8pp / −21.5pp）」并排摆出来。左右两 panel 与七组之间口径各异，只读同一行内的方向与差值，不横比绝对值。*

### 5.2 跨论文综合判断：单看一篇看不到的三处结构

**共同假设：把「空间」从隐特征升格为可命名、可缓存、可审计的状态对象。** 五篇使用的名词完全不同——Blender 程序、relation token、SE(3) keypose、事件链接实例历史、Space–Portal——但都在做同一件事：给空间状态一个**明确的生命周期与消费权限**。这是与「把 3D 特征 concat 进 VLA」根本不同的工程范式。

**隐藏分歧一：几何接口的粒度，取决于你是否允许改主干。** GRAM 选择稠密细粒度（actor/target/relation/proposal 四类 token 直接条件 flow matching 动作专家），EquiKey 选择稀疏粗粒度（一条关键帧序列 + 时间调度 + 冻结 VLA），两者的增益都极大（GRAM 真机 +38.0pp，EquiKey 真机 +55.0pp）。这不是谁对谁错，而是**接口显式度与主干可训练性的耦合取舍**：能重训统一模型时，把几何拆到关系级能直接改写条件分布；主干必须冻结时，稠密 token 无处安放，稀疏高层目标反而是唯一能插进去的口子。EquiKey 的 Table 3 进一步坐实了这个边界：Oracle 关键帧 85.7% vs 预测 77.1%（尚有 8.6pp 缺口），但换 reach-based scheduler 掉到 61.3%、直接对关键帧插值不经 VLA 掉到 55.6%——**几何目标必须由 VLA 消费才值钱，稀疏不等于可以绕开策略**。

**隐藏分歧二：时间要不要显式喂给模型，答案取决于事件结构是否还在。** Seasoned Place 的 Table 5 OOD 是全期最反常识的对照：LLM 47.7% → +time 39.5%（−8.2pp）→ +events 79.9%（+40.4pp）。当时间戳—事件对应被打乱，时间戳从线索变成噪声，而「哪个活动导致了哪些物体变化」的事件结构把准确率拉回接近 80%。ID 划分下 +time 与 +events 同为 62.3%，说明在熟悉例行公事里时间戳够用，事件结构是**应对破坏时的冗余与因果锚**。SPM-Nav 从导航侧给出同构印证：Persistent Space 存的是「区域语义 + 目标正/负证据 + 搜索进度」，Portal 存的是「经通行验证的转移」，两者都不是裸时间戳；去掉 Portals 后 SR 从 55.7% 掉到 49.7%，重访状态保留从 65/65 塌到 0/68。两篇独立工作共同指出：**持久记忆存「状态与验证过的因果/连通关系」，不存「何时看过」**。

**互相印证：改变信息流与条件权限，比增加传感器更有效。** GRAM 的「给几何不如断捷径」、EquiKey 的「给关键帧不如让 VLA 消费关键帧」、Seasoned Place 的「给时间不如给事件」、SPM-Nav 的「给观测不如给验证过的 Portal」，四条证据来自操作、导航、长期建图三个完全不同的任务族，却指向同一机制。

### 5.3 反直觉或反共识观点

主流直觉是「空间智能不够，就补 3D 感知 / 加深度 / 上更大的世界模型」。本期五篇给出有证据支撑的反命题：**在通用 VLM 度量编码已反超专用深度模型的 2026 年底，继续堆感知精度的边际收益正在快速衰减，真正的瓶颈已迁移到状态接口与持久记忆的权限设计。**

三条最硬的证据：① GRAM 直接多喂几何只 +4.5pp，远不如把 visual-goal 做 dropout 再上关系结构（+38.0pp）；② Seasoned Place 加时间戳是 −8.2pp，只有加事件才 +40.4pp；③ Spatial Coding Exam 里最强的 VLM 已经把宏观深度精度做到 DA3 的近两倍好，但 Room 导航深度辅助仍只有 9/15，离 GT Oracle 15/15 还差 6 个场景——**感知跨过阈值 ≠ 下游自动兑现**。换言之，L1 的过剩与 L2/L3 的短缺同时存在，这正是「状态层」成为独立研究对象的时刻。

### 5.4 可迁移的方法论

把上面四条收束成一条可用于其他具身课题的原则：**先定义状态对象存在哪、谁有权读、由哪一层时钟刷新，再谈模型规模与数据量。** 落到操作层面有三条可直接搬走的判据：

1. **接口显式度与训练自由度配对**：允许改主干 → 稠密关系 token（GRAM）；冻结主干 → 稀疏高层几何目标 + 轻量适配器（EquiKey <3M 参数）。硬给冻结主干塞稠密特征，大概率重演「+4.5pp」。
2. **持久记忆存因果与验证，不存裸时序**：事件链接的实例历史（Seasoned Place）与通行验证的 Portal（SPM-Nav）都通过了 OOD 或消融检验；裸时间戳在时间戳—事件错位时直接变负资产。
3. **评测必须把「时间规律」与「活动上下文」拆开打乱**：Seasoned Place 的 ID 18 pair / OOD 24 pair 和 GRAM 的 X/Y/Z 内插外推 + 组合 + 关系四轴，都是把捷径逼出来的设计。只测固定摆放或原始时间戳，会得到虚高的空间理解分。

![五篇工作在度量编码证据、显式接口设计、持久长时状态、真机物理验证、开源与可复现五个维度的定性归纳](assets/charts/04_capability_radar.png)

*图说：`04_capability_radar.png` 为定性归纳示意（0–5 不是论文原始分数，依据各文实验设计与公开链接归纳，见 `charts/data.json` 的 `_src`）。可以直观看到分工：Spatial Coding Exam 强在 L1 度量证据但无持久记忆，Seasoned Place 与 SPM-Nav 强在 L3 但几何口径更粗，GRAM 与 EquiKey 在 L2 接口与真机验证上最强——五篇恰好互补成栈，而非互相替代。*

## 六、对研究与工程的启示

1. **选题上，把「空间」当状态工程设计，而不是感知模块采购。** 如果下一步做 VLA 空间泛化，先问清楚：你的条件变量里有没有独立的主体/对象/关系槽位？如果没有，补一个更大的深度估计器大概率只换来个位数增益（GRAM 的 +4.5pp 就是参照）。
2. **复现上，优先盯消融链而不是主表冠军。** 本期最有信息量的数字全在消融表：GRAM Table 3（31.0→35.5→55.0→69.0）、EquiKey Table 3（77.1 vs 42.1 / 34.6 / 61.3 / 55.6）、Seasoned Place Table 5（47.7→39.5→79.9）、SPM-Nav Table 2（55.7 vs 53.6 / 49.7 / 52.4）。主表可受基座与数据规模影响，消融链才暴露机制。
3. **落地时，冻结主干场景直接考虑「轻量等变几何预测器 + 时间调度」这条路线。** EquiKey 用 <3M 参数、单条示范、不改 VLA 主干，在真机 Task-OOD 拿到 73.3% vs LoRA 18.3%，对本来就维护着一个大 VLA 的工程团队而言，这是目前性价比最高的适配形态；但必须保留 VLA 消费关键帧的闭环，别改成直接插值控制。
4. **长时部署要单独建「事件账」与「连通性账」，并把打乱时间戳作为常规回归测试。** Seasoned Place 的 OOD 协议与 SPM-Nav 的 65/65 重访诊断，都可以直接搬进真机日常巡检：一旦顺序/时间戳与事件脱钩，只依赖时间戳的模块会静默掉分。
5. **评测三件套建议同时上线**：几何维度做内插/外推/组合/关系四轴（RoboCasa-Geom 1,549 用例），时序维度做 ID/OOD 时间戳重指派（Seasoned Place 18/24 pair），导航维度做跨视点重访状态保留（SPM-Nav 65/65）。只跑一种会把 L2/L3 的短板藏起来。

## 七、边界与未解问题

- **不可横比**：五篇的协议、基座、任务数、回合数、仿真/真机设置完全不同，横向对照表与 `02_success_compare.png` 中的绝对值不可比较；所有 Δpp 与 ΔRSI 式的差值均为各文同一协议内的派生量，已在图表 `_src` 与图注声明。
- **机构与开源留白**：2612.39846 的 arXiv HTML 正文未出现作者单位，按手册不推测；2612.39846、2612.40603、2612.40587 均只见项目页未见代码仓库，2612.39390 未见项目页或代码链接。Seasoned Place 声明发布 SEMI/SPARSE 359 captures，但不等于完整基准工具链开源。
- **真机数据的隐含约束**：GRAM 的真机约 60k 遥操作轨迹几乎全在 90/100 cm 桌高采集，其「关系高度」外推结论受此采集分布制约；EquiKey 的真机 Task-OOD 为 3 任务×20 rollouts（60 次），样本量不大，且自动 keypose 标注与 Oracle 仍有 8.6pp 缺口。
- **真实 ≠ 自然**：Seasoned Place 的两个房间虽是真实物理环境，但事件是按脚本在 6 周 / 11 周内重现的，并非完全自然发生；11–12 mm 的留出 LiDAR 点误差也决定了 1 cm 级细节不可分辨。
- **口径不同**：SPM-Nav 使用 Habitat 的 RGB-D 障碍图/价值图，不主打公制度量重建，与 L1/L2 三篇的几何口径不是一回事；它纯仿真、无真机，故能力雷达中真机维度记为 1。自绘雷达图的 0–5 与范式时间线的年份均为定性归纳示意，不是论文原始分数或精确定年。
- **未解问题**：① L1→L2→L3 能否统一成一套可端到端训练、又保留可审计性的状态对象，还是必须分层维护？② 当显式空间状态本身出错（关键帧预测错、Portal 验证错、事件标注错）时，系统如何做可诊断的回滚与置信度上报？③ Spatial Coding Exam 中深度辅助 9/15 与 GT Oracle 15/15 之间的 6 个场景，缺口究竟来自深度估计、程序化渲染还是下游规划？④ 把「视觉目标 dropout」与「关系 token」解耦后，各自贡献多少？这些问题本期都只给出了局部线索，尚无统一答案。

## 八、文献清单

1. Wanshui Gan et al., *Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space*, arXiv:2612.39846, 2026-12-23. [arXiv abs](https://arxiv.org/abs/2612.39846) · [HTML v1](https://arxiv.org/html/2612.39846v1) · [项目页](https://ganwanshui.github.io/Spatial-Coding-First-Exam/)
2. Yingji Zhong et al., *GRAM: Geometric Relational Action Model for Robotic Manipulation*, arXiv:2612.40603, 2026-12-24. [arXiv abs](https://arxiv.org/abs/2612.40603) · [HTML v1](https://arxiv.org/html/2612.40603v1) · [项目页](https://xpeng-robotics.github.io/gram/)
3. Zhian Su et al., *EquiKey: Object-Centric SE(3)-Equivariant Keypose Guidance for One-Shot VLA Adaptation*, arXiv:2612.40587, 2026-12-24（ICLR 2027 接收）. [arXiv abs](https://arxiv.org/abs/2612.40587) · [HTML v1](https://arxiv.org/html/2612.40587v1) · [项目页](https://ycsh15151.github.io/EquiKey-Page)
4. Jonguk Cheon et al., *Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots*, arXiv:2612.41439, 2026-12-24. [arXiv abs](https://arxiv.org/abs/2612.41439) · [HTML v1](https://arxiv.org/html/2612.41439v1) · [项目页](https://seasoned-place.github.io)
5. Yi Liu et al., *SPM-Nav: Persistent Space–Portal Memory for Zero-Shot Object Navigation*, arXiv:2612.39390, 2026-12-23（ICLR 2027 接收）. [arXiv abs](https://arxiv.org/abs/2612.39390) · [HTML v1](https://arxiv.org/html/2612.39390v1)

---

*本文所有数值均已逐字核对上述 arXiv 原文摘要、正文与表格；论文原始主图来自 arXiv HTML 原生 PNG，图注按原文 Figure 编号标注，仅作学习研究引用。*
