# K03b 交叉核验一致性与 W1 packets

起始 HEAD 和远端 `consolidation/integration` 均核对为 `2bddab104dbc33f01d9dfac3511beef91771b8cc`。`_seed` 与种子提交 `0edeb6280e93a646435948b27e6ac60c786fc49a` 一致。`K03a`、`_seed` 与四份 `K02` 输入的 SHA-256 清单均通过。

| 冻结分片 | 分配 ID | pass-2 行 | 缺失 / 多余 / 重复 |
| --- | ---: | ---: | --- |
| P1 | 108 | 108 | 0 / 0 / 0 |
| P2 | 108 | 108 | 0 / 0 / 0 |
| P3 | 108 | 108 | 0 / 0 / 0 |
| P4 | 108 | 108 | 0 / 0 / 0 |
| 总体 | 432 | 432 | 0 / 0 / 0 |

四份 [冻结分配](../K03a/crosscheck_parts.json) 分别逐 ID 对合，分片间无重叠。全部 432 个 ID 在 pass 1 和冻结 digest 中均有记录。两遍样本的 `claim_type=UNKNOWN` 各为 0；完整 pass-1 台账的 #375 在样本之外。

这是富集样本。按 pass-1 状态全纳入 114 条 `SPINE_CANDIDATE` 和 28 条 `SUPERSEDED`。当时 `DUPLICATE` 与 `DRIFT` 各为 0。另从其余各 route 按冻结规则抽取共 290 条，使用 seed `20261205`、rate `0.08` 及逐 route 最少 3 条的规则，受各 route 剩余行数上限约束。下列分数衡量这 432 条的复核一致性，样本比例不可外推至 3,734 条全台账。

## 字段及 route 一致性

冻结 `agreement.py` 产出 [agreement.json](agreement.json) 和 [disputes.jsonl](disputes.jsonl)。按 pass-1 的 `route` 分组。每格为相同标签的行数 / 实际比较行数。两项 mean Jaccard 都对 432 对记录求平均，两侧集合皆空时该对记为 1。

<!-- agreement:start -->
| pass-1 route | 比较行数 | `route` | `status` | `claim_type` | `polarity` |
| --- | ---: | ---: | ---: | ---: | ---: |
| 总体 | 432 | 375/432 | 297/432 | 398/432 | 350/432 |
| ALGEBRAIC | 24 | 15/24 | 19/24 | 21/24 | 17/24 |
| BOOLEAN_SIEVE | 30 | 28/30 | 22/30 | 30/30 | 27/30 |
| CLASS8_Q4 | 11 | 9/11 | 8/11 | 10/11 | 11/11 |
| D13 | 40 | 40/40 | 31/40 | 36/40 | 27/40 |
| EARLY_PHASES | 8 | 8/8 | 3/8 | 8/8 | 5/8 |
| GAP24 | 22 | 22/22 | 13/22 | 22/22 | 21/22 |
| H91 | 58 | 53/58 | 44/58 | 55/58 | 46/58 |
| LEAN | 18 | 18/18 | 15/18 | 17/18 | 10/18 |
| LOCAL_POSITIVITY | 13 | 10/13 | 8/13 | 11/13 | 13/13 |
| META | 10 | 7/10 | 8/10 | 8/10 | 10/10 |
| NATIVE_MISC | 25 | 16/25 | 24/25 | 23/25 | 20/25 |
| N_SERIES | 4 | 4/4 | 3/4 | 2/4 | 3/4 |
| OTHER | 3 | 0/3 | 3/3 | 3/3 | 2/3 |
| PADIC_LIFTS | 24 | 23/24 | 19/24 | 22/24 | 12/24 |
| PELL_JR | 19 | 17/19 | 14/19 | 19/19 | 14/19 |
| POINTWISE | 8 | 4/8 | 5/8 | 8/8 | 6/8 |
| RANK7 | 30 | 29/30 | 20/30 | 26/30 | 25/30 |
| TOOLING | 3 | 3/3 | 3/3 | 3/3 | 3/3 |
| TRANSFER_DENSITY | 82 | 69/82 | 35/82 | 74/82 | 78/82 |

- `depends_on_prs` mean Jaccard 为 `1080637/1572480`（冻结脚本显示 `0.6872`）。
- `supersedes` mean Jaccard 为 `1063/1080`（冻结脚本显示 `0.9843`）。

### re-run candidates

