---
date: 2026-12-28
slug: world-model-supervision-vs-inference
title: "世界模型到底在训练时还是推理时起作用：一场受控归因把 WAM 的收益重新定位"
domain: D02
tags: [世界模型, WAM, 视频监督, 实时分块 RTC, 4D 语义占据场, 数据引擎]
papers:
  - "arXiv:2612.41454"
  - "arXiv:2612.41448"
  - "arXiv:2612.39884"
  - "arXiv:2612.40194"
  - "arXiv:2612.40964"
  - "arXiv:2612.40948"
verified: true
---

## 一、本期一句话

今天这组 12 月 23–24 日提交的六篇工作把「世界动作模型（WAM）比 VLA 强」这件事拆开重新归因：**真正的大头收益来自训练期的视频监督与结构化状态设计，而不是推理期生成未来；推理期看未来视频 token 在受控实验里只换来 +0.50–4.67pp，却要付 4.8 倍延迟**，由此把 WAM 的工程重心从「推理时 rollout」迁向「训练时监督设计 + 显式状态表示 + 推理路径裁剪 + 世界模型作为数据引擎」。

## 二、本期主线

过去一年具身智能里最流行的一个默认假设是：世界模型优于直接动作策略，是因为它能在推理时「想象」未来画面，用生成的未来给动作做 guidance。这个假设看上去与直觉高度吻合——有预见能力的机器人当然应该比只会条件反射的机器人更强，于是大量算力被投到推理期视频生成、实时分块（Real-Time Chunking, RTC）与未来 token 交叉注意力上。

本期以 `arXiv:2612.41454`（WAM Beats VLA on Most Tasks in a Controlled Comparison）为受控归因锚点，配合五篇 12-23~24 的相邻工作，构成一个完整的证据链：

- **41454 做「拆零件」**：把预训练基座、动作专家与训练数据全部对齐，只切换「是否用训练期视频监督」与「推理期是否看未来视频 token」，得到干净到罕见的因果结论。
- **41448 MWMs 与 40194 VoxWAM 做「换监督信号」**：前者把训练目标从 RGB 扩到 RGB + 稠密像素运动 + 相对深度，后者把世界状态从视角索引的视频帧换成固定坐标的 2 cm 3D 语义占据场；两者都在**推理期不解码视频**的前提下拿到强结果。
- **39884 SwiftRTC 做「算推理期这笔账」**：证明推理期 RTC 的代价并非物理必然，而是引导反向与串行调度造成的，可用免重训的注意力追踪与跨步重叠把 30 Hz 真机成功率从 13.3% 拉回 86.7%。
- **40964 MoRA-World 与 40948 SplatWorlds 做「把世界模型挪出策略回路」**：世界模型不再只是策略内部的想象器，而是混合神经模拟器与 3DGS 数据引擎，用「显式 3D 引导 + 物理引擎」或「静态视觉环境与动态交互解耦」把有限真机经验放大成可训练、可评测的环境多样性。

把六篇放在同一天读，才能看到单看任何一篇都看不到的东西：**它们其实在从六个不同方向收缩同一个设计空间——未来帧该留在训练损失里，还是留在推理计算图里**。答案高度一致：留在训练里。

## 三、文献卡片

### 卡片 1 · WAM Beats VLA on Most Tasks in a Controlled Comparison

