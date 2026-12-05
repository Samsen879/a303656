# K01-B18 第一遍 ledger 分类

按冻结的 B18 清单核对了 131 个历史 PR。每个 PR 一条记录，顺序与 `_seed/seed/batches.json` 一致。主体为 H91，包括 3 个以 Lean kernel 检查为主要交付的 PR 和 5 个以独立审计为主要交付的 PR。有 10 个 PR 的引文取自冻结摘要之外，均按 `head_sha` 读取并校验。工作分支以 `consolidation/integration` 的 `5fc506820ebaef13a272f23b92ad4aecf6681f9c` 为基底，seed 为 `0edeb6280e93a646435948b27e6ac60c786fc49a`。

| 字段 | 精确计数 |
| --- | --- |
| `status` | `SUPPORTING` 123，`SPINE_CANDIDATE` 3，`INFRA` 5，`SUPERSEDED` 0，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0 |
| `claim_type` | `PROVED` 87，`FINITE` 37，`CONDITIONAL` 2，`NONE` 5，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0 |
| `polarity` | `POSITIVE` 76，`NEGATIVE` 30，`NEUTRAL` 25 |
| `route` | `H91` 123，`LEAN` 3，`META` 5 |
| `confidence` | `HIGH` 113，`MEDIUM` 18 |

冻结校验器在 `--strict` 下返回 **0 errors / 0 warnings**。复验命令及摘要外证据的固定 head 见 [REPLAY.md](REPLAY.md)。`SHA256SUMS` 覆盖任务新增的其余三个文件。

## SPINE_CANDIDATE

- **#3164** 给出原 frozen Gaussian norm 与有方向、有限高度的 scalar square test 的精确等价，并构造反向证书。#3171、#3174 和 #3177 继续使用这项归约。
- **#3333** 用 rank-one descent 和 47-adic residue disks 排除最后一个 reciprocal B square pullback，与 #3321、#3330 合起来关闭指定的非零有理乘积 reciprocal family。
- **#3350** 给出 locked clock 上有限 inert panel 的 cover criterion 与 ancestor reduction，把完整覆盖限制为必须出现真实到达的 frozen odd phase。

## 提交 K03 的跨批候选

- #2640 may supersede #2605 — 对相同 oriented 31-power 等价定理提供 Lean 证明与原对照，由 K03 核对两份交付的完整覆盖范围。
- #2656 may supersede #2616 — 对同一原 marked product class 提供 Lean 的完整互补 odd-valuation cover，由 K03 核对纸面版其余结论。

## Route proposal

无。全部 131 条可映射到现有 taxonomy。

## 难判项与问题

