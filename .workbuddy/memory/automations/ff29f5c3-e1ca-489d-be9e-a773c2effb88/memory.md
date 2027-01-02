# 具身智能前沿雷达 · 自动化执行记忆

> 仅记高层执行摘要与跨次复用要点，不放全文。完整规范见仓库 PLAYBOOK.md。

## 2027-01-02

- 产出：`notes/2027-01-02-memory-event-ledger.md`（D08 第三次主领域，17142 非空白字符、10 张图），主线「记忆不是容器，是一套带索引口径的账本：具身记忆正从『时间缓冲』转向『事件与因果索引』」——六篇 12-30~31 提交的工作 arXiv:2612.50651 RoboMME-Tempo/TDSG / 2612.48606 MEMI / 2612.49986 OnCue / 2612.49995 MemoWrist / 2612.50648 TaskJev / 2612.49708 RoGE，按评测扰动 / 反演目标 / 按需召回 / 空间锚点 / 有界压缩 / 作废权限组织；核心判断「胜负手不在容量而在索引口径与作废权限，隔离扰动帧对照是定位记忆接口的关键证据」。
- 图：6 张 arXiv 原图（50651 Fig3、48606 Fig2、49986 Fig2、49995 Fig3、50648 Fig2、49708 Fig1；共抓 12 张）+ 5 张自绘（01–04 + 新增第 20 类 `memory_ledger_audit` 变速斜率 × 五类账本卡片，含两条隔离扰动帧灰色虚线对照）；`make_charts.py` 新增第 20 类并修同名长标签重叠（`x=-0.74` / `xlim(-0.78,1.28)` / 短标签 + 同色引线），`sync_to_github.py` 注册第 20 类中文标题。
- 记账：PLAYBOOK 第九节新增 01-02 行，第十节新增 7 条经验（图注陷阱第十六次 / 邮箱不得推测机构 / 隔离对照排除法 / 异量纲账本卡片 / 长标签避让 / 负向证据保留 / 六篇分工而非竞品排名），第四节之四新增第 20 类画法规范，第十一节新增进化日志与三个进化问题回答；`--check` 零错误。
- 入库：sync --push 报 fetch first → 立即 `gh_push.py` 兜底（429 成功 / 0 失败，约 56 分钟）；删除远端昨日孤儿 `19_think_time_budget.png/svg` 与误入库的 `_tmp_*` 临时素材并清理本地 git 索引；gh api 回读确认远端 tree 含今日笔记 + 12 原图 + 10 图表快照、README/docs/index.html 含今日进展与第 20 类中文标题、PLAYBOOK 含 10 处 2027-01-02；远端全局图表现为 01–04 + 20 共 10 文件。
- 下次：第 18 天；7 天内已做主领域为 D03(12-25)、D07(12-26)、D06(12-27)、D02(12-28)、D10(12-29)、D01(12-30)、D04(12-31)、D09(01-01)、D08(01-02)，注意主题去重；注意 `sync_to_github.py --check` 会把 `_tmp_*` 一并 `git add`，跑完绘图/核验后务必清理临时素材，避免被 `gh_push.py` 推上远端。

## 2027-01-01

- 产出：`notes/2027-01-01-think-time-budget.md`（D09 第二次主领域，16363 非空白字符、11 张图），主线「思考时间要收费：计算预算从『统一加码』变成『按相位、权限与比特分配』」——六篇 12-29~31 提交的工作 arXiv:2612.48092 ThinkTime-Bench / 2612.49170 Neso-Flash / 2612.48877 PhaseRUA / 2612.47935 Reflex-RUA / 2612.46308 Robota-PD / 2612.49644 Budget-Adaptive VLA，按时钟/解耦/权限/分支/蒸馏/比特六层组织；核心判断「思考时间从免费假设变成可计费的一阶资源，胜负手是把预算分配到正确的层」。
- 图：6 张 arXiv 原图（48092 Fig2、49170 Fig2、48877 Fig1、47935 Fig2、46308 Fig3、49644 Fig1；共抓 12 张）+ 5 张自绘（01–04 + 新增第 19 类 `think_time_budget` 计费排名反转斜率图 + 六层预算卡片）；`make_charts.py` 注册第 19 类并修 `chart_radar()` 满分顶点标签碰撞（`pad=18` + `ylim(0,5.6)`），`sync_to_github.py` 注册第 19 类中文标题。
- 记账：PLAYBOOK 第九节新增 01-01 行，第十节新增 7 条经验（图注陷阱第十五次 / 时间扭曲回放仅适用等待式智能体 / 加速比排除项不可拼接 / MolinX Team 机构边界 / 异量纲预算卡片 / 雷达满分顶点避让 / 反例负值保留），第四节之四新增第 19 类画法规范，第十一节新增进化日志与三个进化问题回答；`--check` 零错误。
- 入库：sync --push 报 fetch first → 立即 `gh_push.py` 兜底（395 成功 / 1 失败，约 47 分钟）；1 个历史 `422 sha` 用远端 tree sha + stdin PUT 补齐；删除远端昨日孤儿 `18_target_audit_gate.png/svg`；gh api 回读确认远端 tree 含今日笔记 + 12 原图 + 10 图表快照、README/docs/index.html 含今日进展与第 19 类中文标题、PLAYBOOK 含 10 处 2027-01-01；远端全局图表现为 01–04 + 19 共 10 文件。
- 下次：第 16 天；7 天内已做主领域为 D05(12-24)、D03(12-25)、D07(12-26)、D06(12-27)、D02(12-28)、D10(12-29)、D01(12-30)、D04(12-31)、D09(01-01)，注意主题去重；远端 `assets/charts` 现仅 01–04 + 19 共 10 文件。