- **arXiv**：`arXiv:2612.41454`（2026-12-24 提交）
- **机构**：Peking University、Southern University of Science and Technology、National University of Singapore（arXiv HTML 首页 `ltx_authors` 附近逐字核对）
- **主页 / 代码**：https://github.com/iPPLab/WAM-vs-VLA（abs 页 Comments 与摘要链接一致）
- **一句话定位**：首次在「同规模预训练基座 + 完全同构 638M flow-matching 动作专家 + 同机器人示范与训练 schedule」的受控条件下，把 Q-VLA 与 W-WAM 的胜负归因到具体模块。
- **核心方法**：两个基座分别为 Qwen3-VL-8B 与 Wan2.2-TI2V-5B（配冻结的 5.7B UMT5-XXL 文本编码器），各自接一个独立训练、结构完全一致的 638M 动作专家，得到 Q-VLA 与 W-WAM。遵循 Fast-WAM，W-WAM **只在训练期预测未来帧**，推理期与 Q-VLA 一样直接从当前观测生成动作；另有 `w/o VCT`（去掉视频协同训练）与 `Joint`（训练与推理期都让动作专家 attend 未来视频 token）两个消融臂。
- **关键数字（均来自 arXiv 原文摘要 / 正文 §5.2.3 / Table 11 / Figure 7）**：
  - 114 个标准任务（LIBERO 40 + RoboTwin 50 + RoboCasa 24）中 W-WAM 胜 62、平 20、负 32；扰动任务 LIBERO-Plus 胜 29/40、LIBERO-Pro 胜 32/40；整体优势从 LIBERO 的 +1.05pp 扩大到 +6.43pp 与 +9.08pp（摘要）。
  - 四项 Franka 真机标准试验完成率 78% vs 72%，加干扰物时 40% vs 26.67%（摘要）。
  - RoboCasa 示范翻倍、epoch 减半时，W-WAM 从 60.25% 升至 64.92%，Q-VLA 反从 57.25% 跌至 51.50%（摘要）。
  - **归因核心**：训练期视频监督在六个基准与数据规模设置中一律带来 +10.65–16.00pp，去掉它 W-WAM 在六组里全部输给 Q-VLA；推理期 Joint 相对标准 W-WAM 只再增 +0.50–4.67pp（摘要）。
  - **延迟（RTX 5090 上 200 次单样本调用、每 32 动作块均值，Table 11）**：Q-VLA 75.07% / 67.57 ms；W-WAM w/o VCT 73.04% / 83.11 ms；W-WAM Main 87.17% / 83.25 ms；W-WAM-Joint 90.31% / 399.91 ms（4.8×，原文标注）。故「恢复视频监督」是 +14.13pp 而延迟仅 +0.14 ms，「推理期 Joint」是 +3.14pp 而延迟 ×4.8（后两项 Δpp 为按 Table 11 相减的派生量）。

![图 1：匹配训练 schedule 下的成功率对比（Figure 7）。图源：arXiv:2612.41454 原文 Figure 7。这张图证明了本期最关键的因果不对称：六个设置中代表「恢复训练期视频协同训练」的橙色菱形相对灰色菱形（w/o VCT）一律大幅右移（+10.65–16.00pp），而代表「推理期 Joint」的绿色菱形相对橙色菱形只微移，在 LIBERO 上甚至左移（96.25% vs 98.30%，−2.05pp）；且所有 WAM 变体仍保持训练期视频监督、推理期不解码视频。](assets/2612.41454__wan_objectives.png)

![图 2：W-WAM 对 Q-VLA 及其变体的胜/平/负统计（Figure 2）。图源：arXiv:2612.41454 原文 Figure 2。这张图证明了受控优势不是单一基准的偶然：114 个标准任务 62 胜 / 20 平 / 32 负，且在 LIBERO-Plus 与 LIBERO-Pro 的 40 组扰动对比中分别 29 胜 0 平 11 负、32 胜 0 平 8 负，WAM 的领先随扰动强度扩大而非衰减。](assets/2612.41454__task_outcomes.png)

### 卡片 2 · Motion World Models for Robot Control（MWMs）

- **arXiv**：`arXiv:2612.41448`（2026-12-24 提交）
- **机构**：Department of Computer Science, Stony Brook University（HTML `ltx_authors` 附近逐字核对）
- **主页 / 代码**：https://lostxine.github.io/MWMs/（摘要与 abs 页链接一致，放出了代码与模型）
- **一句话定位**：把预训练图生视频 DiT 改造成「运动梦」——用单一骨干联合预测未来 RGB、稠密像素运动与相对深度，训练期给足几何监督，推理期一次前向直接出动作。
- **核心方法**：用 view tiling 把多相机视角与三种模态拼进同一图像网格，仅以 RGB 视觉条件输入 Wan2.2-TI2V-5B DiT + LoRA（φ），Stage 1 用 MSE 联合预测 RGB / 稠密运动 / 相对深度；Stage 2 联合训练 φ 与 6 层 pre-norm transformer Action Expert（θ），以动作 bin 交叉熵学习，单次前向输出动作块；**推理期不解码视频**。联合运动与深度预测还反哺了 RGB 预测质量。
- **关键数字（来自 arXiv 原文 Table 1 与正文 §4）**：CALVIN ABC→D 只用 CALVIN ABC 训练、无额外数据，MWMs 五环累积成功率 83.0%、平均链长 4.63；MWMs-Plus 88.5%、平均链长 4.74（+5.5pp 为派生）。表中对比的 GeomVLA (RGB-D) 为 81.3% / 4.58、MAST-VLA (RGB-D) 为 84.7% / 4.65——即 RGB-only 的 MWMs-Plus 已超过两类显式 RGB-D 基线。

![图 3：MWMs 两阶段方法概览（Figure 2）。图源：arXiv:2612.41448 原文 Figure 2。这张图证明了「视频生成骨干可以只当训练期的多模态监督器」：Stage 1 由 Wan2.2-TI2V-5B DiT + LoRA 联合预测 RGB、Motion、Depth 三行目标，Stage 2 的虚线梯度只回流到 Action Expert 与 LoRA，而实线前向在推理时从本体感觉与内部特征一次前向给出 256 bins × 动作维 × 时域 H 的动作块，无需生成未来视频。](assets/2612.41448__fig1.png)

