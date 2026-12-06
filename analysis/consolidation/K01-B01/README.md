# K01-B01 · Wave 3 ledger pass 1

按 PR 编号整理冻结批次 B01 的 #3719–#3736，共 18 行。所有 seed fields 保留原值，42 条 evidence quotes 均已核对原文。工作目录为 `/workspace/a303656`，起始 HEAD 与 `consolidation/integration` 均核对为 `0edeb6280e93a646435948b27e6ac60c786fc49a`。

## 分类统计

| 字段 | 计数 |
| --- | --- |
| `status` | `SPINE_CANDIDATE` 1、`SUPPORTING` 9、`INFRA` 8、`SUPERSEDED` 0、`DUPLICATE` 0、`DRIFT` 0、`ABANDONED` 0 |
| `claim_type` | `PROVED` 4、`CONDITIONAL` 1、`FINITE` 5、`NONE` 8、`OBSERVATIONAL` 0、`HEURISTIC` 0、`UNKNOWN` 0 |
| `polarity` | `POSITIVE` 6、`NEGATIVE` 0、`NEUTRAL` 12 |
| `route` | `LOCAL_POSITIVITY` 6、`TRANSFER_DENSITY` 3、`LEAN` 1、`META` 8 |

## SPINE_CANDIDATE

- #3734 的 Theorem 1.2 和 §4 给出本批的条件性自然密度定理。假设满足条件的 joint-nonregular inert primes 至多有 146 个，证明由 genuine R(146)、A2、V 和 dyadic halving 得出结论。

## K03 跨批替换线索

- #3732 may supersede #50 — 限于 README 和 handoff 中的 unrestricted single-class converse 表述。#50 的 P1 正向、双 class 充分条件和 R(146) 证书仍是来源。

## Route proposals

无。18 个 PR 均可归入现有 taxonomy。

## 分类边界与原文问题

