=== TASK CARD ===
Task: K04 spine、依赖图与两份并列 integration plans。
Result (one sentence): 核对 79 个 spine 段落的 187 段原文，引入 G1、W1 及未审边凭据，并给出 A 和 B 的可重放增量清单。
Exact scope (which PRs or files, how many): A 含 79 个 PR，另列 362 个外部依赖的精确 head（其中 78 个是直接依赖）。B 闭包含 441 个 PR。两者各有 2 个已在 main 的 PR。
Validator result (errors / warnings): B 的 441 行通过冻结 validator strict 模式，0 errors / 0 warnings。全 ledger、spine 和 B 的 PR 图均无环。
Mismatches / failures / UNKNOWN items: A/B 各有 51/791 条边未匹配 G1 或 W1。两案均有 3 条拟纳入 PR 中的非新增路径被排除。独立的全 ledger 旁查见 README。
How to verify (one command): python3 analysis/consolidation/K04/replay_k04.py --fetch --check
Out-of-scope leads (at most 3 lines): B 经 #2957 → #2951 纳入一个 INFRA PR，该边为 UNREVIEWED。G2 审阅两案及其 review 覆盖。
=== END CARD ===
