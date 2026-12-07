# A303656 · Wave 4 攻坚包

2026-12-07。这个包把 Wave 4 以及之后几十轮 Web Pro 攻坚的方向、目标、流程、prompt 模板和 Codex 任务整理在一起，dots 拿到后可以直接按它开工。

- **Samsen：** 先读 [`00_STRATEGY.zh.md`](00_STRATEGY.zh.md)，十分钟能读完。
- **dots：** 按下面的"开工步骤"做，细则在 `04`–`06`。

**A303656 仍为 UNRESOLVED。** 这个包里没有新定理，只有方向、规则和工具。

## 文件地图

| 文件 | 读者 | 内容 |
|---|---|---|
| `00_STRATEGY.zh.md` | Samsen、dots | 总体方向：核心难点、主线和副线、阶段与决策点、风险、你需要做的事 |
| `01_PROBLEM_DOSSIER.md` | 每个会话 | 问题档案：(N) 的精确陈述、已知结果及其状态、规划数值、文献锚点、禁区、固定来源 |
| `02_TARGETS.md`、`targets.json` | 全部 | 固定目标清单（20 个 ID）。只有推进这些目标的产出才计入 |
| `03_LANES.md` | dots、会话 | 六条线的子任务菜单、交付物、kill 规则 |
| `04_ROUND_PROTOCOL.md` | dots | 一轮的完整流程：槽位分配、prompt 拼装、会话规则、核验、referee、frontier note、日志、升级条件 |
| `05_GATES_AND_KILL.md` | dots、Samsen | G0–G4 的判据，lane kill 规则，全局停止条件 |
| `06_ROUND_01_AND_EARLY_PLAN.md` | dots | 第 0 轮、第 1 轮的具体分派（含可直接粘贴的 TASK 文本），以及 R2–R6 的默认计划 |
| `prompts/` | dots | 共同规则 P00、五条线的模板、REFEREE、REDTEAM、SYNTHESIS_GATE |
| `codex/` | Codex | 共同规则，以及 X00（工具箱）、X01（trace 普查）、X02（distortion 模拟器）、X03（结构化搜索）、X04（三个未决实例）、X05（轮质量与头部数据）、X06（每轮整合） |
| `schema/` | Codex | RESULT CARD 的 JSON schema 和一个示例 |
| `tools/` | Codex | `fibrekit.py`（参考定义）、`test_fibrekit.py`（15 项回归测试，全部通过）、`validate_card.py`、`render_targets.py` |
| `frontier/` | 会话 | 五条线的初始 frontier note（会话唯一能看到的"记忆"） |
| `data/round_mass/` | 参考 | 规划数值的脚本和输出（启发式，不是证明） |

## 开工步骤（dots）

1. 等 overnight archive merge 跑完。从最新的 `main` 开 `wave4/integration`。
2. 把整个包原样提交到 `analysis/wave4/_seed/`，校验 `SHA256SUMS`。
3. 复制工作副本：
   - `targets.json`、`02_TARGETS.md` 放到 `analysis/wave4/`；
   - `frontier/*.md` 改名为 `A.md`、`B.md`、`C.md`、`L.md`、`E.md`，放到 `analysis/wave4/frontier/`；
   - `tools/` 放到 `analysis/wave4/tools/`，`schema/` 放到 `analysis/wave4/schema/`；
   - 新建空的 `ROUND_LOG.md` 和 `DIGEST.md`。
4. 启动 Codex 的 X00（第 1 部分）和 X06，然后跑 G0。
5. G0 通过后，按 `06` 开第 1 轮：4 个 Web Pro 槽位，外加排队的第 5 个；Codex 同时跑 X01、X02、X04、X05。
6. 之后每一轮都按 `04_ROUND_PROTOCOL.md` 执行。到 R6 结束跑 G1。

## 硬约束

- 不碰 `main`、`STATUS.md`、`README.md`、`docs/`、`.github/`、`scripts/`。
- commit 只用 GitHub noreply 身份。不 force-push。
- 不做冻结路线：ppm、用测度预算抬阈值、点态平均、搜 joint-Wieferich 素数、旧的 GAP24/D13/H91/PELL_JR/CLASS8_Q4/RANK7 线。
- 下列情况必须停下等 Samsen：
  - 声称拿到 S 级结果（N-FULL、Y-STRONG、Y-WEAK）；
  - 声称推翻已冻结的结果；
  - 要修改目标陈述；
  - 计算量超出预算；
  - G3、G4 的决定，以及任何 STOP 或 PUSH 决定。

## 校验

```
sha256sum -c SHA256SUMS
python3 -I tools/test_fibrekit.py          # ALL PASS（约 1.5 分钟）
python3 -I tools/validate_card.py schema/example_card.json targets.json   # VALID
```
