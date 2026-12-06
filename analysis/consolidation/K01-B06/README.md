# K01-B06 第一轮 ledger

在 `Samsen879/a303656` 的 `consolidation/K01-B06` 工作分支完成 B06 的 59 条 ledger row。起点是 `consolidation/integration` 的固定 commit `0edeb6280e93a646435948b27e6ac60c786fc49a`。按 seed 批次顺序保留所有 seed fields，逐条记录主张、适用范围、依赖与证据。补读了 digest 截断后会改变分类或结论范围的 pinned head。数学结论及数值取自 PR，validator 检查的是 ledger 和引文。

## 分类计数

| 字段 | 非零计数 |
|---|---|
| `status` | `SUPPORTING` 50，`SPINE_CANDIDATE` 7，`SUPERSEDED` 2 |
| `claim_type` | `PROVED` 48，`FINITE` 11 |
| `polarity` | `POSITIVE` 43，`NEGATIVE` 9，`NEUTRAL` 7 |
| `route` | `TRANSFER_DENSITY` 49，`NATIVE_MISC` 3，`ALGEBRAIC` 3，`PELL_JR` 2，`POINTWISE` 1，`LOCAL_POSITIVITY` 1 |

`route_proposal` 共 0 项。

## SPINE_CANDIDATE

- #166 提供 #212 明确引用的 squarefree terminal zero-mass certificate，包括有限 inverse moment 和无限 tail。
- #197 提供 #208 计算真实窗口 mean-square 极限所需的 Gaussian second moment。
- #208 将实际加权计数与增长的 finite profile 联系起来，是 #212 的 transfer 输入。
- #212 证明 squarefree zero event 到实际整数例外密度的 transfer，后续 ppm 证书沿用这一步。
- #238 的五行 phase selector、条件 inverse moment 和 additive tail ledger 是 #326、#327 及后续 refinements 的共同输入。
- #326 给出 #327 明确使用的逐行 additive tail ledger，使 fresh-row 替换可以按已认证上界扣减。
- #327 的 mixed multiplicative-linear tail 用于 #336、#340，并位于 seed 指明的 #2056 定量链上。

## Supersession

批内记录了两处替换。#326 全面重算 #238 的 finite tail，覆盖 #319 的单行改进并提供更强的同范围上界。#340 在每个实际 seed 上以五行 factor 替换 #336 的两行 factor。#367 在每个 seed 仍使用 #340 的 capacity certificate 作为一个候选，因此 ledger 记录其对 #340 的依赖。

跨批待 K03 核对。

- #2056 may supersede #367。seed 确认整体 ppm 界更强，仍需比对逐切片范围以及是否复用 #367 的证书。
- #104 修正 #86 的两条短区间 parity 条目，同时沿用其原指数窗。把修正记在 `defects`，整篇 PR 的替换关系留给 K03。

## 边界判断与问题