## 2026-12-31

- 产出：`notes/2026-12-31-audit-the-target-humanoid.md`（D04 第二次主领域，15243 非空白字符、11 张图），主线「先审靶子，再训策略」——五篇 12-29 提交的工作 arXiv:2612.46197 Flight-Event Audit / 2612.46631 ECoRetarget / 2612.46645 OmniTree / 2612.46728 eRFFKooP / 2612.47170 Selection Regret，按 L1 物理合法性 / L2 交互几何保真 / L3 目标集可兼容 / L4 评估尺子效度四道审计闸门组织；核心判断「大量被记为策略跟踪失败的现象有一部分是参考数据与评估口径的记账错误，一阶量审计先于策略规模」。
- 图：6 张 arXiv 原图（46197 Fig1/2、46631 Fig1、46645 Fig2/3、47170 Fig3；共抓 15 张）+ 5 张自绘（01–04 + 新增第 18 类 `target_audit_gate` 异量纲审计卡片 + 同执行换尺子斜率交叉）；`make_charts.py` 注册第 18 类并修 `chart_radar()` 5 分顶点标签碰撞，`sync_to_github.py` 注册第 18 类中文标题。
- 记账：PLAYBOOK 第九节新增 12-31 行，第十节新增 7 条经验（图注陷阱第十四次 / 柱内数字放大读取 / 异量纲不做同轴条形 / 倒置 y 轴卡片顺序 / 雷达标签外移 / 内置 SVG 渲染稳定 / 换尺子须锁同协议），第四节之四新增第 18 类画法规范，第十一节新增进化日志与三个进化问题回答；`--check` 零错误。
- 入库：sync --push 报 fetch first → 立即 `gh_push.py` 兜底（371 成功 / 0 失败，约 28 分钟）；删除远端昨日孤儿 `17_rl_signal_supply_map.png/svg`；gh api 回读确认远端 tree 含今日笔记 + 15 原图 + 10 图表快照、README/docs/index.html 含今日进展与第 18 类中文标题、PLAYBOOK 含 10 处 2026-12-31；远端全局图表现仅 01–04 + 18 共 10 文件。
- 下次：第 15 天；7 天内已做主领域为 D05(12-24)、D03(12-25)、D07(12-26)、D06(12-27)、D02(12-28)、D10(12-29)、D01(12-30)、D04(12-31)，注意主题去重；远端 `assets/charts` 现仅 01–04 + 18 共 10 文件。

## 2026-12-30