| PR | 定级依据 |
| --- | --- |
| #2639、#2644、#2678 | 可入账的是 Smith gcd 归约、逐 primary factor 的上界和共享 resultant cover。全块 gcd、总量与 whole-stock rank 仍开。#2644 的辅助 conic cut 未证对所有原因子必要。 |
| #2641、#2649 | #2641 明确核验 426 个 exact orders。#2649 在背景中另提 450 个，来源和覆盖范围未由 #2641 建立。#2649 自身的 coindex ≤128 筛选单独成立。 |
| #2688、#2697 | 两份证书覆盖互补的 E-order component。#2697 只有结合 #2688 才闭合该 eligible order，其发布复验是 explicit modulus 版本。 |
| #2738 | 七个已审计查询的反例复验是主结果，故为 `FINITE`。充分 guard 的一般证明记录在备注。 |
| #2887、#2892、#2895、#2898、#2900 | 极限密度属于指数矩形，横向平均有 unit-slope 条件，归档族另有已证 residue-mass 障碍。单条 slice 或物理窗口的密度不能直接沿用。 |
| #2953、#2956 | 可入账的是压缩 modulus 等式和 strict-odd certificate 的等价判据。原巨大 modulus 未展开，原 clock 的实际 emptiness 仍缺证书。 |
| #3074、#3082、#3087、#3089 | 区分 supplied weights、literal valuation parity 和 integrated comparator。加权窗口与 literal 窗口的左侧 reversal 各自成立。 |
| #3112、#3115、#3128 | 三份审计均有独立实现和额外对照。#3115 独立复核奇壳与单点，全窗深度二计数沿用 producer engine 的两个 leaf cutoff。三份审计的冻结 head 中另有真实审计报告，摘要所选主文件沿用了被审计证明。 |
| #3131、#3137 | #3137 核得次高分有五个宽度并列。#3131 的最优宽度及两档分数成立，正文只给了最大的并列代表。#3137 有新增完整并列清单，定为 `FINITE`。 |
| #3136、#3141、#3142、#3148 | gated endpoint+reads 与 unmatched dispatch+reads 是两个目标，各有全带证明和对应审计。#3142 的 unmatched 核对只覆盖当时的 shortlist。 |
| #3154、#3161 | #3154 的有限 Gaussian stock 障碍适用于每条冻结算术子序列，局限于固定库存，记为 `SUPPORTING`。#3161 的高秩结论要求 reflected support。 |
| #3205、#3212 | #3205 的原分支正构造需要给定准确 cofactor representation，记为 `CONDITIONAL`。#3212 证明一根证书的 iff，原完整 modulus 的根仍未给出。 |
| #3258、#3333 | #3258 给一般 trace-square 判据和有界分母排除，主类型随确切 iff 为 `PROVED`。#3333 用不同证明闭合所述 rational reciprocal family，仍用前序的原判据与分支归约。 |
| #3305、#3310 | #3305 中第二 twist 的 rank 为 1–3。#3310 复用其 first descent，再用 Cassels–Tate pairing 将 rank 定为 1。 |
| #3350、#3359、#3363、#3368、#3378、#3383、#3392 | 保留原 clock、held stride、actual reach 及原分母。controlled odd digits 不等于 intrinsic marks。#3392 纠正 66587 的两个不同指数读数，正文未指明早期 PR 编号。 |
| #3415、#3419、#3422、#3425 | #3415 的两子域分解从给定完整 relative norm witness 开始。#3419 给实际 hidden-factor 反例及有条件的残差判断。#3422 和 #3425 都给证书格式，完整 native modulus 的新根仍未提供。 |
| #3462、#3509、#3525 | 区分原整数、function-field pullback、固定 cubic gate。#3525 关闭 #3462 仍开的 `c=85/86` cubic gate；#3462 的其他结论继续保留。 |
| #3538、#3549 | #3538 的 pointwise 四整数等价与 #3549 的 local-degree iff 都有证明。第十项存在性仍 `UNKNOWN`，作为问题范围记录，不把它当作两篇的已证主结果。#3538 明示未认证原报告额外的数域次数和系数高度说法。 |

```text
=== TASK CARD ===
Task: K01-B18
Result (one sentence): 冻结 B18 的 131 个 PR 均完成第一遍分类，其中有 3 个 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): `_seed/seed/batches.json` 中的 B18 全集，131 个不连续编号，首 #2639、末 #3549。交付文件 4 个。
Validator result (errors / warnings): 0 / 0（`--strict`）。
Mismatches / failures / UNKNOWN items: 0 缺行，0 UNKNOWN 主张。#3131 的次高并列由 #3137 补全，#3392 的早期指数等式原出处未标，#2641 的 426 与 #2649 提到的 450 按各自证据保留。其余限制见上表。
How to verify (one command): 备妥 [REPLAY.md](REPLAY.md) 列出的 head 后，运行 `python3 -B analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B18 --repo . --strict analysis/consolidation/K01-B18/rows.jsonl`。
Out-of-scope leads (at most 3 lines): K03 可核对 #2640/#2605 和 #2656/#2616 的覆盖范围。
=== END CARD ===
```