### 卡片 3 · SwiftRTC: Accelerating Real-Time Chunking in World Action Models Without Retraining

- **arXiv**：`arXiv:2612.39884`（2026-12-23 提交）
- **机构**：Peking University（HTML `ltx_authors` 附近逐字核对；Daquan Zhou、Yuchao Yang、Yuqi Su 为通讯作者）
- **主页 / 代码**：abs 页未列出独立项目页或代码仓库（按手册如实标注，不作推测）
- **一句话定位**：不动一份权重，把 WAM 推理期 RTC 的引导开销拆成三个可优化的注意力依赖问题，让 30 Hz 真机闭环真正跑得起来。
- **核心方法**：三个机制分别对应 RTC 的三处浪费——AutoAct 追踪动作依赖，识别出单向 mask 下 1,440 行视频与动作无关、互 mask 下 960 行独立仅 480 行依赖；FC-VJP（frozen-context VJP）把 attention 反向传播限制在 32 个 action queries，不再回头穿越全部 1,472 行视频 K/V；XSO（cross-step overlap）把下一视频步与当前动作更新重叠执行。全过程保持原 RTC 更新不变，确定性 FP32 参考测试逐位一致。
- **关键数字（摘自 arXiv 原文摘要与正文 §1 贡献段）**：在 RTX PRO 6000 上加速 1.91–2.40×、H800 上 1.71–2.10×（摘要总体 1.71–2.40×）；双臂 AgileX PiPER 30 Hz 传送带抓取，同一 Phoenix-MWA checkpoint 下 SwiftRTC 86.7% vs naive async 53.3% vs inference-time RTC 13.3%（摘要）；端到端中位延迟从 855.0 ms 降至 440.4 ms（−48.5%），缓冲区空转率从 76.0% 降至 0.4%（正文）；FC-VJP 单步 1.420→0.891 s，XSO 1.420→0.745 s（1.91×，Figure 3 标注）。

![图 4：SwiftRTC 的三个机制与单步时间分解（Figure 3）。图源：arXiv:2612.39884 原文 Figure 3。这张图证明了推理期 RTC 的代价是「算出来的」而非「物理必然」：(a) 单向与互 mask 下大量视频行与动作无关；(b) FC-VJP 把引导反向限定在 32 个 action query，使单步从 1.420 s 降到 0.891 s；(c) XSO 把视频步 C₁ 与动作步 A₀ 重叠，进一步降到 0.745 s（1.91×）。](assets/2612.39884__fig2.png)

### 卡片 4 · VoxWAM: 4D Semantic Occupancy Fields for World-Action Manipulation from Multi-View RGB

- **arXiv**：`arXiv:2612.40194`（2026-12-24 提交）
- **机构**：University of Macau、Meituan、Northwestern University（HTML `ltx_authors` 附近逐字核对）
- **主页 / 代码**：https://yanty123.github.io/voxwam/（abs 页 Comments 链接；未见独立代码仓库）
- **一句话定位**：把 WAM 的世界状态从「相机视角索引的视频帧」换成「固定机器人坐标系下的 2 cm 3D 语义占据场」，用双欧拉-拉格朗日监督补上被视频表征漏掉的空闲空间与新暴露的遮挡结构。
- **核心方法**：仅用标定多视角 RGB、语言与本体感觉，不依赖硬件深度传感器。RGB-to-Field 感知经深度引导体素提升、多尺度体增强与共享 2D/3D 原型监督重建 2 cm、19 类语义占据场；4D 世界模型把场映射进因果 3D Occupancy VAE 潜空间，用时间保持的 4D DiT 在「扫过的 3D 机器人体积」上条件化，配合双欧拉状态转移与拉格朗日 3D 位移监督；0.8B 策略 + 0.2B 4D DiT core 经 causal-isolated pre-RoPE memory routing 做 single-prefill、**future-decoding-free** 控制，不需运动学重定向即可跨形态模拟接触。
- **关键数字（来自 arXiv 原文摘要）**：标准 LIBERO 98.65%；LIBERO-Plus 全部 10,030 个 OOD 场景 82.51%（Camera Viewpoints 子集 85.62%）；RoboTwin 2.0 干净/随机化 92.8% / 92.3%；post-VAE 3D 感知最高 93.23% multi-domain（LIBERO 95.68%）语义 IoU；4D 世界仿真动态新位置 F1 70.7–75.2%（专用）/ 63.1–69.7%（统一），3D 位移 EPE 2.83–5.15 cm。注意：其训练未使用 web-video 生成骨干或大规模外部机器人语料。