- 产出：`notes/2026-12-30-rl-reward-supply.md`（D01 第二次主领域，17954 非空白字符），主线「奖励从哪来：RL 重回具身主舞台的五条信号补给线与一层权限边界」——六篇 12-27~28 提交的工作 arXiv:2612.44465 CAPO / 2612.43279 VSR / 2612.43532 FARVLA / 2612.43622 SAGE-PhyRUA / 2612.45317 η0-RL / 2612.45315 Hybrid RL+Planner，按人类纠正 / 仿真状态价值 / 跨域力对齐 / 物理实验验收 / 确定性 RLVR 验证器 / 运行期可行性评估六条补给线组织；核心判断「训练期密集价值适合指导梯度，运行期可行性评估才配决定控制权归属，动作层需可退出门控、技能层需物理硬验收」。
- 图：7 张 arXiv 原图（44465 Fig2、43279 Fig1、43532 Fig2、43622 Fig2、45317 Fig2/Fig1、45315 Fig2；共抓 12 张）+ 5 张自绘（01–04 + 新增第 17 类 `rl_signal_supply_map` 信号补给线矩阵 + 同协议权限错配崩塌哑铃，保留 −88.7/−41.0/−20.0pp 负值）；`sync_to_github.py` 注册第 17 类中文标题。
- 记账：PLAYBOOK 第九节新增 12-30 行，第十节新增 7 条经验（PDF 首页补 CAPO 机构 / 图注陷阱第十三次 / radar 评分与 `_src` 对账 / 短标签防重叠 / 训练期价值 ≠ 运行期可行性 / 负向崩塌保留 / 派生量验算），第四节之四新增第 17 类画法规范，第十一节新增进化日志与三个进化问题回答；`--check` 零错误。
- 入库：sync --push 报 443 连接失败 → 立即 `gh_push.py` 兜底（343 成功 / 0 失败，约 33 分钟）；删除远端昨日孤儿 `16_skill_interface_stack.png/svg`（注意先按 Contents API `.sha` 删，git tree sha 在本次曾触发 409）；gh api 回读确认远端 tree 含今日笔记 + 12 原图 + 10 图表快照、README/docs/index.html 含今日进展与第 17 类中文标题、PLAYBOOK 含 10 处 2026-12-30。
- 下次：第 15 天；7 天内已做主领域为 D08(12-23)、D05(12-24)、D03(12-25)、D07(12-26)、D06(12-27)、D02(12-28)、D10(12-29)、D01(12-30)，注意主题去重；远端 `assets/charts` 现仅 01–04 + 17 共 10 文件。

## 2026-12-29

- 产出：`notes/2026-12-29-skill-interface-ecosystem.md`（D10 首次主领域，10 类子领域全覆盖，16568 非空白字符），主线「技能共享的单位变了：从共享权重与轨迹，到共享可重绑定的接口契约」——六篇 12-25~26 提交的工作 arXiv:2612.42300 DexHarness / 2612.41662 Uni-MemRSI / 2612.42238 AtomBFM / 2612.42946 CRANE / 2612.42814 LazyRUA / 2612.41875 JoyBench 1.0，按 L1 数据侧原子词表 / L2 控制侧可组合原子 / L3 进程侧参数化工具与记忆 / L4 系统侧共享技能库与免训练 harness 四层接口栈组织；核心判断「越靠下越冻结中枢、现场绑定，接口契约先于共享资产」。
- 图：6 张 arXiv 原图（42300 Fig1、41662 Fig1、42238 Fig2、42946 Fig2、42814 Fig2、41875 Fig4；后者为独立 SVG 手动补抓）+ 5 张自绘（01–04 + 新增第 16 类 `skill_interface_stack` 四层接口契约矩阵 + 同协议哑铃图含 LazyRUA −1.0pp / 调用 −26.3% 反例）。`fetch_paper_figs.py` 已内置 SVG 主图配对渲染与 Figure 1–3 加权排序；`sync_to_github.py` 注册第 16 类中文标题。
- 记账：PLAYBOOK 第九节新增 12-29 行，第十节新增 6 条经验（SVG 内置、图注陷阱第十二次、工具数≠技能数、派生占比验算、文末脚注/PDF 首页取机构、层序方向），第十一节新增进化日志与第 16 类画法规范；`--check` 零错误。
- 入库：sync --push 报 fetch first → 立即 gh_push.py 兜底（318 成功 / 0 失败，约 29 分钟）；删除远端昨日孤儿 `15_supervision_vs_inference.png/svg`；gh api 回读确认远端 tree 含今日笔记 + 19 原图 + 10 图表、README/HTML 含第 16 类中文标题与今日进展、PLAYBOOK 含 9 处 2026-12-29。
- 下次：第 14 天；D10 已覆盖，10 类均已做过主领域，后续注意 7 天内主题去重（尤其 D10/D02/D03/D08）；远端 `assets/charts` 现仅 01–04 + 16 共 10 文件。

## 2026-12-28

