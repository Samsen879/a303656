# K01-B04 · Ledger pass 1

按冻结清单的 PR 顺序逐条审核了 B04 的 92 个 PR，从 #2960 到 #3715。种子取自 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`），工作分支从 `consolidation/integration` 的 `73778f38e0568e0f5ba12c70f7069360b41b8ee0` 建立。所有条目的主交付都是 Lean formalization，因此 `route` 均为 `LEAN`。D13、H91、Pell 等数学范围记在各条的 `subroute` 和 `notes`。

`rows.jsonl` 保留了全部 seed 字段。证据逐句取自冻结 digest 的编号原文或 PR body。另在固定 `head_sha` 阅读了需要厘清的 proof boundary、原始收据说明和 replay 命令。`SELF_CHECK` 指每个 PR 自带的 Lean 或有限 checker。逐条校验了 ledger 和引文，历史 replay 命令作为数据记录。

## 精确计数

| 字段 | 值 | 数量 |
| --- | --- | ---: |
| status | SUPPORTING | 89 |
| status | SPINE_CANDIDATE | 3 |
| claim_type | PROVED | 54 |
| claim_type | CONDITIONAL | 24 |
| claim_type | FINITE | 14 |
| polarity | POSITIVE | 62 |
| polarity | NEUTRAL | 27 |
| polarity | NEGATIVE | 3 |

其余枚举值均为 0。缺项、重复行和 `UNKNOWN` 均为 0。冻结 validator 在 `--strict` 下返回 0 errors、0 warnings。

## SPINE_CANDIDATE

- #3599 完整证明严格 split-label square condition 的恰好三个指数对与有符号根，给出 #3617 和 #3622 所需的完整 label 集。
- #3622 将任意惰性素数的奇数精确赋值转化为两平方和障碍，并在同一 full-return refinement 上排除全部严格 split residuals。
- #3678 给出所有原生 (y_m)（(m ge 2)）的精确 Pell full-matrix return order，后续 #3688 的原生 lcm 组合用到这一公式。

## K03 跨批待核对关系

- #3580 may supersede #3558，仅限 #3580 明示替换的实数 normalization 论证。
- #3599 may supersede #3560，仅限严格 split-label square condition 的低指数分类；#3584 的 residual reductions 仍被复用。
- #3673 may supersede #3660，仅限修正后的 native scalar panel；generic order-box compiler 仍用于 #3673 的 Lean transfer。

这些是候选关系。当前 B04 的 ledger 中没有跨批 supersession 边。

## route_proposal

无。每条都能归入已有的 `LEAN` route。

## 容易混淆的判断与限制

