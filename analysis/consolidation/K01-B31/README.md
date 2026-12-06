# K01-B31 · Ledger pass 1

按冻结种子 `0edeb6280e93a646435948b27e6ac60c786fc49a` 的顺序登记 B31 的 105 个 PR。分支起点为 `consolidation/integration` 的 `f90cfb548f332067e6f7bdba57d58cd4679bc985`。每行保留 seed 字段，并记录主张、适用范围、证据和 verification。复验覆盖 ledger schema、seed 字段、批次完整性与引文。历史 checker 的状态来自相应 PR 证据。

## 计数

| 字段 | 精确计数 |
| --- | --- |
| `status` | `SPINE_CANDIDATE` 2，`SUPPORTING` 103，`SUPERSEDED` 0，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0，`INFRA` 0 |
| `claim_type` | `PROVED` 91，`CONDITIONAL` 2，`FINITE` 12，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0，`NONE` 0 |
| `polarity` | `POSITIVE` 69，`NEGATIVE` 36，`NEUTRAL` 0 |
| `route` | `ALGEBRAIC` 93，`TRANSFER_DENSITY` 8，`H91` 2，`PELL_JR` 1，`NATIVE_MISC` 1 |
| `verification` | `SELF_CHECK` 102，`INDEPENDENT_REPLAY` 3，`REFEREED` 0，`NONE` 0 |
| `confidence` | `HIGH` 55，`MEDIUM` 50，`LOW` 0 |

## SPINE_CANDIDATE

- #1661 在同一个 ordinary-height 原生目标上给出两组精确整数 norm coordinates，并保留五条完整 Fano rows。同批后续证据继续以五行为可复验纪录。#1654 提供其四行构造与拼接基础。
- #1944 消除了 trace sign 和 2-torsion half-lift 两重歧义，给出原 genus-16 Picard 条件的精确 rational Kummer 等价。#1949、#1982 与 #1984 以该指定 class 为后续检验的入口。

## 跨批疑似替代

- #1984 may supersede #1956 — 对指定 Kummer class 的 irreducible binomial chart，完整否决可能覆盖早期的两个无限参数排除。#1956 的 resultant criterion 与控制例仍有独立用途。

## Route proposals

`route_proposal` 共 0 条。

## 边界判定

以下是 50 个 `MEDIUM` 判定的理由。对仍为 `UNKNOWN` 的研究目标，`claim_type` 取 PR 对自身可判定子问题所给的最强结果。