![图 5：VoxWAM 方法概览（Figure 2）。图源：arXiv:2612.40194 原文 Figure 2。这张图证明了显式 3D 状态可以替代视角视频成为世界模型的原生坐标：(a) 2 cm、19 类占据格固定在 episode 不变的机器人参考系 ℱref；(b) 深度引导提升重建语义场；(c) 3D Occupancy VAE + 双欧拉-拉格朗日监督的 4D DiT 学状态转移；(d) 占据原生策略在单次 prefill 后经本体掩码动作专家直接出动作，不做未来体积解码。](assets/2612.40194__fig1.png)

### 卡片 5 · MoRA-World（混合神经模拟器 + OMP）

- **arXiv**：`arXiv:2612.40964`（2026-12-24 提交）
- **机构**：arXiv HTML 与 PDF 首页未给传统机构名，仅署「World Model Team」并列 Base Model / Data / Robot Application / VR Application / Advisors 等贡献组，致谢 MiniMax H3 backbone（按手册如实标注，不推测）
- **主页 / 代码**：https://morphi-ai.github.io/world-engine/ 、https://github.com/morphi-ai/MoRA-World（PDF 首页逐字核对）
- **一句话定位**：把视频生成与显式 3D 引导、物理引擎状态更新拼成混合神经模拟器，再用 One→Many→Photorealistic（OMP）把一条示范编译成大量可训练轨迹。
- **核心方法**：以 MiniMax H3 视频模型为骨干，输入初始图像与从投影夹爪轨迹到完整仿真场景的显式 3D 引导，渲染同步的头/腕视图；跨本体共享动作空间使其在 7 个机器人平台与人类手、逾 5,000 小时操作视频上预训练；3D viewpoint memory 维持重访时的场景细节；改造成因果自回归并蒸馏到每视频块 4 步去噪，实现 24 fps 实时 VR 遥操作。闭环评估时策略读渲染视图、物理引擎更新场景；OMP 让 coding agent 把单条示范编译为任务程序，在新布局规划并在失败后重规划，仿真验证通过的轨迹再由 MoRA-World 渲染成外观参考。
- **关键数字（来自 arXiv 原文摘要）**：预训练 >5,000 h 视频、7 个机器人平台 + 人手；4 步去噪、24 fps VR 遥操作；三项桌面 + 两项移动真机任务，基线策略均值 18% → 用 OMP 数据训练或微调 66%（+48pp 为派生）。

![图 6：MoRA-World 混合神经模拟器 teaser（Figure 1）。图源：arXiv:2612.40964 原文 Figure 1。这张图证明了世界模型可以承担「环境」而非「策略内部想象器」的角色：显式 3D 引导与学得的视觉先验结合，针对机器人动作同步渲染头部与腕部视图，同一接口同时服务实时 VR 遥操作、策略学习与闭环评估。](assets/2612.40964__fig1.png)

![图 7：OMP 示范合成流程（Figure 10）。图源：arXiv:2612.40964 原文 Figure 10。这张图证明了 18%→66% 的增益路径来自「用代码把一条示范展开成多布局、且经仿真验证的轨迹」：(1–2) OMP Harness 重建场景、执行任务程序并用失败反馈修订程序；(3) MoRA-World 以该示范为外观参考渲染已验证轨迹；(4) 渲染视图配对仿真状态与动作训练策略。](assets/2612.40964__fig2.png)

### 卡片 6 · SplatWorlds: Scaling Visual Environment Diversity with 3DGS World Model

- **arXiv**：`arXiv:2612.40948`（2026-12-24 提交，AAAI 2027 接收）
- **机构**：East China Normal University（PDF 首页逐字核对，邮箱 `51285901076@stu.ecnu.edu.cn`、`yli@cs.ecnu.edu.cn`；HTML 作者区未列单位）
- **主页 / 代码**：https://vpx-ecnu.github.io/SplatWorlds-web （abs 页 Comments 链接；代码待开放）
- **一句话定位**：以 3D Gaussian Splatting 世界模型做机器人数据引擎，把「静态视觉环境」与「动态机器人–物体交互」解耦，让环境多样性以近乎边际零成本扩张。
- **核心方法**：自动生成多样且视觉真实的 3DGS 场景并转成机器人操作环境；物理交互种子只采集一次，随后通过低成本离线环境重组复用到多个环境；同一「物理–渲染」接口既支持数据合成，也支持未见环境的策略评估。
- **关键数字（来自 arXiv 原文摘要）**：单张 H20 GPU 离线重组 3.2 s/样本，相对 2D 世界模型 Cosmos 3 的边际加速 2,076.8×；SplatWorlds-1K 含 1,116 个 3DGS 操作环境；SplatWorlds-Benchmark 覆盖四类未见环境来源；π0.5 在 SplatWorlds 数据上平均成功率 82.7% vs 最优 RoboSplat 72.4%；结合有限真机数据后，π0.5 真机成功率从 72.2% 升至 91.1%（+18.9pp 为派生）。

