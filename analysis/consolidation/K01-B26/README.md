# K01-B26 · Ledger pass 1

按冻结 seed `0edeb6280e93a646435948b27e6ac60c786fc49a` 的 B26 清单，以 PR 编号顺序交付 94 条 `rows.jsonl` 记录。每条记录均核对冻结 digest 和原始 PR head 的主文档。证据保留原文、文件路径和行号。`verify_cmd` 记录原 PR 的复验入口，本任务实际运行的是账本 validator。所有 94 条 seed 字段按原值保留。

## 精确计数

| 字段 | 取值 | 行数 |
|---|---|---:|
| `status` | `SUPPORTING` | 90 |
| `status` | `SPINE_CANDIDATE` | 2 |
| `status` | `SUPERSEDED` | 2 |
| `status` | `DUPLICATE`、`DRIFT`、`ABANDONED`、`INFRA` | 各 0 |
| `claim_type` | `FINITE` | 91 |
| `claim_type` | `PROVED` | 3 |
| `claim_type` | `CONDITIONAL`、`OBSERVATIONAL`、`HEURISTIC`、`UNKNOWN`、`NONE` | 各 0 |
| `polarity` | `POSITIVE` | 45 |
| `polarity` | `NEGATIVE` | 38 |
| `polarity` | `NEUTRAL` | 11 |

Route 共 `PADIC_LIFTS` 93 条、`ALGEBRAIC` 1 条。两向结果并存、以列齐计数或对照为主的 census 判为 `NEUTRAL`。以原方程的新提升计数为主的结果判为 `POSITIVE`，以 veto 或方法限制为主的结果判为 `NEGATIVE`。

## Spine candidates

- **#439** 汇合了冻结 index-7 field seed 的完整父点分割和 rank-one 否决，并用原卷积的 cubic carry 排除最后的 rank-zero 路线。先前分层证书承担覆盖论证。
- **#561** 覆盖冻结 index-22 的全部 22 个 rank-two 父点及 264 条 conic branches，结合 #534 和 #548 的 rank-three 排除，得到整颗 field seed 的第十一层零根结论。

## 替代关系

批内确认 #561 替代 #552，#590 替代 #586。两份较大的证书重新核验了原单父点的主要结论。#439 的 cubic certificate 替换 #436 的节点检查，#436 另有删除一行方程后的 relaxed count，因此保留 `SUPPORTING`。#526 复算 #510 和 #515 的两个先行例子。#548 和 #561 分别使用 #541 和 #555 的精度或导数论证，这两条仍保留为 `SUPPORTING`。

跨批线索供 K03 核对。#265 和 #269 的其余结果由对应批次判定。

- #291 may supersede #265（限 `alpha=2` 已固定 head 的第十层排除）
- #298 may supersede #269（限 `alpha=4` 已固定区域的第十层排除）

## Route proposals

共 0 条。#150 从 seed 的 `PADIC_LIFTS` 改判为 `ALGEBRAIC`，其主结论是 anchored determinant identities 到 polynomial Gram factorization 的推导。

## 难判项、差异与未决范围

- **#150** 的原文开头有残句，完整 Gram 论证与有限排除条件见后文。`PROVED` 取自 Gram theorem，三个系数球的模 `11^17` 排除是有限应用。完整 degree-twelve closure 仍未给出。
- **#202、#224、#249** 的正负对照或附带结果可能影响 polarity。#202 的两支对照和 #249 的既有计数压缩取 `NEUTRAL`。#224 的主结论限制从旧 zero set 或 rank 传递高位 carry 的方法，取 `NEGATIVE`。
- **#205** 的独立实现属于该 PR 自身的 checker。`verification` 取 `SELF_CHECK`。其 index-1 的第五层总数与 #401 中 index-7 的总数数值相同，两条均按原文保留冻结 index 与 gauge。
- **#217、#237、#541、#566** 同时包含通用论证与有限应用。#217 和 #541 以 native 有限证书为主，取 `FINITE`。#237 和 #566 分别给出 fixed-parent Smith 规则、one-head membership 判据的通用推导，取 `PROVED`。
- **#291、#298、#306** 需区分 designated graph、固定 head 和 full parent ball。#291、#298 的界限仅覆盖指定 graph。#306 的 full-ball 结论依赖 #303 先前的 graph closure。
- **#318** 同时给出 q=7 的整片 veto 和 q=4 的新计数。原文把 q=4 列为 optional，polarity 按主结果取 `NEGATIVE`。
- **#346 与 #598** 都用同一冻结 `ramified.py` 与 `final_cpp_canonical.json`、catalogue index 1、twist 1、gauge `x_2=1` 判定完整 rank-zero 第四层平面。#346 报两条第五层存活线每父点 `p^13` 和 `p^14`，#598 报两条均 `p^14`。已在两行的 `defects` 标记差异，保留各自原文计数。没有运行历史 checker 去判定差异。
- **#439** 中标作 rank-one seventh transition 的链接实际指向 #410 的第六层，所需第七层限制见 #415。账本相应加入 #415。#439 的结论限于同一冻结 field seed。
- **#456、#461、#464、#466、#491** 区分完整父点坐标、单个 `x_3` 标签、仿射平面及全 seed。#491 扩大了 #464 的一个 veto，但 #464 还给更低层的正计数。
- **#559、#563** 均明示 index-7 已关闭。二者分别给出 constant derivative correction 和单 head 更高精度 correction 的新局部障碍，判为 `SUPPORTING`。
- **#572、#577、#586、#590、#644、#648** 使用不同粒度的 mod-`121` 与 mod-`1331` 父点及各自坐标。#590 的 106 是原图 evaluations，112 和 57 是代入后 coefficient 检查的节点数。#648 的十个父点在该 PR 中只核到第八层。
- **#615、#617、#632、#636、#638** 区分 X=8 主结果、部分 X=3 subfibres 及完整 X=3 chart。#632 在四个有限 veto 之外只核实一根，七个未 veto 子纤维的完整第十层计数由 #636 补齐。#638 排除该 X=3 chart 的第十一层。

```text
=== TASK CARD ===
Task: K01-B26 / B26 / ledger pass 1
Result (one sentence): 冻结批次全部 94 条均有独立于 seed 排序的语义分类和可定位引文。
Exact scope (which PRs or files, how many): B26 的 94 个 PR（#150–#648，非连续）；README.md、rows.jsonl、REPLAY.md、SHA256SUMS 共 4 件。
Validator result (errors / warnings): 0 errors / 0 warnings（--strict），94/94，无缺失 PR。
Mismatches / failures / UNKNOWN items: 0 UNKNOWN。#346/#598 有一处第五层计数差异，#439 有一处引用链接错位，#150 开头有残句。其余范围与替代判断见本文。
How to verify (one command): python3 -B analysis/consolidation/_seed/tools/validate_ledger.py --strict --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B26 --repo . analysis/consolidation/K01-B26/rows.jsonl
Out-of-scope leads (at most 3 lines): K03 可核对 #291 与 #265、#298 与 #269 的部分覆盖关系。
=== END CARD ===
```
