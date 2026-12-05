# K01-B12 Ledger pass 1

按冻结种子 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）的 `batches.json`，以 PR 编号顺序分类 **B12 全部 55 个 PR**。每条记录保留原 seed 字段，并引用冻结 digest 中的逐字证据。Strict validator 通过，0 errors、0 warnings。

## 计数

| 字段 | 分类计数 |
| --- | --- |
| `status` | `SPINE_CANDIDATE` 4、`SUPPORTING` 38、`SUPERSEDED` 3、`DUPLICATE` 0、`DRIFT` 0、`ABANDONED` 0、`INFRA` 10 |
| `claim_type` | `PROVED` 42、`CONDITIONAL` 0、`FINITE` 3、`OBSERVATIONAL` 0、`HEURISTIC` 0、`UNKNOWN` 0、`NONE` 10 |
| `polarity` | `POSITIVE` 41、`NEGATIVE` 4、`NEUTRAL` 10 |

## SPINE_CANDIDATE

- **#3286** 提供可复用的 native shared head，供 #3291、#3294、#3298 和 #3457 的实际窗口证明使用。
- **#3457** 在完整 point B 冷回放和新增端点证明的支持下，同时改善 #3402 的全局窗口 onset 和 cap。
- **#3540** 通过 shared Parseval 预算和 mod-8 联合算子同时改善早窗 A-sharp 的 onset 和 cap，保留 point B 对应的更紧约束。
- **#3661** 给出 native Gap-24 principal Gram 的下界，排除了在合并物理端点、径向分支和 Fourier 正负项之后逐项取绝对值的估计路线。

## 跨批待复核的替代关系

- #3106 may supersede #3102。新 graded-affine proof 在同一个 denominator family 上把 start-mean cutoff 从 `GX^(229/256)` 缩短到 `GX^(17/20)`，signed mean 界相同。交 K03 确认 #3102 是否仍提供独立结论。

批内记录三组替代关系。#3268 扩大 #3264 的 D13 finite 排除范围，#3457 改善 #3402 的两个 point B 坐标，#3540 改善 #3523 的两个 A-sharp 坐标。

## Route proposals

0 项。55 条均可归入现有 taxonomy。

## 分类边界与源材料问题

- **#2889、#2904、#2934、#2940、#2944、#2948、#2958、#2963、#3119、#3283** 的主要交付物是独立 audit 或 index，列为 `META/INFRA`。其中 #3283 的 s=77 transfer 仍是未证明目标。#2889 和 #2904 有复算记录，公开 head 未附独立 checker 命令。
- **#2890–#2962 的 Class 8 证明链**以原始两种整数切窗和类内支撑为对象。#2927、#2933、#2938 和 #2941 的不同 support floor 各有适用 onset。#2952 的 B=24976 仅未通过 coarse dyadic ledger，#2955 分别证明 weighted comparison 和直接 support 的 onset，#2962 继续依赖 #2955 的 comparison。
- **#2927** 用精确 native control 否定此前的单余项 per-phase 估计，并给出 parity-coupled width 修正。**#2938** 的旧 README source pin 已在冻结 head 修正，#2944 核对了更正及 proof bytes。
- **#2947、#3264、#3268** 的排除结论各有完整 finite 域和 checker。#2947 的 GitHub head 提供 source，冷回放另需已固定的原始归档。#3268 的其他 gap、不同 cofactors 和整条 signed key 仍开放。
- **#2992、#2995、#3000、#3014、#3080、#3086、#3106、#3113、#3325、#3691、#3694、#3701** 证明的是明确限定的频段、denominator family、start mean、second moment 或 residue family。#3113 的 signed middle-band cancellation 仍开放。#3694 的 `PROVED` 对应用 moment 论证的 coloring 存在性，其有限 fixture 只验证抽样和指数条件。
- **#3092、#3319、#3661、#3698** 归为 `NEGATIVE`，分别针对 rowwise cancellation、绝对 centred fibre majorant、entrywise-absolute Gram 和 shared-prime 零频替换。#3319 也给出了 `POSITIVE` 的三 anchor 化简，#3698 也给出了精确 Gram identity。这些负向结论限于各自的估计方法。
- **#3286、#3291、#3294、#3298** 虽位于 index 系列，分别给出新的全局 every-real-window cap。#3294 的 s=56 是继承证明的 tail guard 首次失效，s=57–72 的 cap 在 #3298 才给出。
- **#3402、#3457、#3523、#3540** 的结论覆盖原始 `(X,2X]` 半线，按 `floor(2X)-floor(X)` 计算分母。#3457 重新构建的是 point B，point C 来自 sealed-vector reprice。#3540 的冷回放覆盖 27 个标准库阶段，完整 physical head 穷举仍是固定输入。
- **#3517** 的材料采用独立 audit 体例，并推导了 bounded band 的连续谱上界，归为 `GAP24/PROVED`。离散谱仍开放。
- **#3520** 的固定 K eventual periodicity 有一般证明，空 eventual residue union 的 replay 限于 generic K=2。Q4 failure certificate 决定该条 route。
- **#3561、#3562** 分别使用平方自由 parity invariant 和完整 modular cycles 证明切片和奇数 `b` 的结论。剩余偶数 `b` 的同余条件属于必要条件。

```text
=== TASK CARD ===
Task: K01-B12
Result (one sentence): 完成冻结 B12 的 ledger pass 1，逐条记录声明、证据、依赖项及适用范围。
Exact scope (which PRs or files, how many): 冻结 batches.json 的 B12，#2889 至 #3701 范围内的指定 55 个 PR；任务目录 4 个文件。
Validator result (errors / warnings): 0 / 0（--strict，55 rows）
Mismatches / failures / UNKNOWN items: 缺行 0；UNKNOWN 0；schema/validator 冲突 0。#2927 的旧估计失效和 #2938 的已修正 source pin 已登记。
How to verify (one command): PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B12 --repo . --strict analysis/consolidation/K01-B12/rows.jsonl
Out-of-scope leads (at most 3 lines): K03 确认 #3106 may supersede #3102。
=== END CARD ===
```
