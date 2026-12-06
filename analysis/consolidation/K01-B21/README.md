# K01-B21 · D13 第一轮 ledger

按冻结的 `batches.json` 顺序归档了 B21 的 126 个 PR，编号从 #3238 至 #3716。冻结 seed 为 `0edeb6280e93a646435948b27e6ac60c786fc49a`，工作基点为 `consolidation/integration` 的 `dd57e94981c92b1632c885b5440f265585960184`。`rows.jsonl` 保留全部 seed 字段，含 282 条带路径和行号的引文。对 PR 自报的 checker、复验、Lean 和证书范围按原文记载。本次执行的是 ledger 校验与引文核对。

## 精确计数

| 字段 | 计数 |
| --- | --- |
| `status` | `SUPPORTING` 120，`SUPERSEDED` 4，`SPINE_CANDIDATE` 2，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0，`INFRA` 0 |
| `claim_type` | `PROVED` 58，`CONDITIONAL` 28，`FINITE` 40，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0，`NONE` 0 |
| `polarity` | `POSITIVE` 117，`NEGATIVE` 2，`NEUTRAL` 7 |
| `route` | `D13` 126 |
| `verification` | `SELF_CHECK` 126 |

## SPINE_CANDIDATE

- #3285 完整覆盖真 reduced owner-33 stock 的素因子候选 progression，确立 `800000008705` 下界。#3287 和 #3295 跨 chart 使用此下界。
- #3570 证明两个原 zero-phase slots 的给定范数存在且唯一提升判据。#3578、#3583、#3587 及其后的 stock 证书使用该判据固定原问题入口。

## 替代关系与跨批线索

本批 #3255、#3271、#3275、#3280 的 owner-33 配对排除被 #3285 明确覆盖，四条均已标为 `SUPERSEDED`。这些 PR 的局部提取方法和对照仍有记录。

- #3285 may supersede #3268

#3285 原文点名 #3268 的同一 stock 配对排除。跨批线索依据 B21 的引文，范围限于该排除结论。

## route_proposal

无。`D13` 涵盖本批固定 receiver、原 phase、签名 stock、Gaussian 及同步 elliptic/Jacobian 谱系。#3445、#3458、#3465、#3467、#3471、#3474、#3477 的 checker 都有明确 D13 原生算例，按其证据目标落在 D13。

## 难分类、范围边界与证据问题

