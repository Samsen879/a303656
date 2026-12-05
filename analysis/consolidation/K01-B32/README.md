# K01-B32 · Ledger pass 1

按冻结的 `B32` 清单逐条读取并分类，共 111 个 PR、357 条逐字引文。种子提交为 `0edeb6280e93a646435948b27e6ac60c786fc49a`，工作分支从 `consolidation/integration` 的 `664e20228a2380a40df3bd47b4452e0848481521` 起步。每行保留全部 seed fields。需要 digest 之外引文的 5 个 PR 通过冻结 head 核对。严格 ledger validator 通过，0 错误、0 警告。文中提到的历史 checker 按原 PR 记录，本任务复验交付文件、批次覆盖和引文。

| 字段 | 值 | 条数 |
| --- | --- | ---: |
| status | SUPPORTING | 106 |
| status | SPINE_CANDIDATE | 5 |
| claim_type | PROVED | 69 |
| claim_type | FINITE | 40 |
| claim_type | CONDITIONAL | 2 |
| polarity | POSITIVE | 71 |
| polarity | NEGATIVE | 39 |
| polarity | NEUTRAL | 1 |

上表三个字段各自合计 111 条，未列值均为 0。

## SPINE_CANDIDATE

- #143 证明 zero-avoiding inert primes 的完整判据和自然密度 `97/312`，是 #144 精度预算的输入。
- #256 给出固定 `θ>1` 时实际 switched quotient mean 的匹配上下渐近，确立了该参数区间的完整均值。
- #273 在 `θ=1/2` 及更小的固定正指数处闭合实际均值和积分，与前序区间衔接。
- #303 用同一 original-row certificate 覆盖 11 个指定 native graph regions，完成这些区域的第十层闭合。
- #331 给出本批最大的 all-phase 固定共同 CRT 面板，覆盖 `348,498` 行，并被 #335、#338 和 #341 的分支证书使用。

## 疑似跨批替换

- #303 may supersede #298。#303 点名 `α=4` 的旧闭合并在 all-eleven checker 中复验。两者完整区域是否一致留给 K03 核对。

## Route proposals

本批 0 条 `route_proposal`。六个已用 route 是 `NATIVE_MISC` 47、`TRANSFER_DENSITY` 19、`PADIC_LIFTS` 17、`LOCAL_POSITIVITY` 16、`ALGEBRAIC` 11、`POINTWISE` 1。

## 判定边界与问题

