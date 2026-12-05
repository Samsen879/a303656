# K03a 台账合并与交叉核验抽样

输入为 `consolidation/integration` 固定提交 `5cfac47f3b4ca2f1bb84d39eb129c96f71a80fec`。同树内的 `_seed` 与种子提交 `0edeb6280e93a646435948b27e6ac60c786fc49a` 字节一致。40 份 K01 的校验和均通过，各批实际 PR 编号与冻结清单逐批一致。

| 项目 | 计数 |
| --- | --- |
| 台账 / seed | 3,734 / 3,734 |
| 缺失 / 冲突 / 覆盖写入 | 0 / 0 / 0 |
| `status` | `SPINE_CANDIDATE` 114、`SUPPORTING` 3,458、`SUPERSEDED` 28、`DUPLICATE` 0、`DRIFT` 0、`ABANDONED` 1、`INFRA` 133 |
| `claim_type` | `PROVED` 2,587、`CONDITIONAL` 154、`FINITE` 857、`OBSERVATIONAL` 2、`HEURISTIC` 0、`UNKNOWN` 1、`NONE` 133 |
| `polarity` | `POSITIVE` 2,108、`NEGATIVE` 1,231、`NEUTRAL` 395 |

各 route 的分布见 [STATS.md](STATS.md) 和 [stats.json](stats.json)。[remainders.json](remainders.json) 为 `{}`。冻结 merge 唯一的字段变动是由 #3285 原有的 `supersedes` 补出 #3268 的 `superseded_by: [3285]`。

## 引文与跨行关系

- 冻结 validator 的 `--full --repo .` 退出 0，0 errors，0 quote warnings。全部 142 条 warnings 均为 `SPINE_CANDIDATE` 依赖 `SUPPORTING`，涉及 61 个 spine PR。带 `--strict` 时退出 1，完整警告见 [validation.json](validation.json)。
- 8,739 条引文中，8,252 条直接逐字命中冻结 digest，486 条逐字命中冻结 head 的文件行。另 1 条是 #2926 的第 10 行，`iff` 两侧在原文各有两个空格，K01 各录一个。按冻结 validator 的空白规则通过，逐字计数如上。291 个固定 head 下共 293 个 `head:path` 均取到，缺失 0。每项的 Git blob OID、原始字节 SHA-256 和行号见 [off_digest_sources.json](off_digest_sources.json)。
- `depends_on_prs` 共 4,992 条，`supersedes` 与 `superseded_by` 各 29 条并逐对互逆。两种有向图的环、重复边、缺目标边均为 0。#1626 同时依赖和替代 #1624。#3285/#3268 已有替代边，#3268 仍为 `SUPPORTING`。两处沿用 K01 记录，待 W1 核对，见 [audit.json](audit.json)。
- 30 份 K01 README 的 61 处候选行归并为 46 个有向 PR pair。每个 pair 包含双方标题、PR URL、固定主文档和所有原始候选行，见 [xsup_candidates.md](xsup_candidates.md)。候选交 W1 裁决。
- 冻结脚本使用 `--parts 0 --rate 0.08 --seed 20261205`，共抽 432 个 PR，其中必抽 142 个、按 route 抽取 290 个。P1、P2、P3、P4 各 108 个。按有理数 `2/25` 独立核对各 route 的样本数，见 [crosscheck_parts.json](crosscheck_parts.json)。

## 待核的历史来源记录

以下为 K01 记录的原始出处、版本或材料问题。原作者给出的数据、出处和结论范围可在各行的 `defects`、`notes` 以及所列批次中查阅。