- 产出：`notes/2026-12-28-world-model-supervision-vs-inference.md`（D02 第二次主领域，6548 中文字），主线「世界模型到底在训练时还是推理时起作用」——六篇 12-23~24 提交的工作 arXiv:2612.41454 WAM vs VLA 受控归因 / 2612.41448 MWMs / 2612.39884 SwiftRTC / 2612.40194 VoxWAM / 2612.40964 MoRA-World / 2612.40948 SplatWorlds（另核对 2612.40834 WorldPACE 作物理保真边界支撑）；核心判断「WAM 大头收益来自训练期视频监督与结构化状态，推理期生成未来只换 +0.50–4.67pp 却 4.8× 延迟，LIBERO 上 −2.05pp；生成应留在训练损失或离线数据引擎」。
- 图：8 张 arXiv 原图（11 张 PNG 抓取 + 41454 的 Figure 2/3/7 为 HTML `<object type="image/svg+xml">`，用 PyMuPDF 渲染 SVG 为 PNG 兜底）+ 5 张自绘（01–04 + 新增第 15 类 `supervision_vs_inference` 左对数轴延迟—成功率因果箭头、右六设置双色派生 Δpp 并保留 −2.05pp 负值）；`sync_to_github.py` 注册第 15 类中文标题。
- 入库：sync --push 报 443 Connection reset → 立即 gh_push.py 兜底（286 成功 / 0 失败，约 21 分钟）；删除远端昨日孤儿 `14_embodiment_state_stack.png/svg`；gh api 回读确认远端 tree 含今日笔记 + 14 原图 + 10 图表、README/HTML 含第 15 类中文标题与今日进展、PLAYBOOK 含 8 处 2026-12-28。
- 沉淀进 PLAYBOOK：6 条经验（SVG 主图渲染兜底 / 图注编号陷阱第十一次 / 机构留白两种新边界 / 延迟口径不可拼接 / 反例负值保留 / 双 panel 成本—收益画法）、1 条进化日志、第 15 类画法规范。
- 下次：第 13 天，D10「技能共享与开源生态」仍从未做过主领域；远端 assets/charts 现仅 01–04 + 15 共 10 文件。

## 2026-12-27

- 产出：`notes/2026-12-27-embodiment-as-state.md`（D06 首次作为主领域，7442 中文字），主线「本体作为一等状态变量」——六篇 12-23~24 提交的工作 arXiv:2612.41437 RUA-R1 / 2612.40660 SteerWBC / 2612.40583 LeanRetarget / 2612.41243 YanLing / 2612.38709 ReTone / 2612.40758 Hi-H2H，按 L4 训练分布 / L3 数据重定向 / L2 接口货币 / L1 硬件漂移四层组织；核心判断「瓶颈已从优化力度迁移到本体状态的表示粒度与在线权限」，反共识证据含 RUA-R1 固定 5-Sim 加倍步数 71.4→71.4 零增益、ReTone 固定调参封顶与故意不做精确补偿、Hi-H2H 机器人空间关节目标优于人类空间姿态、YanLing 物体反馈 +76.4pp。
- 图：7 张 arXiv 原图（41437 Fig1/2 PDF 裁图、40660 Fig2、40583 Fig2、41243 Fig1/2、38709 Fig1、40758 Fig1）+ 5 张自绘（01–04 + 新增第 14 类 `embodiment_state_stack` 左四层哑铃右三条「更努力≠更对」消融链）。`fetch_paper_figs.py` 新增 PyMuPDF `pdf_fallback()` 解决 `ltx_missing_image`；修复时间线长标签叠字（data.json 折行）与雷达六系列图例撞标题（图例置底 ncol=3）；`sync_to_github.py` 注册 `14_embodiment_state_stack` 中文标题。
- 入库：sync --push 报 fetch first → 立即 gh_push.py 兜底（256 成功 / 3 失败，约 34 分钟），3 个失败用定点脚本一次补齐（1 个历史 422 sha、2 个网络/TLS 波动，含今日 `04_capability_radar.png`）；删除远端昨日孤儿 `13_spatial_state_ladder.png/svg`。回读确认远端 tree 含今日笔记 + 11 原图 + 10 图表、README/HTML 含今日进展与第 14 类中文标题、PLAYBOOK 含 9 处 2026-12-27。
- 沉淀进 PLAYBOOK：6 条经验（PDF 兜底图源 / 图注陷阱第十次 / PDF 首页取机构 / 消融链中间点不可编造 / 时间线与雷达碰撞 / 主图环境名与真机平台辨析）、1 条进化日志、第 14 类四层栈图画法。
- 下次：第 12 天，D10 仍从未做过主领域；远端 assets/charts 现仅 01–04 + 14 共 10 文件。

## 2026-12-26

