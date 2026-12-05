# K01-B11 账本 Pass 1

从固定的 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）提取 B11。`rows.jsonl` 保留 seed 字段，按 PR 编号记录全部 59 条，含 124 条原文证据。20 个 PR 的证据需要查阅固定 `head_sha` 下的文件。Validator 检查了行覆盖、seed 字段和引文。历史验证命令作为原文记录，数学证明和计算回执依据各 PR 的材料分类。

| 字段 | 计数 |
|---|---|
| `status` | `SUPPORTING` 52，`SPINE_CANDIDATE` 6，`INFRA` 1，`SUPERSEDED` 0，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0 |
| `claim_type` | `PROVED` 54，`FINITE` 4，`NONE` 1，`CONDITIONAL` 0，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0 |
| `polarity` | `POSITIVE` 50，`NEGATIVE` 7，`NEUTRAL` 2 |
| `route` | `TRANSFER_DENSITY` 42，`CLASS8_Q4` 12，`D13` 4，`META` 1 |
| `verification` | `SELF_CHECK` 57，`INDEPENDENT_REPLAY` 2 |

## `SPINE_CANDIDATE`

- #2704 在 B11 最早的 whole-window 起点 `X >= 2^79000000` 上给出批内最紧的 physical ceiling `53.4068352042085318%`，并落实同一 mod-8 phase 的 rounding cross term。
- #2748 给出 ordinary second moment 的正且收敛的 leading-constant series，供 directed interval 和周期加权分析使用。
- #2784 的 joint fixed-pair 定理提供 odd squarefree 模数的 residue shares，支撑 #2788 和 #2790。
- #2790 的完整 mod-60 fixed-pair 系数支撑 #2792 的聚合和 #2813 的 mod-120 细化。
- #2792 给出 60 个 joint residue moment limits 及其 directed caps，作为后续 support 优化的输入。
- #2885 在固定 class-8 ledger 中给出 B11 最早的 `>86.8%` uniform onset `X >= 2^1402086`，并复核相邻整数 bit threshold。

## 交给 K03 的跨批替代线索

- #2698 may supersede #2694 — 限于同起点的数值 cap。#2698 保留 #2694 的 coupled ledger 作为输入。
- #2819 may supersede #2817 — 限于 `10 mod 60` 的旧 support increment。原 signed mixed-label 结果仍作比较输入。

## `route_proposal`

无。Q4 的 signed stripe 和 class-8 support 都归入 `CLASS8_Q4`，D=13 的固定窗口归入 `D13`，Wave 364 索引归入 `META`。

## 分类边界与已知缺口