![图 8：SplatWorlds 方法流程（Figure 2）。图源：arXiv:2612.40948 原文 Figure 2。这张图证明了「解耦静态视觉环境与动态交互」是环境多样性可规模化的关键：先建 3DGS 环境，再经解耦仿真与渲染收集一次物理交互种子，随后离线重组到多个环境，同一物理–渲染接口复用于未见环境评估。](assets/2612.40948__fig1.png)

## 四、横向对照

| 工作 | 世界模型的「位置」 | 训练期监督信号 | 推理期是否生成未来 | 结构化状态 / 显式度 | 关键实测（原口径） | 开源 |
| --- | --- | --- | --- | --- | --- | --- |
| 41454 W-WAM | 训练期视频目标，推理期仅动作专家 | 未来帧视频协同训练（VCT） | 否（Joint 臂才看未来 token） | RGB 视频帧；638M 同构动作专家 | LIBERO-Plus 1.5× 87.17% / 83.25 ms；视频监督 +10.65–16.00pp；Joint +0.50–4.67pp、399.91 ms | 代码公开 |
| 41448 MWMs | 训练期多模态梦，推理期一次前向 | RGB + 稠密像素运动 + 相对深度 | 否 | view tiling 把三模态拼入同一 DiT 网格 | CALVIN ABC→D 五环 83.0%→MWMs-Plus 88.5%，链长 4.63→4.74 | 代码与模型公开 |
| 39884 SwiftRTC | 不改训练，仅裁推理期 RTC 开销 | 沿用原 WAM checkpoint | 是（保留 RTC 引导） | AutoAct / FC-VJP / XSO 注意力依赖追踪 | PiPER 30 Hz 86.7% vs naive async 53.3% vs inference RTC 13.3%；1.71–2.40× | 未见独立仓库 |
| 40194 VoxWAM | 4D 世界主干 + 占据原生策略 | 双欧拉状态转移 + 拉格朗日 3D 位移 | 否（single-prefill、无未来解码） | 2 cm、19 类 3D 语义占据场 | LIBERO 98.65%；LIBERO-Plus 10,030 OOD 场景 82.51%；RoboTwin 2.0 92.8%/92.3% | 项目页，代码未见 |
| 40964 MoRA-World | 混合神经模拟器 + 数据引擎 | >5,000 h 视频 + 显式 3D 引导 + 物理引擎 | 渲染同步头/腕视图（供遥操作、评估、数据） | 3D viewpoint memory + 投影夹爪轨迹/完整仿真场景 | 五项真机任务均值 18%→66%（OMP） | 项目页与代码公开 |
| 40948 SplatWorlds | 3DGS 数据引擎 | 物理交互种子 + 离线环境重组 | 否（用于数据合成与评估） | 静态 3DGS 环境 / 动态交互解耦 | 1,116 环境；π0.5 82.7% vs 72.4%；真机 72.2%→91.1% | 项目页，代码待开放 |

## 五、深度解读

### 5.1 第一性追问：为什么「训练期监督 > 推理期生成」现在才被干净地证伪出来

这个结论并非靠某篇论文的 brilliant idea，而是三个条件在同一周汇合的结果。

**条件一：基座与动作专家终于可对齐。** 此前比较 VLA 与 WAM 时，往往一边是 Qwen3-VL-8B、另一边是规模与架构都不同的视频 DiT，动作头设计与示范数据也不一致，于是「WAM 赢」永远无法排除「基座更强」或「动作头调得更好」的混淆。41454 用同规模 Qwen3-VL-8B 与 Wan2.2-TI2V-5B（+冻结 5.7B UMT5-XXL）+ 完全同构的 638M flow-matching 动作专家 + 同一训练 schedule，才第一次把「视频监督」与「推理期看未来」拆成两个独立变量。

**条件二：Fast-WAM / RTC 把训练期与推理期的边界形式化了。** 在 Fast-WAM 口径下，未来帧只在训练损失里出现，推理时直接从当前观测出动作，这让「去掉视频监督」与「保留视频监督」可以在**推理计算图完全相同**的前提下对照。Table 11 的 83.11 ms vs 83.25 ms 就是这一设计的直接证据：延迟差 0.14 ms（噪声级），成功率却差 14.13pp。换句话说，在相同推理预算下，世界模型给策略注入的是**训练时学到的表征约束**，而非推理时买来的额外算力。