- 产出：`notes/2026-12-26-explicit-spatial-state.md`（D07 首次作为主领域，7192 中文字），主线「显式空间状态三层栈：L1 度量编码 / L2 显式几何接口 / L3 持久化空间记忆」——五篇 12-23~24 提交的工作 arXiv:2612.39846 Spatial Coding First Exam / 2612.40603 GRAM / 2612.40587 EquiKey / 2612.41439 Seasoned Place / 2612.39390 SPM-Nav；核心判断「通用 VLM 度量编码已反超五个专用深度模型（AbsRel 0.0824 / δ₁ 92.95% vs DA3 0.1615/74.08%），但直接多喂几何仅 +4.5pp、加时间戳反降 −8.2pp；瓶颈已迁移到状态接口与持久记忆的权限设计，存因果与验证而非裸特征或裸时间戳」。
- 图：5 张 arXiv 原图（39846 Fig2、40603 Fig2、40587 Fig2、41439 Fig2、39390 Fig1）+ 5 张自绘（01–04 + 新增第 13 类 `spatial_state_ladder` 左哑铃右三条反直觉消融链）。修复 `fetch_paper_figs.py` 大图 `IncompleteRead`（重试 3 次）与单篇重试覆盖 manifest（按 arXiv ID 合并）；`make_charts.py` 用统一 GridSpec + subplots_adjust 消除多 panel 重叠；`sync_to_github.py` 注册 `13_spatial_state_ladder` 中文标题。
- 入库：sync --push 报 fetch first → 立即 gh_push.py 兜底（233 成功 / 2 失败，约 32 分钟；2 个失败均为历史文件 422 sha 不匹配，今日全部文件成功），随后用远端 tree sha + stdin PUT 修复 2 个历史文件并删除孤儿 `12_rsi_gate_ruler.png/svg`；回读确认远端 tree 含今日笔记 + 10 原图 + 10 图表、README/HTML 含今日进展与第 13 类图中文标题、PLAYBOOK 含 8 处 2026-12-26。
- 沉淀进 PLAYBOOK：6 条经验（大图重试与 manifest 合并 / 图注编号陷阱第九次 / 宽表按表头逐列对齐 / GridSpec 多 panel / 机构留白 / gh_push 422 sha 修复）、1 条进化日志、第 13 类三层栈图画法。
- 下次：第 11 天，D06/D10 仍从未做过主领域；远端 assets/charts 现仅 01–04 + 13 共 10 文件。

## 2026-12-25

- 产出：`notes/2026-12-25-rua-self-improvement-transfer.md`（D03 第二次做主领域，约 2.48 万非空白字符），主线「RUA 的递归自我改进能否迁出练习场」——五篇 RUA（Robot-Use Agents）工作 arXiv:2612.37516 RUA-Arena / 2612.40549 LoopRUA / 2612.40330 STARS* / 2612.38306 WorldRUA / 2612.40783 Obs2Act；核心判断「RSI 收益不是 harness 的固有属性，巨大增益只在可练模拟器 × 有护栏验证器 × 真实反馈汇合处出现，迁移天花板由验证器的眼睛与评分尺子决定」，关键数字 Astra 13.3→68.9、SEEK 24.4→12.8 负例、STARS* 板 E 7.6→66.2、WorldRUA 85.0→90.6、Obs2Act 53.3→93.3。
- 图：5 张 arXiv 原图（37516 Fig2、40549 Fig2、40330 Fig1、38306 Fig4、40783 Fig1；弃用 2 张图注/内容不符候选）+ 5 张自绘（01–04 + 新增第 12 类 `rsi_gate_ruler`）。make_charts.py：success_compare 长脚注 textwrap 折行 + 动态底部留白、域分布配色改循环取色扩至 10 色；sync_to_github.py：chart_label 注册 12_rsi_gate_ruler（key_map + CHART_LABELS），主页 alt/figcaption 显示中文标题。
- 入库：sync --push 报 git push fetch first 被拒 → 立即 gh_push.py 兜底成功（212 文件 0 失败，约 21 分钟）；远端 assets/charts 发现昨日孤儿 11_contact_clock_ladder.png/svg 已 DELETE；回读确认远端 tree 含笔记 + 5 原图 + 10 图表、README 含 12-25 与图表中文标题、PLAYBOOK 含 12-25 共 11 处（清单 1 + 经验 8 + 进化日志 1 + 画法 1）。
- 沉淀进 PLAYBOOK：8 条经验（长脚注折行/标签错位引线/图注对图抓错宁弃用/数字只在图柱须开图读/ltx_authors 取机构/Table 分母不一致原样保留/测试板试次污染须点明/heredoc 中文引号改临时脚本）、1 条进化日志、第 12 类 RSI 闸门与尺子图画法。
- 下次：第 10 天，D06/D07/D10 仍从未做过主领域；远端 assets/charts 现仅 01–04 + 12 共 10 文件。

## 2026-12-24