| PR | 分类理由或源文本问题 |
|---|---|
| #63 | exceptional fraction 针对固定 chart 的 valuation-one 局部 obstruction，归入 `NATIVE_MISC`。 |
| #67、#82 | digest 开头分别只覆盖纯 3 因子和 mod 8。pinned head 的后续段落分别给出混合因子的 `a ≤ 3/4` 结论和任意固定 modulus 的 common-exponent feasibility criterion。 |
| #71、#77 | `PROVED` 对应有证明的 scoped reductions。#71 的首占据计数和足够大的 lifted pair 子族待定。#77 末段证明单尺度 full-log 等价，增长模数的算术计数仍缺。 |
| #104、#107、#112、#114、#120、#133 | 区分 weighted 与 squarefree-core 两条阈值，保留复用的 phase、sieve 和 disk estimates。#104 修正 #86 在 `b = 2, 4 mod 216` 的 parity 条目。#120 的端点有 matching-round 损失。#133 改善窗口和匹配强度，作为同子线的 `SUPPORTING`。 |
| #160 | `FINITE`。旧 strict cap 1098 在 `n = 3379129346` 失败，PR 在完整范围给出最优 cap 7858。两套引擎和 verifier 同属该 PR，记 `SELF_CHECK`。 |
| #170、#184 | #170 的 `LOCAL_POSITIVITY` 只覆盖限制后的 unbounded subpanel。#184 的 `FINITE` 来自对周期 masks 的穷举，结论对窗口起点一致成立，长度 91 的候选是否实现仍开放。 |
| #198、#218、#229 | #198 证明 indicator 上下界及 variance 等价式。#218 证明共享目标的 covariance bound。#229 证明对齐、密度和必要条件，所选相位对的 common-zero limit 是否为零仍待定。 |
| #216、#222、#316 | #222 的 624 ppm 是总体上界，单切片 ceiling 单独登记。#316 的反例针对 prior collision 对任意旧支持的替换，另有一个指定实际目标类的合法 tail bound。 |
| #319、#326、#327 | #319 的单行结果被 #326 更强的同范围证书替换。#326 关于 `p = 45127` 的正文控制值与 replay 段及 log 的修正值冲突，已记入 `defects`。#327 的计算使用 #326 的认证 ledger。 |
| #336、#337、#340、#360、#367 | 两行与五行证书重叠，替换一次。#337 和 #360 分别证明 projection 和压缩结果，#360 的主结果记 `NEUTRAL`。#367 给出更强的中间 ppm ceiling，保留对 #340、#357 和 #360 的依赖。 |
| #374、#376、#380、#382 | 显式均值、Haar energy tail、误差参数化 transfer 和 signed remainder barrier 是不同主张。#382 的加权模型限于单圆盘输入。该组 PR 没有给出 uniform 数值 onset。 |
| #386、#389、#393 | `FINITE` 对应实际窗口与指定模数。#386 的端点裁切改变符号。#389 的 marginal product 有明确反控。#393 含通用稀疏 enclosure 和指定大模数的实例。 |
| #405、#409、#414、#418 | `PROVED` 对应分组、容量和 transport 的一般判据。实际误差区间是有限测试，先验和后验使用不同数据。 |
| #406、#408、#489、#493、#497 | Gaussian distance、square classes 和 Kummer criterion 归入 `ALGEBRAIC`，negative Pell 与 orbit phase obstruction 归入 `PELL_JR`。有限局部 controls 与无界子族的排除分开表述。 |
| #424、#429、#434、#438、#443 | 区分到 71 的精确 prefix、1913 行的 marginal barrier 以及后续直接有限窗口 transfer。#429 的反控保留在 ledger，#434 使用额外 overlap 信息后越过该障碍。 |
| #473、#478 | 按标签层的 exact digit grouping 归入 `NATIVE_MISC`，逐条注明盒误差、depth 和共同指数的范围。 |
| #492、#496、#501 | 区分小画像界、split-phase discrepancy floor 和有限窗口能量排序。#492 的 223 改善 triangle absorption 的 252，旧 cutoff 已有 221。#501 的 106 是能量上界，实际遍历得到 0 个例外。 |

本批使用与 frozen seed 相同的 GitHub noreply 提交身份，提交范围为上述四个交付文件。

```text
=== TASK CARD ===
Task: K01-B06
Result (one sentence): 完成 B06 全部 59 个 PR 的 pass-1 ledger 和复验材料。
Exact scope (which PRs or files, how many): seed 批次 B06 的全部 59 个 PR（#63 至 #501，按 batches.json 的指定集合），新增 rows.jsonl、README.md、REPLAY.md、SHA256SUMS 四个文件。
Validator result (errors / warnings): 0 / 0（59 rows，strict）。
Mismatches / failures / UNKNOWN items: 缺行 0，UNKNOWN 0，schema 与 validator 无分歧。源文问题记于 #104、#160、#326 的 defects。
How to verify (one command): 先按 REPLAY.md 获取 5 个引文所需的 pinned heads，再从仓库根目录运行 `python3 -B analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B06 --repo . --strict analysis/consolidation/K01-B06/rows.jsonl`。
Out-of-scope leads (at most 3 lines): K03 核对 #2056 与 #367 的逐切片范围和证书依赖。
=== END CARD ===
```
