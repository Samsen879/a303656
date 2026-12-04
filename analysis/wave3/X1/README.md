# X1 · PR 引用闭包

按任务给定的 commit ancestry 规则，A 的闭包有 **6** 个 PR，B 和 C 各有 **3,713** 个 PR。B 与 C 的编号集合完全相同，只排除 #3 和 #10。A 包含 #166、#177、#197、#198、#208 和 #212。已核实的是引用图上的可达性。B 和 C 的最小证明依赖集仍为 **UNKNOWN**，因为共享基线链接就能给大批 PR 生成边。

| 锚点 | 闭包大小 | 起点 |
| --- | ---: | --- |
| A | 6 | #197、#208、#212 |
| B | 3,713 | #166、#2056、#2091 |
| C | 3,713 | #50，以及冻结 triage 目录引用的 3,671 个 PR |

C 的冻结目录在 L report 第 98 行和 triage packet README 第 41 行链接到同一个 commit `ba7f028bb7bad69885e34549969059c00487380b`。该 commit 是 3,670 个 PR head 的祖先。B 有可复核路径 #2056 → #1592 → #787 → #57 → #24 → #16。#16 新增的 `SOURCE_READING.md` 第 41 行链接到 commit `0200beede923c56e0284d9555c1dabaf91fa1755`，共有 3,705 个 PR head 含该 commit，其中包括 #16 自身。排除自环后，该引用从 #16 产生 3,704 条边。由这两处引用扩张已可看出，任务预期的小型审阅集合与指定口径不相符。

## 输入和计算口径

- GitHub 的 `main` 与 `wave3/integration` 在采集时均为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。2026-12-04 UTC 的 Git refs 广告有 3,712 个 PR heads。GitHub REST 的 38 页 `state=all` 共给出 3,715 个不同 PR，其中 3,664 个 open、51 个 closed。#1389、#2380 和 #2815 缺少通配符广告的 head ref，按 REST 返回的完整 SHA 取回，三者都纳入计算。其余 3,712 个 head 在两份清单中逐项吻合。若任务中的约 3,690 个 PR 是旧估计，本次以该冻结清单为准。
- 每个 PR 使用冻结的 REST base 和 head，在唯一的 merge base 与 head 间做 Git diff。新增以路径为单位，禁用 rename 检测，扫描字节按最终 head 的 blob 计。共扫描 21,405 个新增 Markdown 或 JSON 文件，合计 253,850,222 bytes。C 的固定目录另外扫描 31 个 Markdown 或 JSON 文件，合计 484,780 bytes。代码记录具体扩展名、匹配边界、编码和每条证据的位置。修改过的既有文件、PR body、评论、PDF、压缩档和代码文件在边检索范围之外。PR body 只用于查找明确的 supersession 声明。
- 扫描三类文本引用。数字引用只解析到快照里的本仓库 PR 编号。仓库内的 GitHub `tree`、`blob`、`commit` 链接将 4–40 位 hex 解析到冻结历史内的唯一 commit，再给每个包含该 commit 的 PR head 建边。路径引用按照 `analysis/…` 前缀匹配 PR 相对其 merge base 新增的目录，允许多个 owner。所有匹配按照原始文本提取，Markdown 和 JSON 的转义语法不作语义解释。路径证据确认目录归属；它只描述引用的文字关系。C 目录作为额外起点，单独记录从固定目录产生的证据。
- 图有 3,715 个 PR 节点、209,403 个唯一 PR 对、386,090 个至少支持一条边的证据位置。所有 PR 对去重并排除自环。C 固定目录的 3,671 条边不计入 PR 入度。正向遍历产生 `needed-*`，一个 PR 可属于多个闭包。其余标签按 supersession、Lean、index/audit、auxiliary 的顺序判断。Auxiliary 另要求 PR 没有指向任一锚点的有向路径。建议标签为 6 个 `needed-A|needed-B|needed-C`、3,707 个 `needed-B|needed-C`、#3 的 `index-or-audit`、#10 的 `auxiliary`。
- 所有 3,715 个 PR 的 diff 均完成，无超时及未解析的 PR 树。数字引用 #1、#2、#4 分别出现 4、5、1 次，冻结 PR 清单中无对应节点。两个 SHA 字面量共出现 42 次，在冻结的 PR head 和 C 锚点可达历史内没有匹配的 commit。完整字面量和次数见 `summary.json`。它们在快照外所指对象的状态为 **UNKNOWN**。
- `inputs.json.gz` 冻结所有 PR 的 title、创建时间、head、base、状态、body、通配符广告中的 head 和 38 页标准化输入的 SHA-256。 `refs_snapshot.tsv` 保留原 Git 广告。 `SHA256SUMS` 覆盖交付文件。GitHub 未发生写入。

## 入度最高的十个 PR

入度为不同 PR 引用来源的数量。并列按 PR 编号由小到大排列。

| PR | 入度 | 标题 |
| --- | ---: | --- |
| #213 | 147 | Certify a Pell family with nine positives and all 47 H91 negatives |
| #367 | 136 | Integrate weighted five-row certificate in all actual mod-216 slices |
| #217 | 121 | Transport seventh-order Hasse jets and lift all 1,331 native rank-zero roots |
| #3407 | 114 | D13: certify integer lifts in the five known quotients and synchronized genus-two chamber |
| #208 | 113 | Approximate real Gaussian representation counts by a growing finite profile |
| #787 | 110 | Index A303656 theorems, proof dependencies, and replay coverage |
| #3016 | 106 | A303656 D13: close the fixed-U j=9 (1,17) signed window |
| #553 | 101 | Identify the exact pi-over-two gap in native Boolean pair sieving |
| #2339 | 96 | Certify two original D=13 seven-row integers at distinct middle phases |
| #771 | 95 | Complete the thin index-12 fourteenth-lift census |

独立 verifier 按随机种子 `20261204` 重读 #2996、#2012、#36、#1448 和 #343，另外重读七个指定 PR、C 的固定目录和 B 的基线路径，逐一核对边与其证据。它也核对全部 PR 元数据、三个闭包、标签表及入度榜。详见 `REPLAY.md` 和 `verification.log`。

```text
=== TASK CARD ===
Task: X1 — Dependency closure of the swarm PRs
Result (one sentence): The frozen 3,715-PR citation graph yields A/B/C closures of 6/3,713/3,713, with B and C identical after expanding shared-ancestor links.
Exact scope of what was computed or checked: All captured PR base/head trees, 21,405 added Markdown/JSON files, 31 frozen C packet files, 209,403 unique PR-to-PR edges, and one label row per PR; independent replay of five sampled PRs, seven PR anchors and the C packet.
Mismatches / failures / UNKNOWN items: Three PR heads omitted from the wildcard advertisement were recovered by exact SHA. Three numeric tokens and two SHA tokens have no target in the frozen input. The requested reachability rule cannot identify a small B/C review set; minimal proof dependencies are UNKNOWN.
How to verify (one command): bash analysis/wave3/X1/unpack.sh && python3 analysis/wave3/X1/check_graph.py
Out-of-scope leads (at most 3 lines): None.
=== END CARD ===
```

GitHub 草稿将原始图 JSON 按 xz 压缩保存，并把原始冻结输入和大表打包。
先运行 `bash unpack.sh`，再运行 `python3 check_graph.py`。
原始图正文 SHA-256 与全部冻结输入的 SHA-256 均可独立检查。
