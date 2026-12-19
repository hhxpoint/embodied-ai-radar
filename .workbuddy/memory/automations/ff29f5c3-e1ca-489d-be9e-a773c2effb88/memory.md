# 具身智能前沿雷达 · 自动化执行记忆

> 仅记高层执行摘要与跨次复用要点，不放全文。完整规范见仓库 PLAYBOOK.md。

## 2026-12-18（首次带记忆运行）

- 产出：`notes/2026-12-18-action-representation-lever.md`（D01，10247 字），主线「动作表征是被低估的杠杆」，四篇论文（arXiv:2612.22208 / 2612.18079 / 2612.18449 / 2612.17870）从条件/监督/目标/指标四层佐证，核心判断是「代理指标与真实能力系统性背离」。
- 图：4 张 arXiv 原图 + 5 张自绘图表（新增第 5 类「指标背离图」），全部本地归档并入库。
- 入库：git push 到 443 被重置，按手册直接跑 `python gh_push.py` 兜底成功（59 文件，0 失败）；gh api 回读全部通过。
- 沉淀进 PLAYBOOK：3 条经验（Python310 解释器 / manifest 图注编号陷阱 / 图表按日归档）、1 条进化日志、第四节之四新增两条画法与归档规范。

### 下次运行必读要点

1. **解释器**：默认 python 3.13 无 matplotlib；跑 `make_charts.py` 必须用 `C:/Users/卒星轩/AppData/Local/Programs/Python/Python310/python.exe`。`fetch_paper_figs.py` / `sync_to_github.py` 用默认 python 即可。
2. **归档**：生成图表后跑 `python <Python310> make_charts.py --archive <今日slug>`，笔记插图一律用自己目录 `assets/charts/` 的快照，勿用全局路径。
3. **图注编号**：figs_manifest.json 的 `figN` 是抓取序号，以 caption_en 内「Figure N」为原文编号，且开图肉眼核对。
4. **去重**：已收录清单现含 12-17（Agentic Robotics/Harness, D03）与 12-18（动作表征, D01）；7 天内勿让这两主题再做主角。
5. **push**：git push 大概率失败，不要重试，直接 `python gh_push.py`。
