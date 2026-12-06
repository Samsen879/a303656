# K01-B27 · Ledger pass 1

按冻结种子 `0edeb6280e93a646435948b27e6ac60c786fc49a` 的 B27 顺序逐条判定 93 个 PR，范围从 #652 到 #3260，以冻结清单为准。账本保留原 seed fields。对 digest 未收录的引文，用对应冻结 head 的 Git 对象核对。分类记录历史 PR 的主张、适用域和证据；复验字段记录历史 PR 中可定位的检查。

| 字段 | 分类 | 条数 |
| --- | --- | ---: |
| status | SUPPORTING | 92 |
| status | INFRA | 1 |
| claim_type | FINITE | 92 |
| claim_type | NONE | 1 |
| polarity | NEUTRAL | 65 |
| polarity | NEGATIVE | 28 |

其余 status、claim_type 和 polarity 的计数均为 0。Route 为 92 条 `PADIC_LIFTS` 和 1 条 `META`。12 条 `INDEPENDENT_REPLAY` 有独立 PR 引用，80 条 `SELF_CHECK` 来自原提交的 checker，1 条 `NONE` 是审计记录。纯计数和混合结果通常记为 `NEUTRAL`；主张为灭绝、否决或 transport 模型反例的条目记为 `NEGATIVE`。

## SPINE_CANDIDATE

0 条。#663、#693、#835、#1040、#1189、#1312 完成了各自的有限覆盖，依据各自的原文，适用域分别是具体 frozen seed、gauge、key family 或指定 chart。它们在本批记为 `SUPPORTING`。

## 跨批替换线索

无可定位的疑似跨批替换。#3260 的路径勘误、#701 的旧表说明和 #1175 的 fingerprint 更正已分别记录。`supersedes`、`superseded_by`、`duplicate_of`、`drift_ref` 均无登记。

## Route proposals

0 条。#3260 的主要工作是历史证书审计，归入 `META`。

## 判定边界与问题

| PR | 核对结果 |
| --- | --- |
| #663 | 账本按完整原坐标区分 parent 与 child。`depends_on_prs` 在 12 项上限内记录直接覆盖证书和关键分支。 |
| #666、#672、#693 | #202 只提供 subbranch；#666 与 #345 的交点按完整坐标只计一次。#693 的 `audit76.py` 是文档中的别名，提交文件为 `audit.py`。#3260 对 #693 做了 histogram readback。 |
| #696、#701、#708 | #701 说明 #696 旧表的三个 rank-zero multiplicities 应为 (p^{13},22p^{12},p^{14})。冻结 #696 已显示这三个值，原总数使用了这些值。#708 重建并匹配修正后的 #701 digest。 |
| #749、#756 | 原文将发布脚本和旧 inline sketch 区分开来。#756 的完整 census 仅覆盖 index 12，index 14 只核验一个 subblock 的否决。 |
| #760 | 两条完整首位线中，一条已在 p12 为空；其余五项是独立单点纤维。原文另外给出十一父点总数的上下界。 |
| #771 | #3260 确认旧 README 的 `p14.py` 入口在冻结 head 失效，已提交入口为 `fourteenth.py`。 |
| #785 | 新直接 replay 覆盖十一条 non-thin parent，完整计数使用 #771 的三个 thin parent。合并 fingerprint 来自原文所列独立执行。 |
| #800、#812 | #800 只覆盖指定 first-digit line 和两条控制。#812 的 Smith/carry replay 更正了高精度 dot product，三球灭绝的范围是三个 mod-(11^7) 原坐标球。 |
| #814、#839、#845、#880、#893 | #814 兼有 precision lemma 和有限 chart census，按 census 归类。#845 复用 #839 的交点计数。#880 闭合一张 source chart，#893 在同一首位键下数得 211 张 chart，并推进另一张。 |
| #846 | p12 的 (j=9) 缺额和 p13 的 (j=2) 增量是两个不同现象，账本分别记录。 |
| #876 | 新层的截面正规修正出现二次反馈，原文记录旧的一阶更新触发断言。 |
| #911、#928、#934、#951 | 同一首位键的 (11+200) chart 分类互不相交。#934 和 #951 分别否决补集中的 4 和 196 张 chart。 |
| #979、#986、#993、#998 | #979 的反控属于 K5(0)，#986 对真实 K9(0) 给出不同的物理键。#993 需要 relabeling；#998 的二次插值反例和十一键 row-15 readout 分别记录。 |
| #1030、#1035、#1040 | 两槽标签在迁移时碰撞，三槽标签解决指定键的配对。#1035 的 p15 结果是同一块中的两个原坐标控制，#1040 的完整汇总只计 K9 的 p14。 |
| #1049、#1058、#1061、#1106 | Reader 适用域与新完成的 chart census 分开。#1061 加入两张 quartic chart 闭合 K5(0)。#1106 对 K5(8) 的 (200+11) chart 去重。 |
| #1111、#1175 | #1111 的 mixed-precision readback 区分 (RJmod p^9) 与 (pRJmod p^{10})。#1175 更正一个被 monomial index `1` 覆盖的 K5(4) fingerprint，根数与祖先地址吻合。p8 碰撞发生于 unit chart；限制到真 p14 根时的最短前缀仍待判定。 |
| #1118、#1134 | #1118 完成 K5(8) 的 p15，K5(5) 仅覆盖两个祖系。#1134 补齐 K5(5) 剩余 189 张 chart，沿用先前的例外计数。 |
| #1187、#1194、#1199、#1208 | Quintic carry 影响真实交点。#1199 反驳 shear 参数的线性外推。#1208 的有限 normal form 每张 chart 只取一个 physical corner ball。 |
| #1216、#1219、#1223、#1225 | Simple 与 double branch 的 input precision 适用条件不同。#1223 的 veto 覆盖三个 double branches；#1225 补齐两个 simple branches 后给出十一球的最早统一灭绝层。 |
| #1233、#1257、#1258、#1278、#1293、#1312 | 商地址、物理键、原坐标根数分别记录。#1257 的 20 个 ordinary address 对应 10 个 disjoint coset；#1278 的 ordinary replay 以参数证书覆盖全域，逐原式检查代表点。#1312 第七张 chart 缺 112 个 ambient key，其中 90 个是 zero address，22 个是 ordinary address。 |
| #1308、#1313、#1319、#1324 | 同一 K5(9) gauge 内依次扩大到单键、displacement line 和一个完整 zero address。Row-29 carry 随键变化。 |
| #3260 | Digest 无 main_doc，按冻结 head 读取 `HISTORICAL.txt`。#367 是数值复验；#356 是有限物理重建和收据认证；#693 和 native corner search 的验证等级沿用原证据。 |

=== TASK CARD ===
Task: K01-B27
Result (one sentence): 完成冻结批次 B27 的 93 条 ledger pass 1 分类。
Exact scope (which PRs or files, how many): 冻结 B27 清单的 93 个 PR，#652 至 #3260；本任务目录下的四件产物。
Validator result (errors / warnings): 0 / 0（strict）。
Mismatches / failures / UNKNOWN items: 缺行 0；UNKNOWN 0；历史证据的路径和 fingerprint 更正见上表。
How to verify (one command): `S=analysis/consolidation/_seed PYTHONDONTWRITEBYTECODE=1 bash -c 'python3 "$S/tools/validate_ledger.py" --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" --batches "$S/seed/batches.json" --batch B27 --repo . --strict analysis/consolidation/K01-B27/rows.jsonl'`。干净 checkout 的 ref 准备步骤见 REPLAY.md。
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