| PR | 记录依据和范围 |
|---|---|
| #2565、#2571、#2579、#2584 | 有限 sieve 与 rational scaler 支撑对连续实数半直线的定理，故记 `PROVED`。同起点的新 cap 沿用前序 cofactor 或 occupancy 论证，保留依赖。#2584 在更早起点与旧起点分别给出一对 cap。 |
| #2591、#2597、#2606、#2609、#2614、#2623、#2625、#2631、#2634、#2637 | 同时保留起点和 cap。#2591 证实相邻 gate 的原 full-period guard 失败。#2606 的 AP guard 限制该证书，#2609 修改该 guard，#2614 沿用 #2609 的 transfer 并降低 cap。其他更早起点仍与较晚较紧的 cap 并存。 |
| #2643、#2650 | seed 的 `main_doc` 指向沿用的 `BOUNDARY.md`。从 `TRACE-CORRELATION.md` 和 `NONZERO-MASK.md` 核对本次新增结论。squarefree-private 零模与特定非零频带均有解析估计，较高模和完整 near sum 仍未解决。原样保留 seed 字段。 |
| #2653、#2658、#2664、#2672、#2676、#2690、#2698、#2704 | 每个 earlier-onset 结果保留原整数分母和其适用 cap。#2676、#2690、#2698、#2704 在同一起点提供逐步改进并沿用原 transfer 或 rank inputs。#2698 提供 replay script 和回执，核对的材料未给出可逐字录入的调用命令，故 `verify_cmd` 留空。 |
| #2683、#2689 | `CLASS8_Q4` 下的原 signed stripe 结果。#2683 有 split-cube obstruction 和分情形上界，主结论按正向扩展记录。#2689 沿用其 valuation reduction，处理单个增长的 private prime power。两篇的 exact controls 与解析结论适用域分别记录。 |
| #2713、#2716 | #2713 给出 uniform-law shortcut 的反例及 mod-3 投影符号与量级，physical variance 比较包含权重的正质量条件，`w=1` 满足该条件。#2716 的坐标分解成立，完整 orthogonal residual 尚未计价。 |
| #2724、#2732、#2748 | 分别给出 distinct-shift 下界、消除 loglog 损失的量级估计，以及有 published input 的精确渐近常数。#2748 的 `DETERMINANT.md` 是特定 fixed-gap 的附带检查，主结论见 `MOMENT.md`。这些结论未确定自然密度。 |
| #2725、#2741、#2779 | #2725 和 #2741 分别支付一个 anchor residual 和一个 predictor cylinder，其余项仍待估计。#2779 在现有绝对账目下有正 deficit，即使 disjoint allowance 置零；主分类保留该负向限制和 threshold identity。 |
| #2754、#2756、#2759、#2760 | #2754 的 barrier 适用于 fixed periodic scalar reweighting，小扰动的极限符号未定。其余三篇使用 classwise estimator；#2760 的两个 odd moment 区间仍允许真值相等。 |
| #2757、#2766、#2771、#2787 | `FINITE` 排除固定 D=13 候选窗。#2757 覆盖 74 个 j=12 窗，其中 69 个新闭合，其他 phase 尚有 759 个继承区间。#2766 排除 4 个 j=11 窗，#2771 新排除其余 61 个非 s=1 窗，两个 s=1 signs 尚开。#2787 有 8 个 j=10 实际排除和 4 个参考 clips，参考 clips 单独计。 |
| #2776、#2778、#2784、#2788、#2790、#2792 | individual coefficient 与 aggregate moment 分列。#2778 给六个极限及区间，未给新 support percentage。#2788 的窄区间对应 relaxation optimum。#2788、#2790、#2792 的 digest 开头是继承输入，新增定理均从各自 `PROOF.md` 取证。 |
| #2813、#2819 | 分别细化 `2 mod 60` 和 `10 mod 60`。#2813 改进相对 third-moment bound，absolute optimizer thresholds 仍未达。#2819 用一组 directed signed tails 证实新 contrast，support liminf 仍为渐近保证。 |
| #2863、#2866、#2870、#2872、#2877、#2878、#2881、#2885 | 数字均以 `8 mod 60` 类内整数为分母。#2863 proof 陈述 `86.8%`，回执给出 `0.86825158351209355` 的 directed lower endpoint，两段适用域之间有空档。随后逐块支付。#2881 分别记录 q=22 单块与 uniform cap。#2885 的相邻 bit fail/pass 只界定固定 ledger。 |
| #2882 | 索引和有界 arithmetic audit 归为 `INFRA`。它独立重算 #2872 的 repeat 和 #2877 的 phase ledger，并重放两份 producer receipts。继承的解析输入保留，早期 archive-layout CI 仍未解决。 |

=== TASK CARD ===
Task: K01-B11 ledger pass 1
Result (one sentence): 完成 B11 全部 59 条分类及 124 条可核查的原文证据。
Exact scope (which PRs or files, how many): 冻结 `batches.json` 中 B11 的全部 59 个 PR（#2565 至 #2885，按清单）；`analysis/consolidation/K01-B11/` 内 4 个文件。
Validator result (errors / warnings): 0 errors / 0 warnings（`--strict`）。
Mismatches / failures / UNKNOWN items: 缺行 0，`UNKNOWN` 0；历史范围限制、digest 主文档偏差和 #2698 缺少原文调用命令见上表。
How to verify (one command): `python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B11 --repo . --strict analysis/consolidation/K01-B11/rows.jsonl`（所需 Git refs 见 `REPLAY.md`）。
Out-of-scope leads (at most 3 lines): K03 可核对 #2694 的同起点 cap 和 #2817 的单类 increment 替代范围。
=== END CARD ===