- 总体触发 `< 0.80` 阈值，`status` 一致数为 **297/432**。
- `GAP24` 的 `status` 一致数为 **13/22**。
- `LOCAL_POSITIVITY` 的 `status` 一致数为 **8/13**。
- `RANK7` 的 `status` 一致数为 **20/30**。
- `TRANSFER_DENSITY` 的 `status` 一致数为 **35/82**。
<!-- agreement:end -->

逐 route 条件为至少 10 行且 `status` 一致性低于 `0.70`。`EARLY_PHASES`（3/8）和 `POINTWISE`（5/8）低于比例阈值，各自的比较行数小于 10。是否重跑对应 K01 批次由 Root 在 G1 决定。

## W1 packets

四字段至少一项不同的共有 **251/432** 条。其中 **107/251** 条的 `SPINE_CANDIDATE` 归属不同。依赖与 supersession 集合仅进入冻结统计的 Jaccard 比较。JSONL 保留冻结脚本的 PR 编号升序。普通 packet 先列 spine 分歧，两组内各按 PR 编号升序。正文摘录与双方引文来自冻结 digest 和固定台账。supersession packet 保留 K03a 的 46 对候选的原顺序、固定 head 链接及原文。K01 相对链接按 packet 目录深度更新。

| Packet | 条目数 | Spine disputes |
| --- | ---: | ---: |
| [W1_packet_01](packets/W1_packet_01.md) | 25 | 25 |
| [W1_packet_02](packets/W1_packet_02.md) | 25 | 25 |
| [W1_packet_03](packets/W1_packet_03.md) | 25 | 25 |
| [W1_packet_04](packets/W1_packet_04.md) | 25 | 25 |
| [W1_packet_05](packets/W1_packet_05.md) | 25 | 7 |
| [W1_packet_06](packets/W1_packet_06.md) | 25 | 0 |
| [W1_packet_07](packets/W1_packet_07.md) | 25 | 0 |
| [W1_packet_08](packets/W1_packet_08.md) | 25 | 0 |
| [W1_packet_09](packets/W1_packet_09.md) | 25 | 0 |
| [W1_packet_10](packets/W1_packet_10.md) | 25 | 0 |
| [W1_packet_11](packets/W1_packet_11.md) | 1 | 0 |
| [W1_xsup_01](packets/W1_xsup_01.md) | 25 对候选 | — |
| [W1_xsup_02](packets/W1_xsup_02.md) | 21 对候选 | — |

## Validator 与机械审计

四份 pass-2 文件分别通过 `--strict --repo .`，合计 0 errors、0 warnings。完整 pass-1 台账通过 `--full --repo .`，0 errors、0 quote warnings，142 条 `SPINE_CANDIDATE` 指向 `SUPPORTING` 的依赖警告，与 K03a 的报告逐字节相同。冻结 validator 在 #2926 的引文上沿用其空白归一化规则。

[SUPPORTING_AUDIT.md](SUPPORTING_AUDIT.md) 逐条核对警告边在普通 packet 中的覆盖，138 条出现在来源 PR 的 pass-1 依赖列表，余 4 条。对争议标签、候选 supersession 和警告边的判断交由 W1。

```text
=== TASK CARD ===
Task: K03b
Result (one sentence): 对合 432 个 PR，生成冻结一致性统计和 251 条分歧的 11 份 W1 packets，另打包 46 对 supersession 候选并记录 142 条依赖警告的覆盖。
Exact scope (which PRs or files, how many): 固定 integration 提交 2bddab104dbc33f01d9dfac3511beef91771b8cc 的 K03a 与 K02-P1 至 P4；文件均在 analysis/consolidation/K03b/。
Validator result (errors / warnings): pass 2 为 0 errors / 0 warnings；pass 1 为 0 errors / 142 dependency warnings（0 quote warnings）。
Mismatches / failures / UNKNOWN items: 缺失、多余、重复 ID 均为 0；样本两遍 UNKNOWN 均为 0；251 条分歧含 107 条 spine 分歧，总体及 4 个 route 触发 status 阈值。
How to verify (one command): awk '/^```bash$/{run=1;next} /^```$/{run=0} run' analysis/consolidation/K03b/REPLAY.md | bash
Out-of-scope leads (at most 3 lines): G1 决定是否重跑。W1 裁决分歧、46 对 supersession 候选及依赖警告，其中 4 条警告边未出现在普通 packets。
=== END CARD ===
```
