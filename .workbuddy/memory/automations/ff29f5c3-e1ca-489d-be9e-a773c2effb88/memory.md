# 具身智能前沿雷达 · 自动化执行记忆

> 仅记高层执行摘要与跨次复用要点，不放全文。完整规范见仓库 PLAYBOOK.md。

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
4. **去重**：已收录清单现含 12-17（Agentic Robotics/Harness, D03）、12-18（动作表征, D01）、12-19（视觉先验接口层, D02）；7 天内勿让这三主题再做主角。
5. **push**：git push 大概率失败（可能是 443 重置，也可能是 fetch first 远端领先），不要重试，直接 `python gh_push.py`（约 8 分钟）。注意 gh_push 不删远端孤儿文件，本地清理掉的旧图表仍留远端，需手动 `gh api -X DELETE .../contents/<path> -f sha=<sha>`。
6. **大文件同步**：PLAYBOOK.md 的 base64 超过命令行长度限制（Argument list too long），必须用 Python 构造 JSON 经 `--input -` 管道传给 `gh api -X PUT`，勿用 `-f content=`。
7. **图表清理**：make_charts.py 已在 main() 与 --archive 前清空旧图，全局 assets/charts 只反映最新一期；本期新增第 6 类 interface_ladder（接口层消融阶梯图）。