- #3238、#3242、#3248、#3261 给出局部 character、CRT 或 gap 约束；分别按主要证明或有限 catalog 分类。通过投影的控制项没有真 stock 资格。
- #3239、#3245、#3249、#3252、#3266、#3276、#3281、#3287、#3293 的 j=9 排除保留原 witness-to-quotient、allocation 与对应 floors/orders。#3259 与 #3270 证明 projection/lift 规则，相关行仍开放。#3293 的单行排除独立于 owner-33 floor，起始总数继承 #3287。
- #3240 的 digest 无 main document。按冻结 head 核对原分解的文本与回放。其 exact split 针对 literal axes，broader witness-to-axis 入口仍开放。#3254 的 `u≤2^48` 是固定低-t cell 的有限排除。
- #3285 的 stock floor 本身无需旧 floor，标 `FINITE`。它对 chart 的推论保留各自入口。#3295、#3296、#3300 保留继承的 source-to-quotient 前提。#3303、#3307、#3311、#3314 区分 typed projection、已执行的 product 和计划中的 tile。
- #3318、#3323 的 complete order traversal 排除指定 key。#3329 的主结论是 multiplicity-safe selector；两项 native 删除与它的通用证明有不同量词。#3338、#3342、#3345 的大数是 clipped projection 的地址数。
- #3334 的正文开头证明 `[7+60k]P` 子 coset 的固定深度，对应原 physical chamber；后文明确把 mod-31 缺平方 veto 扩到 `7P+20ZP`。#3337 的 512 个代表用于完整分类一个指定的无限族，归 `PROVED`，全称 `SourceCoverage` 开放。
- #3351、#3358 区分全 key 和 state-1 pair。#3367 只把 #3358 的次要 singleton 容量从 46 降到 45，pair 排除仍有效。#3375、#3385、#3389、#3399 约束互补 stock、Kummer support 或共同根深度，相应 key 仍开放。
- #3397、#3461 的主结论限制指定 Gaussian orbit 或 fixed-source linear closure，极性为 `NEGATIVE`。#3461 的 unitary split 为存在性结论，未给 split 或全称覆盖。#3519、#3537 排除不同的受限整数耦合族，一般外部源仍开放。
- #3407、#3412、#3417、#3423 将结论限定在给定 subgroup 或其 known rational spans。#3429、#3436、#3441、#3447、#3454、#3469、#3472、#3475、#3483、#3488、#3494、#3501、#3508、#3524、#3530、#3533 的共同点或 signed-loss 条件逐行列为 `conditions`。#3533 只完成 #3530 留下的指定 19-unit 平方尾部。
- #3430、#3434、#3438、#3446、#3453、#3460、#3480、#3484、#3485、#3500 的筛除量词分别限定到给定 projection、depth、unit regime 或 phase。#3484 核验 53 个 profiles 与原 receipts 的覆盖；#3489、#3504 证明 reflection geometry，#3504 减少 fringe 而 #3500 的 stock product 仍有效。
- #3445、#3458、#3465、#3467 是有限 native audit。#3471、#3474、#3477 还给出通用代数推导。独立实现同在本 PR 中，或只覆盖别的 PR 的部分 tile，因此 `verification` 保持 `SELF_CHECK`。#3477 的两项操作计数使用不同计费模型。
- #3456、#3468、#3522、#3528、#3542 将合并 phase cutoff、各段证书与不同 coset 的结论分别记载。后续界仍使用先前证书链。#3456、#3468、#3542 的精确 archive 输入由原 PR 的 pins 给出。#3548 的必要奇分量障碍已证明，是否存在 proper global odd image 仍未决。
- #3550、#3570、#3578、#3583、#3587 区分局部平方、给定范数的唯一提升、候选范数上界与真 stock tuple 上界。两个 zero-phase slots 仍开放，#3587 的较小上界使用另一个计数坐标。
- #3592、#3598、#3601、#3606、#3611、#3615、#3621、#3625、#3627 区分放宽的 character/address、实际 stock assignment 与区间 hull。#3621 的主要结果是两个有限 chart 的排除；#3625、#3627 另给可组合的通用结构。
- #3633、#3637、#3642 的有限 inventory 结果保留实际 receiver、方向及两条 endpoint。#3649、#3652、#3657、#3662、#3669、#3675、#3679、#3685 的局部或唯一性结论仍需各自的 literal stock 和 fixed-energy 约束。#3675 的错序 norm 对照通过 shared residue，却不满足两条 typed congruences。
- #3690 的 CRT 数目对应地址；#3695 的 ledger 完整性限于两个 donor 及所列 stock。#3699、#3702、#3706、#3710、#3716 的结论分别限于给定 address、fiber、bands 或 donor family。各条的 own-energy 控制与 fixed-U 判定分别保留。

=== TASK CARD ===
Task: K01-B21
Result (one sentence): B21 的 126 个 D13 PR 已完成 pass 1 分类，其中 2 个 SPINE_CANDIDATE、4 个 SUPERSEDED。
Exact scope (which PRs or files, how many): 冻结 batches.json 中 B21 的全部 126 个 PR（#3238 至 #3716）；本任务目录内 4 个文件。
Validator result (errors / warnings): 0 / 0（strict）。
Mismatches / failures / UNKNOWN items: 0 / 0 / 0；#3240 和 #3334 使用冻结 head 的额外原文，REPLAY.md 给出取证命令。
How to verify (one command): ````sed -n '/^```sh$/,/^```$/{ /^```/d; p; }' analysis/consolidation/K01-B21/REPLAY.md | bash````
Out-of-scope leads (at most 3 lines): #3285 may supersede #3268（同一 reduced owner-33 stock 的配对排除）。
=== END CARD ===