| PR | 判定依据与原文问题 |
| --- | --- |
| #3719 | 三个范围的有限 census 去重后有 579,174 行。Index-2 采用全局奇素数规则，排除 `(2,5)`。#3726 和 #3728 已更新原报告中 SC 一般证明待办的表述，见 #3733。 |
| #3720 | 58 个有限 controls 同时包含 30 个 cover 和 28 个 exclusion，故记为 `NEUTRAL`。`all` 包含 `p=2`，其中 12 个 witness 只适用于 X4 口径。β-line 只用给定的 18 个 primes，N3 没有给出额外具体实例。 |
| #3721 | 精确的计算对象是冻结 citation graph，故记为 `INFRA`。B/C 的最小 proof dependency sets 仍为 `UNKNOWN`，另有 3 个数字引用 token、2 个 SHA token 在冻结输入中无法定位。3 个未出现在通配符广告中的 PR heads 已按完整 SHA 补齐。 |
| #3722 | 两个非零目标 L4 bound 通过 Lean kernel，归 `LEAN`。Same-coset 的 `M−2` bound 和零目标在形式化范围之外。#50 的 L4 原文路径取自固定 PR head。 |
| #3723 | 跨两个 route 的有限 replay，归 `TRANSFER_DENSITY` 以反映 C4–C7 的定量链。C3 producer quick run 在 step 5 被 `Killed`，退出码为 1。独立整数 histogram 恢复 4 份 Theorem A 证书。CP-SAT 的 α-line `N=3465` 和 base-2 `N=630,6930` 仍为 `UNKNOWN`。α-line quick 限时 120 秒，producer report 的长跑为 1200 秒。C7 中 #166 的文字上界为 `665/10^6`，严格小于 `664964/10^9` 由重算验证，后者是 #212 的阈值。C2 一项输出哈希随 `seconds` 字段变化。 |
| #3724 | 精确有限证书的边界是 45 个素数阶 `5≤M≤211`，各阶覆盖所有 admissible `p`。初次 factorization / primality run 的 1,727 个未完成 norm 与 8 个未证 factor 已在重试解决。原文另记 pilot 数量级显示与 `M=23` 的精确 norm 差异，以及附件分支名差异。 |
| #3725 | 四个冻结结果的算术 replay。#1529 沿用 binary64 外向舍入，最终汇总和目标比较使用整数。第二次独立运行保存在同一 PR 的 `root-results.csv`。解析前提取自原 PR。 |
| #3726 | 已有文献归属的 self-contained SC 局部证明，亦覆盖奇合数阶。报告末尾的 referee 待办由 PR body 和 #3728 的 `ACCEPT` 更新。作为已知局部界保留 `SUPPORTING`。 |
| #3727 | Wronskian 强化和等号分类只针对局部同 coset 问题，index 2 单独处理。1988 Corollary 1 的原文未直接取得，独立证明已写出。#3728 的签认范围只含 N1a，故本行的 Wronskian 仍按自身 proof 及 controls 记录。 |
| #3728 | Referee card 接受 #3726，并记录 (z=0) 与 fibre transport 的 adverse controls。#50 旧 L4 的 coefficient 反证还需比较 `T^(M−3)` 项，N1a 使用自己的导数证明。 |
| #3729 | A2 referee 接受 Haar-a.e. zero-set identity 和 POS iff LP，要求采用修正的 PS02 适用范围及 fixed-base extension。Native LP 和 unrestricted single-class converse 仍开放。固定 odd output 的 sibling criterion 与 matched-pair control 保留在本行说明。 |
| #3730 | Transfer referee 修正 #197 的 `0<Y<1` prefix 边界和残差零项，以及 #166 的 `log(10^7)>16` 论证。固定 mod-216 cell 与总体的 `664964/10^9` 是已有 limsup，effective onset 仍未确定。原 R1 replay ZIP 作为对话附件引用。 |
| #3731 | C21/R(146) referee 核对 H1/H2 和 typed restoration。Genuine 147 门槛与 pure model 各有量词。Budget 的 `upper_bound_only` 行使用认证上界，最紧 direct-budget 余量仍成立。完整 Haar-only、gcd 和 budget 的 replay 补件在原审稿附件。 |
| #3732 | ACP referee 接受 L1–L4、P1 正向和共同 targets 的双 class 充分条件。修正 finite precision 的严格端点以及共同 cell 缩小时的实际幂和球心。Native 单 class converse 为 `UNJUSTIFIED`，现有 adverse controls 尚未反驳该全局命题。 |
| #3733 | STOP、依赖口径和审查状态记录，故为 `INFRA`。Global (N)、Y-finite、Y-infinite 及原逐整数问题仍未判定。 |
| #3734 | 该 PR 的 TeX 正文给出完整条件性推导。至多 146 个指定 primes 的假设未证，人工审阅仍待完成。归档 replay 核验部分有限输入，独立 XeLaTeX 构建核验稿件交付。 |
| #3735 | 明示主结果是 (t=M) 时的局部分类，原报告给出候选证明，因此保留 `PROVED` 与 `MEDIUM`。任意 lower family 的逃逸和 (t>M) 仍有 `GAP`。已重放的固定 controls 包含 123 行，全域候选结论仍待独立复核。 |
| #3736 | 摘要将 X1 README 选为 main document。固定 head 显示此 PR 汇集 16 个 lane PR，W 稿件与提取回执的两个 Git blobs 均与 #3734 相同，因此本行记为 `INFRA`。人审、prime-count 假设、无条件 density one 与逐整数问题仍开放。 |

## TASK CARD

```text
=== TASK CARD ===
Task: K01-B01，B01 ledger pass 1。
Result (one sentence): 按冻结 seed 完成 18 行，标出 1 个 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): #3719–#3736，共 18 个 PR、42 条 evidence quotes、4 个任务文件。
Validator result (errors / warnings): 0 errors / 0 warnings。
Mismatches / failures / UNKNOWN items: 无缺行。#3721 的 B/C 最小证明依赖仍 UNKNOWN。#3723 的 C3 quick run 被 Killed，4 份证书由 exact fallback 恢复，3 个 CP-SAT controls 仍 UNKNOWN。#3735 的一般下降及 global ACP 仍开放。#3734 的 prime-count 假设未证。
How to verify (one command): PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B01 --repo . --strict analysis/consolidation/K01-B01/rows.jsonl
Out-of-scope leads (at most 3 lines):
#3732 may supersede #50 — 仅指 unrestricted single-class converse 表述，详见上文。
=== END CARD ===
```
