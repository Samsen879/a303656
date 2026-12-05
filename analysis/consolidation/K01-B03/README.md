# K01-B03 · Lean 形式化账本（第一轮）

依据冻结标签 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）的 B03 清单逐项归类。冻结清单有 93 个 PR，`rows.jsonl` 按原顺序收录 93 行，PR 编号从 #2239 到 #2950，编号不连续。每行保留原 seed 字段，并记录原文证据与已披露的验证边界。验证使用冻结版 validator 的 `--strict` 模式，结果为 0 errors、0 warnings。

## 状态、类型和方向

| 字段 | 计数 |
|---|---|
| `status` | `SUPPORTING` 93 |
| `claim_type` | `PROVED` 56，`FINITE` 22，`CONDITIONAL` 15 |
| `polarity` | `NEUTRAL` 46，`POSITIVE` 45，`NEGATIVE` 2 |
| `route` | `LEAN` 93 |

`SELF_CHECK` 表示 PR 自带可检查的 Lean 或 Python 证书。原 PR 内的独立冷跑记录也按此口径登记。本次执行的是账本 validator。历史数学脚本和 Lean 包的重跑结果均来自所引的 PR 原文。

## Spine candidates

本批为 0。#2397 覆盖两个固定 stock diagram。#2632 验证 H91 的有理数偏移判据，整数偏移提升仍是独立步骤。#2868 组合原始 sign-1 收据和两道 late gate，仍依赖原候选、终端和收据的连接前提。#2921 补全六个固定 stock block 的 inherited floor，应用到候选仍需实际 stock membership。四项均归入 `SUPPORTING`，理由同时记录在各行。

## 跨批疑似替代

未发现足以交给 K03 的跨批替代。#2254 沿用 #2247 的 valuation 法则并补齐字面输入，#2908 沿用 #2902 的 block-35 证明，#2921 沿用 #2915 已完成的三条 Lean lane。这些关系登记为证明依赖。

## Route proposals 和难判条目

`route_proposal` 为 0。以下条目列出主要边界，完整理由见各行 `notes`，已明确的证明缺口另列在 `defects`。

- **固定 D1/D13 与混合验证**。#2239 证明固定 incidence kernel，原整数重建由 Python 完成。#2243 仍需 valuation 法则、正性和残数。#2247 补齐法则与素性后仍需正性和残数。#2286 检查一个固定五行 anchor。#2389 由 Lean 验证代数约化和高度尾部，Python 枚举两格。#2395 的 CRT 数值和字面输入由 Python 检查。#2397 的覆盖限于两个固定图。
- **H91 和有限评分**。#2619 的有理 conic 映射与拒绝法则经过 kernel 检查，封闭大控制用 `native_decide` 并另有精确 Python 重放。#2632 的完整 iff 限于有理数偏移。#2718 检查固定 native 模型的 14 格，树重组为通用定理。#2801 要保留完整 parity modulus，缩小模数会收进假根。#2830 证明固定有理数目标的最优值，tail 因子和 kernel 出处仍是输入。
- **收据与排除**。#2848 的 cover bridge 依赖候选归类和局部因子见证。#2859 依赖真实整窗 unit report，归档 prefix 用来测试拒绝。#2862 检查全部 16,001 条原始收据和模积，排除结论仍有外部前提。#2864 只解除 mod-19 gate 前提。#2867 再解除 mod-17 gate 前提，仍需 stock 条件。#2868 将两道 gate 接到完整收据，候选分配、终端捕获和收据因子的连接仍由外部提供。
- **原始表示与曲线证书**。#2871 从给定 signed corners 和 complementary split 推出方程见证。#2874 记载的 f[28] 素性仍是前提。#2879 验证仿射 trace 的模约化。#2883 将曲线群实现与 Hasse 上界分列为两个未形式化前提。
- **路由与 prime floor**。#2888 由给定 stock 和 prime floor 构造 route。#2893 解除六个固定 block 的 order-residue 前提。#2902 从 inherited floor 验证 block 35 的更高 floor。#2908 将该结论扩至六块，仍保留 inherited floor 前提。#2915 的六条 lane 都有精确 Python 重放，其中只有三条在该 PR 内完成 Lean 验证。#2921 补齐另三条。
- **Complementary sector 和局部 gate**。#2926 的等价式依赖实际 signed row、原始 cut 和精确 quotient。#2930 以 sector、phase、必需因子和 cut 重建 row。#2935 的 gcd 恒等式依赖固定互素 stock 分解。#2945 的非单位 mark 在局部仍可行。#2950 的第二位筛选有局部正反控制，两处地址均缺少对实际 `N` 的整除性。

## TASK CARD

```text
=== TASK CARD ===
Task: K01-B03
Result (one sentence): 从冻结清单完成 B03 的 93 行 Lean 形式化分类和证据校验。
Exact scope (which PRs or files, how many): B03 全部 93 个 PR（#2239 至 #2950，非连续），仅 analysis/consolidation/K01-B03/ 下四个文件。
Validator result (errors / warnings): 0 / 0（--strict）。
Mismatches / failures / UNKNOWN items: 无缺行、validator 差异或 UNKNOWN。15 行 CONDITIONAL 和其他验证边界见 rows.jsonl。
How to verify (one command): sed -n '/^```sh$/,/^```$/p' analysis/consolidation/K01-B03/REPLAY.md | sed '1d;$d' | bash
Out-of-scope leads (at most 3 lines): #2883 的曲线群实现与 Hasse 上界仍是明确的外部前提。
=== END CARD ===
```