- 产出：`notes/2026-12-24-contact-first-class.md`（D05 首次作为主领域，7801 中文字），主线「让接触成为一等公民」——五篇 12-22 提交的工作（arXiv:2612.37035 TouchICL / 2612.36765 CAFT / 2612.37032 Touch-AoE / 2612.37085 ForceSteer / 2612.36878 PPDPR）从视频触觉标注、跨传感器力校准、多接触代数估计、30 Hz 顺应执行与 200 ms 块内制动五个位置，共同把接触提升为具有独立时钟与控制权限的一等信号；核心判断「胜负手不是给 VLA 加触觉 token，而是把触觉权限放在哪一层时钟上」，反共识点包括「触觉最大红利是刹车而非看清」「自进化技能库多轮后置信区间跨零、回退翻倍」「PPDPR 单接触反输 rm-Code、三接触反超 +34.6pp」。
- 图：5 张 arXiv 原图（37032 Fig1、36765 Fig1、36878 Fig2、37085 Fig2、37035 Fig2）+ 5 张自绘图表。新增第 11 类 `contact_clock_ladder`（对数轴接触时钟阶梯 + 快慢双环连线 + 右侧独立增益列，覆盖 0.033 s→7.2e6 s 十个数量级）；sync_to_github.py 新增 `chart_label()` 使 README/HTML 图表 alt/figcaption 显示中文标题；域分布配色扩至 8 色。
- 入库：git push 报 443 Connection reset，直接跑 `python gh_push.py` 兜底成功（194 文件 0 失败）；删除远端孤儿 `10_metric_reversal.png/svg`；gh api 回读（tree/笔记/原图/图表/README/PLAYBOOK）全部通过。
- 沉淀进 PLAYBOOK：5 条经验（图注编号陷阱第七次命中且出现「首图即 Figure 1」反向情况 / 口径脚注第 N 组逐项复核 / 派生换算三处标注 / 对数轴短刻度避让缺字 / 6 组短标签）、1 条进化日志、自绘图表规范新增第 11 类画法。

## 2026-12-23

- 产出：`notes/2026-12-23-consequence-over-action-error.md`（D08，18934 非空白字符），主线「100% 成功率之后：为『后果』而不是『动作误差』记账」——六篇 12-21 提交的工作（arXiv:2612.35054 / 2612.35085 / 2612.35168 / 2612.35259 / 2612.34830 / 2612.35217）从病因（自证视角 19/20 抓错色）、后果（误差更大却完成更多 53/128 vs 17/128）、诊断（零训练 VP/VSD 真机 bACC 90.50%）、评测（490 满分程序 66%–75% 被破防、迁移仅 10%）、治疗（PARIS 教师禁用 247/250）、交互边界（70.5% 现场约束违背且语言仍流畅）六个位置反击「开环误差小 + 固定集成功率高 = 可靠」的默认假设。核心判断：可靠性度量正迁移到闭环后果 + 可诊断性 + 可恢复性。
- 图：6 张 arXiv 原图（35054 Fig1、35085 Fig1、35168 Fig2、35259 Fig2、34830 Fig2、35217 Fig2）+ 5 张自绘图表。新增第 10 类 `metric_reversal`（各指标内派生归一化斜率交叉 + 物理裕度反转双柱）；标题改为 data.json 的 `timeline_title`/`success_compare_title` 数据驱动，图例上移避让 98.8% 标签，域分布扩至 7 色。
- 入库：git push 报 fetch first，直接跑 `python gh_push.py` 兜底成功（172 文件 0 失败）；删除远端孤儿 09_supervision_funnel.png/svg；PLAYBOOK 三节更新并单独 PUT 同步孤儿清理经验；gh api 回读（tree/笔记/assets/图表/README/PLAYBOOK）全部通过。
- 沉淀进 PLAYBOOK：6 条经验（图注编号陷阱第六次命中且出现 panel 残缺变体 / 同组连号论文标注 / 标题硬编码漂移 / 图例与 98.8% 标签重叠 / 微软雅黑缺上标负号 / 孤儿图表第三次出现）、1 条进化日志、自绘图表规范新增第 10 类画法。

## 2026-12-22

