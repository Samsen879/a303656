# K04 Spine 与 integration plans

冻结输入来自 `0d2986aa7aeba37d9f40a87f31aae860998838cc`。所有历史 PR 的 `head_sha` 和 `merge_base` 均取自获准的 K03c ledger。比较基准为 `main` 的 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。

[SPINE_REPORT.md](SPINE_REPORT.md) 按拓扑顺序列出 79 个 spine PR，其中 73 个 `PROVED`、4 个 `FINITE`、2 个 `CONDITIONAL`。报告保留逐字引文、4 项去重后的条件、Mermaid 图和全部 88 条 G1 例外的具体理由。冻结工具生成的图、表和 17 条路线的 frontier 与报告同目录。

## 并列方案

| 计算项 | A · Spine 与外部引用 | B · Ledger PR 边的完整闭包 |
|---|---:|---:|
| 方案内 PR | 79 | 441 |
| 已在固定 main 的 PR | 2（#45、#49） | 2（#45、#49） |
| 拟带入新增路径的 PR | 77 | 439 |
| 直接外部依赖 PR（精确 head） | 78 | 0 |
| 全部直接或间接外部依赖 PR（精确 head） | 362 | 0 |
| 方案内加直接外部引用的不同 PR | 157 | 441 |
| 拟新增 Git 路径 | 523 | 3,260 |
| 按路径累计的 Git blob 字节 | 8,874,765 | 34,788,254 |
| 不同 Git blob 对象 | 510 | 2,594 |
| 按不同对象累计的 Git blob 字节 | 8,751,142 | 30,201,654 |
| 方案内新增路径冲突 | 0 | 0 |
| 与固定 main 的新增路径冲突 | 0 | 0 |
| 拟纳入 PR 中排除的非新增路径条目 | 3 | 3 |
| 已在 main 的 PR 的历史非新增路径条目 | 4 | 4 |
| Ledger PR 依赖边 | 143 | 892 |
| `G1_EXACT_EXCEPTION` | 88 | 88 |
| `W1_SCOPED_REVIEW` | 4 | 13 |
| `UNREVIEWED` | 51 | 791 |
| Ledger 非 PR 依赖文字条目 | 42 | 100 |

[Integration plan](integration_plan.json) 逐项给出 PR、精确 commit、`verify_cmd`、新增路径、Git blob ID、mode、字节数和冲突数组。路径统计只计冻结 merge base 与精确 head 之间 `--no-renames` diff 的 `A` 状态。冲突同时检查同名路径和路径前缀上的文件与目录冲突。已在 main 的判定以 Git 祖先关系为准，并与 ledger 的 `merged` 字段核对。

- 两案排除 #50 对 `README.md`、`STATUS.md` 和 `docs/POST_FREEZE_THEOREM_AND_ROUTE_INDEX.md` 的三项修改。#45 和 #49 的四项历史非新增记录另列。#45 当年的一项新增现已在固定 main 上出现后续版本，路径和两个 blob 在已纳入记录中明列。
- A 单列全部 362 个只引用、不带入的依赖及精确 head。其中 78 个是 spine 的直接外部依赖，另有 284 个仅间接可达；外部节点发出的依赖边及审定状态查 B。Spine 至外部节点的 88 条出边全部落在 G1 的逐边例外。两案均记载 #2056 → #367 的 W1 决定，并按 G1 精确例外计数。W1 的其他匹配限于有向 PR 对和记录的处理范围。`UNREVIEWED` 表示该条 ledger 边在两份指定的审阅输入中均无有向匹配。
- B 有 361 个额外 `SUPPORTING` PR 和一个额外 `INFRA` PR。#2957 → #2951 是纳入该 `INFRA` PR 的 ledger 路径末边，分类为 `UNREVIEWED`。#3736 在两案中的纳入数均为零。
- 两份方案并列保留供 G2 审阅。状态建议为保留冻结分类和 G1 例外。

## 核查范围

[Validation](validation.json) 记录 strict validator 的范围及结果。B 的 441 行作为 K04 的完整行集，结果为 0 errors、0 warnings。独立拓扑排序覆盖冻结 ledger 的 3,734 个节点和 5,000 条 PR 边，也覆盖 79 个节点的 spine 诱导图和方案 B，检出的环均为零。使用 Git 对象逐字核对报告的 187 段引文，以及 88 条 G1 例外两端的 176 段引文。W1 的 46 条决定按有向 PR 对匹配。引用的其他证书、PR body 与历史 `verify_cmd` 的执行属于相应来源的记录。

用已获取的 K04 对象旁查原始 `--full` validator 时收到 0 errors 和 504 warnings，其中 88 条为 G1 已覆盖的 `SUPPORTING` closure 提示，416 条为范围外的 ledger 引文查找提示。后一组保留未核查状态。重放方法见 [REPLAY.md](REPLAY.md)。

=== TASK CARD ===
Task: K04 spine、依赖图与两份并列 integration plans。
Result (one sentence): 核对 79 个 spine 段落的 187 段原文，引入 G1、W1 及未审边凭据，并给出 A 和 B 的可重放增量清单。
Exact scope (which PRs or files, how many): A 含 79 个 PR，另列 362 个外部依赖的精确 head（其中 78 个是直接依赖）。B 闭包含 441 个 PR。两者各有 2 个已在 main 的 PR。
Validator result (errors / warnings): B 的 441 行通过冻结 validator strict 模式，0 errors / 0 warnings。全 ledger、spine 和 B 的 PR 图均无环。
Mismatches / failures / UNKNOWN items: A/B 各有 51/791 条边未匹配 G1 或 W1。两案均有 3 条拟纳入 PR 中的非新增路径被排除。独立的全 ledger 旁查见 README。
How to verify (one command): python3 analysis/consolidation/K04/replay_k04.py --fetch --check
Out-of-scope leads (at most 3 lines): B 经 #2957 → #2951 纳入一个 INFRA PR，该边为 UNREVIEWED。G2 审阅两案及其 review 覆盖。
=== END CARD ===