- #73、#74、#80 涉及构造何种 modular obstruction。#73 否定显式 separator 列举的统一宽度界。#74 的任意规模结论使用 coarse pins 及可变奇中心赋值。#80 的全覆盖是有限中心证书，固定单一 orbit 的失败另有证明。
- #85、#90 的主结论缩减 ordinary-height 搜索范围，取 `POSITIVE`。#100 有独立的新反控，对另一目标出现三素数永久覆盖的受限 phase，取 `NEGATIVE`。#109 用完整有限筛查及真实 norm identities 缩小首个 norm 的候选范围，取 `POSITIVE`。
- #118、#125、#139、#149 的推进分别是 residue image、有限 mesh、可增长的旋转库和两个实际 critical clusters。#125 的冻结第 17 层及 #139 的固定 carrier 各有局部失败控制。
- #137、#144、#146 给出 exact panel 丢失 norm 信息的反例。#146 的两个目标 mod 8 不同。#148 的两惯性见证预算排除短的统一 CRT stride，保留特殊放置目标的可能。#154 的 singleton 只确定通过 2539 的原始窗口，最小 cutoff 与固定 mod 8 的 883 问题仍开放。#157 证明 CRT completion 的存在，未决定 norm rank。
- #141、#147 的 scalar tail 和 graph corollary 范围不同。#147 加强 scalar tail，#141 另给 graph 应用。
- #145 的 two-axis 恢复与单轴反例同存，主结论是较小证书族失败。#151、#155、#161、#167 记录受限地址或标签候选的证书失败。#155 仍只能把原始 general phase minimum 缩至 `{7,19}`，其中 rank 7 未决。
- #152、#333 归 `CONDITIONAL`。前者依赖每行的 modular norm certificate 与联合菜单条件，后者依赖停止后已认证的线性 tail variance 界。#333 的改进只是 local zero-event ceiling。
- #168 重算确实排除冻结的 66 个 octic representatives，归 `NEGATIVE`。低次数余类和完整 D16/e8 closure 仍开放。#171、#186 给出可复用的精确计数 reduction。#190 的主产物是两个固定目标的 survivor census，归 `NEUTRAL`。#192 排除的是 common dense-grid 设计中的低成本权衡。
- #172 的全体有限 source-set Hall 界属 `PROVED`。#180 的精确反例否定另一个窗口 tripling 界。#194 主结果是在长度 26 以内证明 sharp 下界，长度 27 的失败给出适用边界。
- #181、#187、#199、#203、#209、#210、#211、#235 的 Gaussian 或 orthogonal-lattice 结果均未解决原始 rank 7。#199、#209 的 bounded compression stop 只约束指定 witness。#235 的 dyadic STOP 只约束指定 witness 与 axis。
- #182 的下界是 512 行的 forcing-modulus 成本。#183、#201、#221 的 eventual bounds 约束 free-phase cover。#201 重用 #183 的权重。#221 加强 log-product 常数并给出显式的充分阈值。#228 的 transport 用不同目标构造证书。#230 的原生反控排除单素数同时见证三条对角标签及只检查 coarse divisibility 的做法。
- #185、#193、#200、#204、#220 均证明明确 panel 范围内的 local avoidance。#193 单独处理 complement。#200、#204 要求同一对指数通过已接合的行。#226、#231、#233 只给各自 subpanel 的 exponent window。#233 使用并加强 #226 的 746-row 结果，#226 的 14-row 与 frozen-fibre 结果仍独立。
- #206、#207 分别证明 band law 与 distinct-shift reduction，真实 signed mean cancellation 仍开放。#215 修正 Euler comparison 为常数因子上界，其精确反控显示 conditional variance 不必单调。#225 是固定 odd depth 的 dyadic reduction。#227 给出 ternary gate，并证明整个 exhausting chain 无统一固定 ternary depth。
- #241 的 `π/2` 限制属于指定 sieve 类的 CRT 主项。#244 证明指定 prime rectangle 的 signed remainder cancellation。#248 改善同一低 sieve level 的系数。#251、#254 的方向来自 actual quotient 偏离 CRT 模型。#256、#262、#264、#267、#273 的结论分别覆盖各自 quotient 参数区间，均未给出更好的完整 two-square correlation constant。
- #250、#252、#255、#258、#260、#263 给出带真实 square anchors 的构造或有效 reduction。#260、#263 的反向界依赖 neutralized-axis 或指定 menu。#268 的联合 digit pairs 反例直接否定单轴投影足以判定双轴菜单的办法，归 `NEGATIVE`。
- #176、#179、#188、#196、#219、#240、#243、#245、#253 的 lift 结论各有固定 precision 和坐标范围。#196 的 naive row elimination 反例、#219 的旧 quotient split、#245 的固定输出 frame 次数下界归 `NEGATIVE`。#253 的正向主结论是两个实际 Jacobian images 之间的 carry transport。
- #257、#261、#303 的原始方程否定证书只关涉指定 graph regions。#265、#269 给出 support 或 degree 检验。#272、#274 否定只用 physical root evaluations 判定 coefficient ideal 的方法。#280 给出保留最小 dual support 的 affine quotient，同时检查了 ambient Newton 交集的 false positive。
- #239、#246、#259、#270 的共同前沿递进使用前序 restoration 和 proof inputs，保留为 `SUPPORTING`。各自的最优性只在给定 ledger 或 tree 内成立。#335、#338、#341 的 fixed-68 推进只覆盖指定 branch 或 phase，all-phase 证书仍是 #331 的 fixed 67。#338 还列出九个当前证书未通过的 leaves。

```text
=== TASK CARD ===
Task: K01-B32
Result (one sentence): 已按冻结证据完成 B32 的 111 行 pass-1 分类。
Exact scope (which PRs or files, how many): B32 清单中的 111 个 PR，共四个交付文件。
Validator result (errors / warnings): 0 / 0
Mismatches / failures / UNKNOWN items: 0 缺行、0 UNKNOWN 主分类。原始 rank 7、883 面板保留 mod 8 时的无限秩，以及全相位 fixed 68 仍未决。
How to verify (one command): PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B32 --repo . --strict analysis/consolidation/K01-B32/rows.jsonl
Out-of-scope leads (at most 3 lines):
#303 may supersede #298，供 K03 核对指定 α=4 区域的覆盖关系。
=== END CARD ===
```