- 产出：`notes/2026-12-22-human-video-supervision.md`（D08，5894 中文字），主线「把人类视频编译成机器人动作」——五篇 12-12~12-17 提交的工作（arXiv:2612.25745 Web-VLA / 2612.29351 EgoCraft / 2612.19892 Ego-MINT / 2612.24835 Anneal / 2612.24933 HWM-0）把「人类视频→机器人动作」从采集问题变成编译问题，分别在几何层/语义层/行为词表层/标注器层/世界模型层给出五个编译目标；核心判断是「胜负手从采更多数据转移到编译成哪种监督信号，抽象层选择是工况-dependent 取舍」。反共识点：主动丢弃数据（EgoCraft 只留 L1-L2、Web-VLA 只留 5.68%）与编译器本身值得单独 scale（Anneal 20K h wrist error −61% 未饱和）。
- 图：4 张 arXiv 原图（Web-VLA Fig2 数据流水线、EgoCraft Fig4 动作分级+VQA、Ego-MINT Fig1 行为词表、Anneal Fig1 标注器 teaser）+ 3 张自绘图表。新增第 9 类 `supervision_funnel`（三阶段留存率对数轴漏斗 + 跨论文数据规模双 panel）；修复 success_compare 脚注硬编码上一期内容 bug（改为 data.json 的 success_compare_note 字段读取）。
- 入库：git push 报 fetch first，直接跑 `python gh_push.py` 兜底成功（147 文件 0 失败）；回读发现远端孤儿 08_speedup_logbar.png/svg，已用 gh api -X DELETE 带 sha 删除；PLAYBOOK 经验账本补充条目后单独 PUT 同步。gh api 回读全部通过（远端笔记/assets/图表/README/PLAYBOOK/index 均含当天更新）。
- 沉淀进 PLAYBOOK：5 条经验（图注编号陷阱第五次命中 / HTML 末尾 Contributors and Affiliations 取全机构 / WebFetch 全文搜数字逐字引用 / 图注脚注数据驱动 / 孤儿图表再删）、1 条进化日志、自绘图表规范新增第 9 类画法。

## 2026-12-21

- 产出：`notes/2026-12-21-wam-inference-stack-efficiency.md`（D09，4764 中文字），主线「省掉哪一半」——五篇 12-17 提交的工作（arXiv:2612.29375 WAMology / 2612.29342 SwiftWAM / 2612.29141 Spec-WAM / 2612.29037 DirectAct / 2612.28804 SpikeWAM）把「WAM 太贵」拆成组件必要性地图 + 训练配方/调度/动作头/视觉搜索四条裁剪路线；核心判断是「可删性是工况属性而非组件属性，局部加速倍数不等于端到端收益」。
- 图：4 张 arXiv 原图（SwiftWAM Fig1、Spec-WAM Fig2、DirectAct Fig3、SpikeWAM Fig2）+ 3 张自绘图表。新增第 8 类 `speedup_logbar`（对数轴成本裁剪倍数图，按环节分层配色 + 口径脚注）；修复 `success_compare` 五组长标签重叠（短标签 + 图例居中 + 图底脚注）。
- 入库：git push 报 443 Connection reset，直接跑 `python gh_push.py` 兜底成功（124 文件，0 失败）；手动删除远端孤儿 `07_wm_insertion_map.png/svg`；gh api 回读全部通过（远端图表仅剩本期 5 张）。
- 沉淀进 PLAYBOOK：4 条经验（图注编号陷阱第四次命中 / TikZ-SVG 主图抓不到 / 长标签重叠修复 / HTML 首页无单位如实标注）、1 条进化日志、自绘图表规范新增第 8 类画法。

## 2026-12-20

- 产出：`notes/2026-12-20-differentiable-wm-humanoid-control.md`（D04，5420 中文字），主线「可微世界模型插进控制回路」——四篇论文（arXiv:2612.23596 Super Visual Mimic / 2612.24638 Motion Priors / 2612.22962 SuperSafe / 2612.23185 Human-Meta-Human-Humanoid）把同一组件分别插在想象训练/梯度桥/安全证书/接触残差四个位置；核心判断是共同假设为「不必生成逼真未来，只需在决策关心的量上局部可微」，真正分歧是可微边界画在哪一层。
- 图：4 张 arXiv 原图 + 5 张自绘图表（新增第 7 类 wm_insertion_map 角色矩阵；长数字 textwrap 折行修复溢出）。本期未用 interface_ladder/metric_mismatch，避免无数据硬凑。
- 入库：git push 再次报 fetch first；按手册直接跑 `python gh_push.py` 兜底成功（102 文件，0 失败）；手动删除远端孤儿 06_interface_ladder.png/svg；gh api 回读全部通过。
- 沉淀进 PLAYBOOK：3 条经验（HTML 首页逐字取单位与 Table 数字 / 图注编号陷阱第三次命中 / 矩阵长数字折行）、1 条进化日志、自绘图表规范新增角色矩阵图画法；sync_to_github.py 主页新增从笔记自动抽取「本期一句话」。