**条件三：推理期生成的代价在真实闭环里被量化了。** 39884 的 PiPER 30 Hz 传送带是最锋利的反例：推理期 RTC 在同一 checkpoint 上只有 13.3% 成功率，不是因为「想未来」没用，而是因为 1.420 s 的单步引导把 30 Hz 控制预算彻底打穿、缓冲空转率高达 76.0%。当 41454 把 Joint 的延迟标到 399.91 ms（83.25 ms 的 4.8 倍）且只换 +3.14pp、LIBERO 上甚至 −2.05pp 时，两条独立证据指向同一条成本曲线：**推理期生成的边际收益远低于边际延迟代价**。

![图 9：第 15 类自绘图 · 训练期监督 vs 推理期生成的成本—收益极端不对称。图源：charts/data.json（数值全部来自 arXiv:2612.41454 Table 11 与 Figure 7，Δpp 为派生）。左 panel 显示恢复视频监督几乎垂直上移（+14.13pp，延迟 +0.14 ms），而推理期 Joint 大幅右移（延迟 ×4.8）却只轻微上移（+3.14pp）；右 panel 在六个设置里重复同一不对称，且如实保留 LIBERO 上 Joint 的 −2.05pp 负值。](assets/charts/15_supervision_vs_inference.png)

### 5.2 跨论文综合判断：六个方向在收缩同一个设计空间

单看任何一篇都只会觉得是「又一个世界模型工作」，合起来才会发现它们共享一个隐含假设，并围绕它分成两条路线。

**共同假设**：动作策略需要的不是「一帧逼真的未来像素」，而是「在动作条件下，物理状态会怎样变化」的可微/可监督信号。41454 说明这个信号可以只是训练期未来帧预测；41448 把它换成运动场与相对深度后，RGB-only 输入甚至超过两类 RGB-D 基线（83.0 / 88.5 vs 81.3 / 84.7），说明**监督的几何含量比输入 modality 数量更重要**；40194 进一步把它钉死在固定坐标的 2 cm 语义占据场上——因为欧拉视角下的视频与拉格朗日表面点轨迹都无法监督「腾空的自由空间」与「新暴露的遮挡结构」，而这恰是操作任务成败的关键。

**隐藏分歧**：41454 与 40964 / 40948 对「世界模型是否该留在推理回路里」给出了不同答案，但并非矛盾，而是**同一条成本—收益曲线在不同环节的取值**。41454 证明把生成放在策略内部推理时最贵；40964 与 40948 则把生成/渲染挪到**离线数据生产与闭环评估**环节——MoRA-World 用 4 步去噪 + 物理引擎把生成当作「24 fps 可交互环境」，SplatWorlds 干脆用 3DGS 离线重组把单样本成本压到 3.2 s、相对 Cosmos 3 边际加速 2,076.8×。当生成从「每条动作实时付费」变成「每条数据一次摊销」，投入产出比就完全翻转了。这正是 18%→66%（OMP）与 72.2%→91.1%（SplatWorlds + 有限真机）能够成立的原因。

**互相印证的反例**：39884 看似在「优化推理期生成」，实则反向印证了同一结论。它之所以必须靠 AutoAct / FC-VJP / XSO 抠出 1.71–2.40×，正是因为推理期 RTC 的引导反向天生要穿越 1,472 行视频 K/V；而 41454 的 W-WAM Main 从一开始就绕开了这笔开销，只用 83.25 ms 就拿到 87.17%。**「把未来留在训练期」与「不得不留时把它裁到只影响动作 query」是同一条工程逻辑的两个端点。**

![图 10：同一协议内的「把世界模型放对位置」增益（02_success_compare，六组口径各异不可横比）。图源：charts/data.json，逐组 _src 标注 arXiv 原文出处。前两组来自 41454 Table 11 的同一次消融拆分，直观显示「恢复视频监督」的 +14.13pp 与「推理期 Joint」的 +3.14pp 同处一把尺子；后四组分别来自 41448、39884、40964、40948 各自协议内的对照，只能读方向不能横比绝对值。](assets/charts/02_success_compare.png)

### 5.3 反直觉或反共识观点

**反共识判断：WAM 相对 VLA 的优势，主要不是「推理时预测未来」，而是「训练时用未来当监督器」；让动作专家在推理时也看未来视频 token，在干净受控实验里既不划算也不稳定。**