| PR | 仍待核对的记录 | K01 来源 |
| --- | --- | --- |
| #51、#52 | 历史参考称 47 条。#51 的两种字面 gate 复跑均剩 2 条。#52 的另一种 `lambda` gate 也剩 47 条，但 digit 分布为 `[21,5,7,12,2]`，历史参考为 `[32,4,1,4,6]`。原代码和完整清单未找到，差异来源为 `NOT_ESTABLISHED`。 | [B40](../K01-B40/README.md#L37) |
| #346、#598 | 记录指向同一冻结 evaluator、catalogue index 1、twist 1 以及 gauge `x_2=1`。两条第五层存活线的每父点计数分别为 `p^13, p^14` 与 `p^14, p^14`。 | [B26](../K01-B26/README.md#L48) |
| #3386、#3390、#3396、#3414、#3427 | 96 个同批来源 pin 中有 6 个 SHA-256 声明与冻结文件字节不符，涉及 #3381、#3366、#3420 的证明文件。在 B23 表格保留声明值及实测值。 | [B23](../K01-B23/README.md#L43) |
| #33–#37、#39 | Phase E 原 ZIP 缺件、原 factor manifests 未认证，#33 和 #39 的来源核读未完成。各 PR 保留了独立重建或有限检查的实际覆盖范围。 | [B02](../K01-B02/README.md#L39) |
| #375 | 完整 cofactor 和 certified root packet 均缺，两个冻结 residuals 的全局判定未定。它是唯一的 `claim_type=UNKNOWN`。 | [B38](../K01-B38/README.md#L99) |
| #2937、#2943、#2947、#2957、#2971 | raw receipts 和 native harness 部分另存，#2947 的 cold replay 需固定归档，#2957 需归档 prime floor 与 multiplicity certificate，#2971 只有 digest-bound seed 且缺公开 Lean marker。 | [B12](../K01-B12/README.md#L35)、[B20](../K01-B20/README.md#L25) |
| #3236 | 正文引用 #2577 和 #3230 的 commit 字符串均为 39 位，在 K01 checkout 未解析。verifier 中 #3230 脚本的 SHA-256 与冻结字节相同。 | [B20](../K01-B20/README.md#L37) |
| #2641、#2649、#3392 | #2641 覆盖 426 个 exact orders。#2649 背景所称 450 个的来源和范围仍待定位。#3392 所纠正指数等式的早期出处未注明。 | [B18](../K01-B18/README.md#L35) |
| #2654、#2659、#2662、#2667 | 冻结 head 内缺 native checker 所需的 `q4-high-mask-increment` sibling fixture。#2652 的 packet 路径另见 B30。 | [B30](../K01-B30/README.md#L34) |
| #2514、#2698 | #2514 提到另一条同起点 mh-bucket 计算，未给出可确认的 PR。#2698 有 replay script 和回执，历史材料无可逐字录入的调用命令。 | [B10](../K01-B10/README.md#L39)、[B11](../K01-B11/README.md#L38) |
| #1053、#2301、#3155 | #1053 的 PR body 与 README 的计时读数不同。#2301 的引言和正式 one-sign 判据措辞不同。#3155 的冻结证明把继承的 covariance 适用域从旧祖先的 `0 < b < beta` 明确收窄至 `beta/2 < b < beta`，后续旧引用仍可见。 | [B24](../K01-B24/README.md#L59)、[B17](../K01-B17/README.md#L36)、[B22](../K01-B22/README.md#L62) |
| #439、#2018、#2886、#3198 | #439 的 seventh-transition 链接实际指向第六层 #410，#415 记第七层。#2018 的 README 早于更新的 PR body 和 focus receipt。#2886 记录 #2878/#2881 的 proof 措辞有差异，算术与回执一致。#3198 的 scratch 链接指向 #3185 的构造。 | [B26](../K01-B26/README.md#L61)、[B39](../K01-B39/README.md#L60)、[B30](../K01-B30/README.md#L35)、[B22](../K01-B22/README.md#L47) |

```text
=== TASK CARD ===
Task: K03a
Result (one sentence): 合并全部 3,734 条 pass-1 台账，登记 46 对 supersession 候选，以冻结脚本生成 432 条交叉核验样本。
Exact scope (which PRs or files, how many): 固定输入 5cfac47f3b4ca2f1bb84d39eb129c96f71a80fec 的 40 批 K01，覆盖全部 3,734 个 seed PR。
Validator result (errors / warnings): 0 errors / 142 dependency warnings（0 quote warnings）；--full 退出 0，--strict 退出 1。
Mismatches / failures / UNKNOWN items: 缺行与合并冲突各 0。#2926 有 1 条空白差异。#375 为唯一 UNKNOWN。待核的跨行关系及历史来源记录见上。
How to verify (one command): awk '/^```bash$/{run=1;next} /^```$/{run=0} run' analysis/consolidation/K03a/REPLAY.md | bash
Out-of-scope leads (at most 3 lines): W1 待核对 #1626/#1624、#3285/#3268 及 xsup_candidates.md。
=== END CARD ===
```