- #2960 的全深度局部等价不推出整数见证。#2964 需要真实剪裁收据与覆盖。#2969 证明 retiling 和分母判定，求值器正确性仍在外部。#2975 只核对 block 31 的有限收据与单位 gcd，属 `FINITE/NEUTRAL`。#2979 的插值显式依赖正确的采样值及逆元。
- #2993 只给候选的必要 lane 投影。#2997 的排除依赖真实乘积且每条 lane 仍有 gap。#3002、#3005、#3009 登记有限数值快照。#3012 只证明完备覆盖的充分条件。#3019 核对 block 33 全覆盖，但排除仍依赖 GMP 乘积真实性、原始分配和 cofactor floor。#3040 的跨键 transfer 同样有来源和乘积前提。
- #3045、#3051、#3077、#3083 的通用结论是 join 与 count 的正确性，原生样例用于验证。#3055、#3060、#3064 分别使用 unit、depth one 和 valuation two 的原始假设。#3067 的 native 分配与 stock 证书仍是输入。
- #3090、#3116、#3125、#3130 证明通用计数或边界公式。#3096 的原生 orbit correspondence 仍是前提。#3104、#3108 的奇偶计数分别依赖校准和原生根表来源。#3135 的 endpoint 修正依赖真实阈值和 veto。
- #3139 的原生账本只覆盖历史 38→6 后缀。#3143 核对 38→4 的结构并保留真实排除前提。#3147 与 #3152 是精确的有限 frontier 和底表复原。#3159 完成 74 键结构终止，数学结论仍依赖 `SourceCoverage` 与逐键可靠排除。#3235 只排除所述 inventory 中的 14 个 p3-only 行。
- #3316 的 native interval transfer 与 #3320 的通用 floor theorem 各自保留来源前提。#3324 核对固定 floor 推导与 485 行分区，属于有限复验。#3327 核验精确 key 的结构。#3336 依赖逐键排除，且 #3314 的 class-level receipt 不减少 whole-key frontier。
- #3340、#3347 给出通用 CRT 和 stock peeling 工具。#3353、#3356 只覆盖各自原生控制。#3360 的 modular flags 是必要性检验。#3364 要求真实 S-side、精确平方和除法。#3374 的非空 shortlist 只显示局部兼容。
- #3380、#3393、#3400 的数量是 projected addresses，排除保留原整数 quotient 与精确物理范围。#3388 检查 overlap join，并给出局部通过而实际 stock 失败的控制。#3406、#3413 分别比较 successor-key 与 trace 判据。#3418 的最短词证书只保障已报告结果。#3424 完成 bounded certificate 的验证，#3428 的任意长度结论固定 precision，#3433 还需全部 handoff pairs 进入安全 tail。#3440 只关闭指定四地址 tile。
- #3529 复验有限模算术，Hensel 和 field embedding 仍在原 proof。#3532、#3534 只覆盖指定原始 strata，其中 #3534 的正坐标下降被 #3622 复用。#3547 覆盖两条指定 native clocks。#3568、#3573、#3574 是有限 chart kernels，#3580 完成到原始整数方程的桥。
- #3584 的主要 unbounded 子结论已证明。其三张有限 recurrence tables 不证明从 residual 到 unit term 的推导或 Bilu–Hanrot–Voutier cutoff，已记入 `defects`。#3589 与 #3591 各证明一个严格低指数子问题，后来被 #3599 复用。
- #3604 仍需 positive return 和 fresh odd-depth prime 的存在。#3612 证明单个 split 的这两个输入。#3617 组合三个严格 split locks，archive 上的三个 hard locks 是给定结果。#3626 的六位排除只适用固定 mod-30 progression；其泛化是 finite split-list lift。
- #3631 完成的是对每个固定目标的有限决策定理。#3635、#3639 的稀疏证书还需穷尽合法菜单才可宣布整体失败。#3646 的相容性判定以提供的 certified locks 为输入。#3654 包含固定 1187 成功和 added-27 受阻的不同测试，#3663 才给出指定完整指数族。
- #3666 的 exact basis 针对固定 scalar panel。#3673 修正 finite panel，native CRT bridge 仍需要给定合格 return period。#3688 的 mod-53 障碍属于 #3676 的强制 phase；#3697 的较高 order exterior obstruction 以及较低 order 的成功是不同输入，且通用 cyclic chart 为显式前提。
- #3705 假定 normalized quotient isometry；#3709 给出 integral quadratic 模型中的充分条件；#3715 在两条原生 p=59 phase 上证明所需 isometry。一般 marked-torus identification、terminal trace 和 simultaneous locks 仍属外部前提。

## TASK CARD

```text
=== TASK CARD ===
Task: K01-B04
Result (one sentence): 完成 B04 的逐条 ledger pass 1，共 92 行，其中 3 行为 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): 冻结 batches.json 中 B04 的 92 个 PR（首项 #2960，末项 #3715）；提交任务目录的四个文件。
Validator result (errors / warnings): 0 errors / 0 warnings（--strict，92 行）。
Mismatches / failures / UNKNOWN items: 无 validator mismatch、缺项或 UNKNOWN。#3584 的全局 recurrence cutoff 仍属该 PR 的外部前提。
How to verify (one command): python3 -B analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B04 --repo . --strict analysis/consolidation/K01-B04/rows.jsonl
Out-of-scope leads (at most 3 lines): 三条跨批候选关系已记在 README 的 K03 小节。
=== END CARD ===
```