这条判断有三个独立支撑：41454 摘要明确给出六组 +10.65–16.00pp 对 +0.50–4.67pp、去掉视频监督 W-WAM 六组全输；Table 11 显示视频监督延迟仅 +0.14 ms 而 Joint 延迟 ×4.8；Figure 7 显示 LIBERO 上 Joint 反降 2.05pp。它直接反驳了「世界模型 = 推理期 Imagine/Plan」这一流行叙事，也解释了为什么最近大量工作都主动选择 **future-decoding-free / single-pass / no video decoding at inference**（41454 Fast-WAM、41448 MWMs、40194 VoxWAM 三家一致）。

第二层反直觉：**更强的训练监督不等于更重的输入**。MWMs 只用 RGB 视觉条件，靠联合预测运动与深度反超 RGB-D 基线；VoxWAM 不用硬件深度传感器，却经 2 cm 语义占据场在 LIBERO-Plus 10,030 个 OOD 场景拿到 82.51%。这说明「给模型装更多传感器」常常不如「把监督目标写得更结构化」。

![图 11：范式演进时间线——从「推理时生成未来」回到「训练时监督与结构化状态」。图源：charts/data.json（年份位置为定性示意，节点均对应已核对的 arXiv 论文）。这条时间线把本期六篇放进两年的设计钟摆里：先是用视频生成做推理期 rollout，随后 Fast-WAM / RTC 把未来帧挪进训练期，本期则由受控归因与显式 3D/运动状态把「未来该留在哪一侧」钉成可测量的工程问题。](assets/charts/03_paradigm_timeline.png)

![图 12：六篇代表工作的多维能力对照（定性归纳示意，非论文原始分数）。图源：charts/data.json，各系列 _src 逐项写明依据。可以看到两簇清晰分工：41454 / 41448 / 40194 把「训练监督强度 + 推理实时性」同时拉满，40964 / 40948 把世界模型挪到数据引擎位置以换取真机泛化，39884 则专门补推理期 RTC 的实时性短板。](assets/charts/04_capability_radar.png)

### 5.4 可迁移的方法论

**「先问收益记在训练账还是推理账，再决定给世界模型多少算力」**——这是本期可以迁移到任何生成式具身系统的原则。具体操作是三条：

1. **做受控归因时，先把共享计算图锁死**：41454 的说服力不在于分数高，而在于 w/o VCT 与 Main 的推理延迟只差 0.14 ms。任何「加模块涨点」的实验，都应同时报「去掉模块后的推理延迟差」，否则分不清是表示收益还是算力收益。
2. **把昂贵的生成从「按动作付费」改造成「按数据摊销」**：MoRA-World 的 OMP 与 SplatWorlds 的离线重组给出同一范式——先用可验证的显式物理/3D 结构筛掉错误轨迹，再用生成模型补外观与多样性。这条原则适用于仿真、数据合成、评测与遥操作，而不只适用 WAM。
3. **监督信号的结构化优先级高于输入模态堆叠**：运动场、相对深度、2 cm 语义占据场、自由空间清空，都是「在固定坐标上对物理变化看得见的量」。当模型在真实任务上卡住时，先检查训练损失里有没有直接监督到任务关心的状态变量，而不是先加相机或加参数。

![图 13：已收录笔记按子领域分布（01_domain_distribution）。图源：charts/data.json（统计自 PLAYBOOK.md 第九节 12 篇已收录笔记的主领域）。本期 D02 第二次作为主领域，与 12-19「视觉先验接口层」形成同一主领域的两次递进：上次问「先验怎么接到动作」，这次问「未来监督该记在训练账还是推理账」。](assets/charts/01_domain_distribution.png)

## 六、对研究与工程的启示

1. **复现与选型**：若目标是提升操作成功率与 OOD 鲁棒性，优先把视频/运动/几何预测放进**训练损失**，推理路径保持 direct action chunk。41454 的代码 `github.com/iPPLab/WAM-vs-VLA` 与 41448 的 `lostxine.github.io/MWMs/` 提供了可直接对齐的受控基线，建议先在 LIBERO-Plus 1.5× 上复现 73.04→87.17 这一组消融再扩展。
2. **推理预算分配**：除非有明确证据表明联合生成带来超过延迟代价的收益，否则不要在动作专家里开启未来视频 token 的推理期 attention。若已有 RTC 系统跑不动，优先采用 SwiftRTC 式的免重训优化（AutoAct 依赖追踪 + FC-VJP 限制反向到 32 action queries + XSO 跨步重叠），而不是重训一个更轻的生成骨干。
3. **状态表示选型**：涉及遮挡、自由空间、可移动物体的长时操作，值得评估 VoxWAM 式的固定坐标 2 cm 语义占据场；其「双欧拉-拉格朗日」双监督明确指出单一视频帧或单一表面点轨迹会漏掉什么，可作为设计新损失函数的检查表。
4. **数据引擎架构**：把「结构验证」与「外观生成」拆成两级——先用显式 3D 引导 + 物理引擎（MoRA-World）或解耦仿真/渲染（SplatWorlds）产出经过验证的状态与动作，再让生成模型补视觉多样性。SplatWorlds 的 3.2 s/样本离线重组与 MoRA-World 的 OMP 任务程序编译都说明，coding agent + 可验证模拟器是放大有限真机数据的低成本杠杆。
5. **评测口径**：任何「世界模型更强」的声明都应拆报两项——训练期监督增益（同推理图）与推理期生成增益（含延迟）；跨论文成功率一律不得横向比较绝对值，只在各自协议内读方向。本期图表严格遵循这一口径。