## 2026-12-19

- 产出：`notes/2026-12-19-vision-prior-action-interface.md`（D02，5206 中文字），主线「视觉先验够强，卡点在那层接口」——四篇论文（arXiv:2612.26898 WAIM / 2612.24998 Sage-DexMan / 2612.24082 Vision-First / 2612.28983 Pelican-Sim 2.0）在"先验如何接到动作"上给出四个切分点，核心判断是接口显式度随本体自由度上升、先验保留度才是隐藏主变量。
- 图：4 张 arXiv 原图 + 5 张自绘图表（新增第 6 类「接口层消融阶梯图」interface_ladder）；修复旧图残留缺陷（生成/归档前清空）。
- 入库：git push 报 fetch first 失败，按手册直接跑 `python gh_push.py` 兜底成功（81 文件，0 失败）；手动删除远端孤儿 05_metric_mismatch.png/svg；PLAYBOOK 经 stdin 管道同步。gh api 回读全部通过。
- 沉淀进 PLAYBOOK：4 条经验（旧图清理 / 图注编号陷阱再验证 / abs Comments 藏主页 / gh_push 不删孤儿文件）、1 条进化日志、自绘图表规范补充消融阶梯图与旧图清理原则。

## 2026-12-18（首次带记忆运行）

- 产出：`notes/2026-12-18-action-representation-lever.md`（D01，10247 字），主线「动作表征是被低估的杠杆」，四篇论文（arXiv:2612.22208 / 2612.18079 / 2612.18449 / 2612.17870）从条件/监督/目标/指标四层佐证，核心判断是「代理指标与真实能力系统性背离」。
- 图：4 张 arXiv 原图 + 5 张自绘图表（新增第 5 类「指标背离图」），全部本地归档并入库。
- 入库：git push 到 443 被重置，按手册直接跑 `python gh_push.py` 兜底成功（59 文件，0 失败）；gh api 回读全部通过。
- 沉淀进 PLAYBOOK：3 条经验（Python310 解释器 / manifest 图注编号陷阱 / 图表按日归档）、1 条进化日志、第四节之四新增两条画法与归档规范。

### 下次运行必读要点

1. **解释器**：默认 python 3.13 无 matplotlib；跑 `make_charts.py` 必须用 `C:/Users/卒星轩/AppData/Local/Programs/Python/Python310/python.exe`。`fetch_paper_figs.py` / `sync_to_github.py` 用默认 python 即可。
2. **归档**：生成图表后跑 `python <Python310> make_charts.py --archive <今日slug>`，笔记插图一律用自己目录 `assets/charts/` 的快照，勿用全局路径。
3. **图注编号**：figs_manifest.json 的 `figN` 是抓取序号，以 caption_en 内「Figure N」为原文编号，且开图肉眼核对。
4. **去重**：已收录清单现含 12-17 至 2027-01-02 共 17 篇（每日一篇），最近 7 天主领域依次 D07(12-26)/D06(12-27)/D02(12-28)/D10(12-29)/D01(12-30)/D04(12-31)/D09(01-01)/D08(01-02)；7 天内勿让这些主题再做主角，具体主题与核心论文见 PLAYBOOK 第九节。
5. **push**：git push 大概率失败（可能是 443 重置，也可能是 fetch first 远端领先），不要重试，直接 `python gh_push.py`（约 8 分钟）。注意 gh_push 不删远端孤儿文件，本地清理掉的旧图表仍留远端，需手动 `gh api -X DELETE .../contents/<path> -f sha=<sha>`。
6. **大文件同步**：PLAYBOOK.md 的 base64 超过命令行长度限制（Argument list too long），必须用 Python 构造 JSON 经 `--input -` 管道传给 `gh api -X PUT`，勿用 `-f content=`。
7. **图表清理**：make_charts.py 已在 main() 与 --archive 前清空旧图，全局 assets/charts 只反映最新一期；新增图表类型须同时在 make_charts.py 注册表与 sync_to_github.py 的 `CHART_LABELS`/`chart_label` 注册中文标题。当天无对应数据就别在 data.json 放该 key，不要硬凑。
8. **机构核实**：arXiv abs 页不列单位，WebFetch HTML 首页逐字取作者单位；正文 Table caption 与数值比摘要更适合核对细节数字。
9. **孤儿图表**：gh_push 不删远端文件；每次 push 后检查远端 `assets/charts/`，把本地已清理的旧图用 `gh api -X DELETE` 带 sha 删除（12-19 的 05、12-20 的 06 都出现过）。
