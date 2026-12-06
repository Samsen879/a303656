# K04b-G3 路线汇总

- **D13 · ACTIVE。** 两个七行整数见证与若干精确子 chart 已有证书，原 chart entry、完整 zero-phase 及其他支路仍有缺口。 [D13](ROUTE_SUMMARY_D13.md)
- **GAP24 · ACTIVE。** 固定 $\theta>2/3$ 的每窗口正阶界已给出，临界宽度仍只有 favorable-start 结果与分块 signed 控制。 [GAP24](ROUTE_SUMMARY_GAP24.md)
- **CLASS8_Q4 · ACTIVE。** 两个 Class 8 cuts 在 $2^{4096}$ 起取得联合证书，Q4 的 double-high signed remainder 仍开放。 [CLASS8_Q4](ROUTE_SUMMARY_CLASS8_Q4.md)
- **RANK7 · ACTIVE。** 有限惯性素因子排除、辅助素性和方法障碍均有证据，字面 cofactor $C$ 的两平方判定仍为 `UNKNOWN`。 [RANK7](ROUTE_SUMMARY_RANK7.md)

冻结输入为 integration commit `0d2986aa7aeba37d9f40a87f31aae860998838cc` 的 `analysis/consolidation/K03c/ledger.jsonl`，SHA-256 为 `33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c`。按最终 `route` 选中 923 条，四路线各为 387 / 174 / 99 / 263 条。源提交中没有 `K04/route_frontier.json`，按 spec 回退规则计算为 381 / 174 / 98 / 257 条。计数表省略零项，时间和最新次序使用 `created_at`（UTC）。

按冻结 ledger 的 `head_sha` 逐一取得 74 个被引用 PR 的 76 份源文件（70 个路线 PR、4 个被引用的路线外背景或审计 PR），核对源 digest 的同一 head 和 30 段逐字引文。receipt 记下每个链接的行及源文件 SHA-256。验证等级来自 ledger，正文分别说明已记录的独立复跑。这里的核查覆盖文本、出处与作用域，历史 checker、数学证明和其余 853 条路线行的 PR 原件未逐一复验。 [SOURCE_CHECKS.tsv](SOURCE_CHECKS.tsv) · [REPLAY.md](REPLAY.md)

需区分的缺口包括 D13 的 source-entry 假设与部分 clip 覆盖，GAP24 的临界每窗口下界及 #3386 的两个 proof SHA-256 不匹配，CLASS8_Q4 的高频预算和 checker 路径缺件，RANK7 的字面 $C$ 未判定及 #2373 自述复跑与 ledger 等级的差异。各路线文末保留相关来源及限制。 [D13](ROUTE_SUMMARY_D13.md) · [GAP24](ROUTE_SUMMARY_GAP24.md) · [CLASS8_Q4](ROUTE_SUMMARY_CLASS8_Q4.md) · [RANK7](ROUTE_SUMMARY_RANK7.md)

```text
=== TASK CARD ===
Task: K04b-G3
Result (one sentence): 完成四条路线的中文摘要、冻结 frontier 计数及可重查的精确 head 引文。
Exact scope (which PRs or files, how many): D13 387、GAP24 174、CLASS8_Q4 99、RANK7 263 条 ledger 行。74 个被引用 PR、76 份源文件、30 段引文。8 个任务文件。
Validator result (errors / warnings): ledger validator 不适用（新增 ledger 行 0）。本任务计数、frontier、源 head / SHA-256 / 引文及产物校验通过，0 错误。
Mismatches / failures / UNKNOWN items: #3386 两个上游 proof hash 与冻结字节不符。D13 chart entry、完整 zero-phase 和部分历史 clips 有范围限制。GAP24 临界逐窗口界、Q4 double-high signed remainder 及 RANK7 字面 C 仍未决。其余来源边界见各路线。
How to verify (one command): `set -o pipefail; sed -n '/^```bash$/,/^```$/p' analysis/consolidation/K04b-G3/REPLAY.md | sed '1d;$d' | bash`
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
```