## 七、边界与未解问题

- **受控实验的边界**：41454 的结论基于 Qwen3-VL-8B 与 Wan2.2-TI2V-5B 这一对基座、638M 动作专家与特定示范集；「训练期监督全面压倒推理期生成」是否在所有基座规模、所有动作 head（非 flow-matching）与长时程任务上成立，仍需更多受控点。其 Joint 臂在 LIBERO 上 −2.05pp 的具体原因原文未给出机制性解释。
- **延迟口径不可外推**：83.11 / 83.25 / 399.91 ms 是 RTX 5090 上每 32 动作块的 200 次单样本均值；SwiftRTC 的 1.71–2.40× 是 RTX PRO 6000 与 H800 上的 CUDA-graph 优化 RTC 加速，两者硬件与代码栈不同，不可拼接成一个统一速度表。
- **物理保真仍未被训练期监督自动解决**：作为边界支撑核对的 `arXiv:2612.40834`（WorldPACE，2026-12-24 提交，CVPR 2027 Submission）明确指出「感知逼真不等于物理保真」，当前世界模型常幻觉接触动力学、物体状态转移与任务执行边界；其 value-guided calibration + aligned self-forcing + grounded feature alignment 在 WorldArena 2.0 与真机操作上取得 overall +38%、OOD +50% 的评分提升（来自摘要，未独立复现）。这说明本期六篇用结构化监督与显式几何缓解了部分问题，但「未来预测的物理一致性」仍是开放问题。
- **机构、代码与复现缺口**：MoRA-World 的 arXiv HTML 与 PDF 首页未给传统机构名，仅署 World Model Team；SwiftRTC 未见独立公开仓库；VoxWAM 与 SplatWorlds 仅见项目页、代码尚未开放。40194 与 40948 的真机验证深度低于 41454 与 40964，40948 的 72.2%→91.1% 依赖「有限真机数据 + π0.5」这一特定组合，换个基座是否成立未知。
- **图源与核实口径**：本期 8 张论文原图均来自 arXiv HTML 原生 PNG 或 SVG 渲染，图注按 `figs_manifest.json` 的英文 `Figure N` 与肉眼核对确定（抓取序号 `figN` 与原文编号普遍错位，不可直接沿用）；所有成功率、延迟、预算数字逐字核对 arXiv 摘要、正文与 Table/Figure，派生 Δpp 与倍数已在图表脚注与 `_src` 中显式标注。

## 八、文献清单

1. WAM Beats VLA on Most Tasks in a Controlled Comparison — arXiv:2612.41454 — https://arxiv.org/abs/2612.41454 — 代码：https://github.com/iPPLab/WAM-vs-VLA
2. Motion World Models for Robot Control — arXiv:2612.41448 — https://arxiv.org/abs/2612.41448 — 项目/代码：https://lostxine.github.io/MWMs/
3. SwiftRTC: Accelerating Real-Time Chunking in World Action Models Without Retraining — arXiv:2612.39884 — https://arxiv.org/abs/2612.39884
4. VoxWAM: 4D Semantic Occupancy Fields for World-Action Manipulation from Multi-View RGB — arXiv:2612.40194 — https://arxiv.org/abs/2612.40194 — 项目页：https://yanty123.github.io/voxwam/
5. MoRA-World（混合神经模拟器与 OMP） — arXiv:2612.40964 — https://arxiv.org/abs/2612.40964 — 项目页：https://morphi-ai.github.io/world-engine/ — 代码：https://github.com/morphi-ai/MoRA-World
6. SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation — arXiv:2612.40948 — https://arxiv.org/abs/2612.40948 — 项目页：https://vpx-ecnu.github.io/SplatWorlds-web
7. WorldPACE（边界支撑，非本期主角） — arXiv:2612.40834 — https://arxiv.org/abs/2612.40834 — 项目页：https://xxreinsno.github.io/worldpace/