- #117 的有限证书用于全有理分母的 bounded-degree Gram no-go，范围由 normalization 和 descent 确定。
- #131 的 Riemann–Hurwitz 否决涵盖指定 rank-one 和 scalar lines。其他 Gram paths 仍开放。
- #153 明确构造 actual norm pairs，因此是 panel 作 rank screen 的反例，并复用 #144 的 circle-box lemma。
- #173 同时给出 precision 9 的存在证书和整个 B2328 ball 在 precision 10 的 no-go，后者决定 polarity。
- #191 证明 shared-core Haar Gram 的 all-power folding，归入 `TRANSFER_DENSITY` 的 local model。
- #324 以 H91 cover 分解和 12-divisibility 为主。对 automorphism lift 的否决是附带结果。
- #413 以 denominator orientation 的输运律为主。Z=24 的 odd-multiple 否决是控制。
- #422 的 quotient criterion 解释同一 aggregate Jacobi 读数为何允许相反结果，判作 aggregate 方法反例。
- #689 的两个高度障碍只覆盖 bounded unaligned corrections 的已列 determinant regimes。High inert depth 与第十个 norm 开放。
- #695 的 genus 分类和局部 controls 推进 fixed-shape reduction。额外 square first-column 条件有 dyadic veto。
- #711 的第三个 determinant square 保持开放，判定针对已经证明的 quartic reduction。
- #716 否决两条特定 pencil 的 rational section。个别 fibre 有理点仍开放。
- #728 的 everywhere-local 与 Brauer quotient 已证明。同一个有理点满足六个 marks 依赖明确的 Sha hypothesis。
- #736 以有限公式指定同一个有理点。PR 的 checker 检验六处 local branches，整数坐标仍开放。
- #908 的 Type II 障碍针对 compatible rectangle 与 nonnegative envelope 下的 termwise absolute budget。Signed error 仍开放。
- #1248 用 genus-one reduction 定位全局存在性问题。Everywhere-local solubility 单独成立。
- #1536 用 CRT 实现 49 个 valuation 读数并构造 endpoint coordinates。其余六个 global norm gates 开放。
- #1547 的六素数下界是对假定 simultaneous completion 的已证必要限制。原地址 completion 开放。
- #1553 约束六素数等号情形的 collision 与 3-adic depths。一般等号情形开放。
- #1567 的 exact displacement criterion 与 534 个控制共同否决仅用原 CRT primes 的近坐标排除法。
- #1586 给出 exact decision tree 和 scoped coverage floor。原生规模的完整判定过程尚未执行。
- #1597 的主要贡献是构造 private split markers，bounded affine identity 障碍另记。
- #1651 结论覆盖 odd local function field 上所需的 discrete valuations。字面 cofactor 及全局 Picard 类仍开放。
- #1658 的 twist descent 与非挠必要性已给出。目标 Kummer class 的可实现性开放。
- #1686 的 frozen head 已含修正后的 odd near-group sign。#1690 记载历史遗漏和独立复验。
- #1690 修正 octic sign，同时新增 decic 排除。原 nonic 证明使用的 even group 不受勘误影响。
- #1695 完成至 degree 15 的排除。Degree 16 的四种 residue types 保持为必要条件。
- #1706 的 directed parity layers 进一步筛除实际候选。该候选已经过 scalar Jacobi 和所列 branch tests。
- #1707 的主张是 2680 对的完整 scoped census。两个无限 binomial families 有独立的 order 证明。
- #1722 对任意 neutral block placement 的两个整个 sign signatures 给出 forced extraneous primes。
- #1776 的位长收缩适用于 exact divisibility 之前的候选。完整原生扫描尚未执行。
- #1792 的 quotient-product gap 已证明，额外 injectivity 需要可用的真实 factor pack。
- #1826 的大共同阶否决依赖每个 support prime 至多漏掉一个 clock。Physical omission frontier 已精确给出。
- #1827 的 conditional 指对 CRT cell 条件化。二阶 upper-sieve bound 已推导，原零率纪录没有新数值。
- #1887 给出 proposed subtraction family 的 weight 上界。Covariance sign 未知，独立 analytic audit 待完成。
- #1937 的大计数对应 projected height envelopes。已过 full height 的 genuine crossed control 否决 row inheritance。
- #1944 的 exact descent 是主张。补充的 Frobenius counts 由原环境运行，root 的复验使用这些 counts。
- #1949 分开处理 sextic scaled chart 的全域否决与 septic chart 的单一 CRT period。
- #1965 对照了 projected twist point 与真正 ordinate alignment，保留局部与全局两种量词。
- #1970 的 11 素数目录在 joint binomial chart 内关闭，twist 曲线自身的有理点问题另在开放范围。
- #1971 的三个 D=1 targets 是实际整数见证。形式七行地址尚无可用 divisor，audit 更正见下。
- #1974 的一般 supplied-prime procedure 有证明，literal checker 只覆盖 173-adic fixture。
- #1976 的新主张是 compressed local decision。173-adic mass 的重跑是其控制。
- #1982 的八处 local panel 排除 integral branch，保留可局部拼接且在 11 失败的 rational control。
- #1984 完成指定 irreducible binomial chart 的 no-go。General septic support 属更大范围。
- #2004 的 local word criterion 以 genuine ordinate 为输入，且含 repeated branch residues 的修正。
- #2015 的 70 个 quintic reductions 是完整局部枚举。具体 lifting depth 的约束单独记录。
- #2024 的 denominator norm 是 all-prime 必要条件。有限 panel 的 CRT 反控属于该结果的适用边界。
- #3404 虽复得 #3333 的 Laurent 否决，还新增 genus-three 点分类和完整 everywhere-local 证明，因此 `NEGATIVE`。
- #3526 的主要结果是互逆 rational norm transport 和 denominator clearing，可作用于同一个 H91 index。新 index 仍待见证。

## 勘误、复验限制及未决目标

- #1686、#1690 记录 octic near-root norm 漏乘 `(-1)^m` 的历史错误及修正。已修正的排除结论纳入 ledger。
- #1971 的 audit 将列出的 plus addresses 的 upper-height 方向从单独的 `1` 修正为 `{1,2}`。方向 `2` 给出非整数 trace，形式七行地址仍无 lift。
- #1944 的补充 PARI/GP Frobenius counts 尚待独立复验。#1887 的 analytic audit 和 #1933、#1937、#1942、#1946、#1949、#1953、#1958、#1961、#1963、#1965、#1970、#1974、#1976、#1982 的相关独立审阅在源文中仍为 pending。
- 记录的 open targets 包括第十个 H91 norm、原地址同一目标的第六条完整 Fano row、固定 `Xi` 的真实分划、原 genus-16 的 `T` 与字面 `C`，以及相关 Gram 或 rotation 问题的全局整数坐标。各 PR 的范围与控制例见对应行的 `notes`。
- #2004 有一条引文取自已核对的历史 Git head。其余引文可从冻结 digest 校验。复验命令在 [REPLAY.md](REPLAY.md)。

```text
=== TASK CARD ===

Task: K01-B31 ledger pass 1
Result (one sentence): 已完成 B31 的 105 条证据分类，其中 2 条为 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): 冻结 B31 的 105 个 PR，4 件产物。
Validator result (errors / warnings): 0 / 0。
Mismatches / failures / UNKNOWN items: 批次行无缺失。源文勘误、复验限制与未决目标见上。
How to verify (one command): `bash -e <(sed -n '/^set -euo pipefail$/,/^# end replay$/p' analysis/consolidation/K01-B31/REPLAY.md)`
Out-of-scope leads (at most 3 lines): #1984 may supersede #1956，限 irreducible binomial chart 的全局排除。

=== END CARD ===
```
