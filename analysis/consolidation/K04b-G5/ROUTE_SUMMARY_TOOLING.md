# TOOLING · 可移植 verifier 与 CI

## 1. 路线

TOOLING 从 CI identity 检查和 Hybrid scope authority 的固定版本校验开始。[PR #10][p10] [PR #25][p25]

N3 工具重放已有 modular covers 与 persistence witnesses，N1 工具对给定的 analytic inputs 做 exact outward windows、panel 与 payment arithmetic。[PR #2185][p2185] [PR #2192][p2192] [PR #2200][p2200] [PR #2206][p2206]

后续 `D=13` 工具把 receipts 固定到 phase 与 stock，original certificate kernel 则把证书固定到完整的 exponent label menu。[PR #2951][p2951] [PR #3449][p3449]

## 2. 时间线与计数

共 **8** 个 PR。首号 [PR #10][p10]（`2026-09-04T11:46:47Z`），末号 [PR #3449][p3449]（`2026-12-03T09:16:40Z`）。时间按 ledger 的 UTC `created_at`。

| Ledger 字段 | 枚举与计数 |
| --- | --- |
| `status` | `INFRA` 8 |
| `claim_type` | `NONE` 8 |
| `polarity` | `NEUTRAL` 8 |
| `verification` | `NONE` 1，`SELF_CHECK` 7 |

表中未列出的枚举计数为 0。[冻结 ledger][ledger]

## 3. 代表性记录

本路线的 `claim_type` 均为 `NONE`。下列范围是 verifier 输入、输出和测试，`SELF_CHECK` 为 ledger 字段。[冻结 ledger][ledger]

- **NONE · `NONE`**。CI 固定受审的 public-history baseline，对从 baseline 到 PR 候选 head 的新增提交检查 GitHub noreply author/committer，允许 GitHub service identity。原文 `noreply policy on every commit introduced after it.` [PR #10][p10]
- **NONE · `SELF_CHECK`**。Hybrid scope test 以引入 `INTEGRATION.md` 的提交判定变更目录。累积 `HEAD` 的其他文件不属于该次 scope 检查。原文 `self.assertTrue(all(path.startswith(DESTINATION) for path in changed), changed)` [PR #25][p25]
- **NONE · `SELF_CHECK`**。N3 checker 要求 12 个 named modular-cover runs 和 maximal-modulus witness，对指定 literal bridge 验证已发表的排除数据。原文 `The first command requires all 12 named runs and the maximal-modulus witness.` [PR #2185][p2185]
- **NONE · `SELF_CHECK`**。N3 persistence verifier 检查给定的 4 个 doubled-fibre outcomes，重建两条 misprinted CRT roots，并拒绝 11 个 mutations。原文 `Both printed #2172 decimal roots fail the square check.` [PR #2192][p2192]
- **NONE · `SELF_CHECK`**。N1 exact checker 以给定 analytic bounds 和 physical integer-window transfer 为输入，用 half-open integer-window denominator 重放 6 个 payment totals 与 3 个 strict caps。原文 `The finite arithmetic replay takes the analytic bounds and the physical integer-window transfer as inputs.` [PR #2200][p2200]
- **NONE · `SELF_CHECK`**。Portable two-panel verifier 复现原两个 panels 的 gate，保留此前 6 个证书，另给 capped-multiband controls。接受的 fixture payment 为 `781,957,879` ticks。原文 `and preserves all six earlier certificates byte-for-byte.` [PR #2206][p2206]
- **NONE · `SELF_CHECK`**。`D=13` checker 从绑定原相位的 receipts 重建 clip 几何、quotient lanes、mask labels 和 stock modulus；固定 `j=9 (1,17)` projection 包报告 `1,960,786,626,833,143` projected addresses；`j=9` 的 clip geometry 有 `144,004` clips。原文 `geometry, quotient lanes, mask labels, and a sufficient stock modulus.` [PR #2951][p2951]
- **NONE · `SELF_CHECK`**。原问题证书核重建所有 active exponent pairs、允许 zero residual 并保留重复 shift 值对应的 labels。声称反例需要所有原 labels 的证书覆盖；8 个示例通过，并拒绝 14 个 adverse variants。原文 `only when the complete set of original exponent pairs is reconstructed and fully covered.` [PR #3449][p3449]

## 4. 否定结果与障碍

- 两个印出的 decimal roots 未通过 square check，CRT 重建后才可作为 N3 evidence。[PR #2192][p2192]
- 有效 outward payment 检查以 analytic bounds 为输入；mutations 清楚显示 rounding、overlap、integer-window convention 和 endpoint terms 的敏感性。[PR #2200][p2200] [PR #2206][p2206]
- `D=13` 的 key、mask 与 stock cover 即使相同也拒绝跨相位 transplant。Original menu 的 strict-prefix 负证及 pseudoprime substitution 同样被 checker 拒绝。[PR #2951][p2951] [PR #3449][p3449]

## 5. Frontier

数学 frontier 为空。最新接口是 phase-bound `D=13` receipt verifier 与 single-integer original-menu certificate kernel。[PR #2951][p2951] [PR #3449][p3449]

Ledger frontier 共 **0** 项。下列编号仅用于复核集合成员，逐项证据核对限于本页链接的 PR。[冻结 ledger][ledger]

```text
```

## 6. 与核心障碍的关系

- **LP / joint-nonregular primes**。N1 能检查输入固定后的 payment arithmetic；LP 或 joint-nonregular prime 总数的直接结论为 **none**。[PR #2200][p2200] [PR #2206][p2206]
- **(N) / Proposition H**。N3 检查指定 modular-cover schedules，global ACP 或 Proposition H 的直接推进为 **none**。[PR #2185][p2185] [PR #2192][p2192]
- **Pointwise every-n**。单 target verifier 对完整标签覆盖提出可执行条件；此次工具记录只有 positive 或 restricted-negative examples。全体 `n` 可表示或原问题反例的证据为 **none**。[PR #3449][p3449]

## 7. 路线状态

**`ACTIVE`**。两个晚期 checker 各提供原生接口及定向 adverse controls，原问题的负证尚无交付实例。[PR #2951][p2951] [PR #3449][p3449]

## 8. 建议处置

- **Spine**。本路线 ledger 均为 `INFRA`，建议 checker 仅随相应证据作 replay 配套。
- **保留**。保留 authority-bound CI、N3 纠错 witness、N1 exact payment checker、phase-bound receipt 以及 original-menu kernel。[PR #10][p10] [PR #25][p25] [PR #2192][p2192] [PR #2200][p2200] [PR #2206][p2206] [PR #2951][p2951] [PR #3449][p3449]
- **归档候选**。把已发表的 12 个 modular-cover runs 与 mutation examples 放入版本化的 replay fixtures，保留与 verifier 的对应关系。[PR #2185][p2185] [PR #2192][p2192] [PR #3449][p3449]

## Ledger disagreements

此次引用的行未发现需另列的分类分歧。两个只有 `PR_BODY` ledger quote 的早期 PR，此处引文取各自固定 head 的 workflow / test。[PR #10][p10] [PR #25][p25]

[ledger]: https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/K03c/ledger.jsonl
[p10]: https://github.com/Samsen879/a303656/blob/ef975b42116a089ac694f940b9d21bd17dd52d78/.github/workflows/verify.yml#L29
[p25]: https://github.com/Samsen879/a303656/blob/2f4f44b8eeaa95c973aba5f0d3941fbd4d387e26/analysis/c1_hybrid_allocated_transitive_phase_c/tests/test_integration_scope.py#L55
[p2185]: https://github.com/Samsen879/a303656/blob/19ecea6ed4889adaa445ea0673fd0c3b9ccd9f6b/analysis/n3-proof-carrying-signed-ratio-verifier/README.md#L16
[p2192]: https://github.com/Samsen879/a303656/blob/ef90910216f57b350fb769790ae75b6f9b338ce9/analysis/n3-rank-four-persistence-certificate-tool/README.md#L20
[p2200]: https://github.com/Samsen879/a303656/blob/9bf51d19b808605a23ddb2cc6d77c83b9e6eabcc/analysis/n1-exact-outward-window-gate-checker/README.md#L16
[p2206]: https://github.com/Samsen879/a303656/blob/30d1945ad0f527ad96524f22741f466de3527d59/analysis/n1-panel-orthogonal-payment-verifier/README.md#L3
[p2951]: https://github.com/Samsen879/a303656/blob/b190e11bc03ef510f41cc9bdaed776d12bf5fc07/analysis/d13-native-window-transfer-interface/README.md#L5
[p3449]: https://github.com/Samsen879/a303656/blob/b76cb0296e58b87ae2611dd3bc35757bff3e321a/analysis/r8-05-original-menu-certificate-kernel/README.md#L3
