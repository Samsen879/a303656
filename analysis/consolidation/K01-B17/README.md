# K01-B17 · H91 ledger pass 1

按冻结清单中的 PR 顺序逐条审核 B17。共 131 条，起于 #1959，止于 #2626。131 条的 `route` 均为 `H91`。保留全部 seed fields，并在 `evidence` 中记录引文及原始行号。冻结标签为 `consolidation-seed`，SHA 为 `0edeb6280e93a646435948b27e6ac60c786fc49a`。

## 精确计数

| 字段 | 分类与计数 |
|---|---|
| `status` | `SUPPORTING` 128，`SPINE_CANDIDATE` 3 |
| `claim_type` | `PROVED` 96，`FINITE` 29，`CONDITIONAL` 6 |
| `polarity` | `NEGATIVE` 107，`POSITIVE` 24 |
| `route_proposal` | 0 |
| Validator | 131 条，0 errors，0 warnings |

表中未列出的枚举值均为 0。历史 PR 所附的精确检查记为 `SELF_CHECK`。正文记载的 root replay 未单独视为 `INDEPENDENT_REPLAY`，因为没有对应的独立复验 PR 引用。本任务复验 ledger 和引文。

## SPINE_CANDIDATE

- #1968 给出 good-prime Fourier refinement 能区分的完整 address，并以实际同址分裂分量说明这类 refinement 的结构性上限。
- #2349 给出每个原生除数阶的 canonical scalar contraction，后续 exact order certificates 据此把目标 scalar membership 转为 `H_m=1`。
- #2605 将有理 moving offset 的存在性等价转为整数两平方判定，并排除整条指定 progression。#2610 的新 valuation gates 沿用这个等价关系。

## 可能的跨批替代

- #1989 may supersede #1985。前者以 regulator bound 和 Matveev 给出更强的同类 frozen-anchor cutoff。建议 K03 核对旧结论的覆盖范围及是否仍有论证依赖。

## 难判条目与范围

- #1959、#1964、#1967、#1968 给出了符号分配的定理和障碍。局部 CRT、exception-mass 界及同址反控都没有确定全局符号。#1964 的四块界和 #1967 的八块界约束不同，保留两行。
- #1975、#1989、#2019 将精确控制用于分析证明。#1975 和 #1989 只限 anchored square，#2019 没有算出新的统一数值阈值。#1989 和 #2019 的独立分析审核均待完成。
- #2026、#2028 明示依赖 #2022 的 quadratic spacing cutoff，记为 `CONDITIONAL`。#2039、#2244 的 conditional CRT 或 survival 指固定 base class 后的概率，具体规则和已核对的适用范围记为 `PROVED`。
- #2043 的二次指数逃过五个局部门，但 rational-coordinate identity 被另一项障碍排除。#2045、#2136、#2187、#2195、#2197、#2207 的结论分属常数域扩张、指定 cover 或 chart，均按各自范围记录。
- #2078 的高度比较由 #2082 用字面 `Z_2` 更正，原有冻结排除仍成立。#2082 新增 complementary inert divisor veto，保留对 #2078 的依赖。#2088 只处理 square-ratio 子族。
- #2211 是有限的 M5 countercontrol replay，其中 period lifting 给出指定无限子族上的赋值一。#2234、#2235、#2241 处理有限读数或面板限制。#2249、#2256 的正极限针对有限面板密度，#2261 的普通整数窗口结果需要所述 moving cutoff。#2314 的固定素数嵌套有 profinite 解，普通整数深度无界时没有共同见证。
- #2283、#2349、#2392、#2403、#2413、#2420 有 exact reductions 或有限 guard，即使完整 `H_B` 未定仍有可记录的数学主张。#2356 至 #2400 的具体 divisor certificates 按有限覆盖范围记账。#2406、#2449、#2476 的 adverse controls 或 matched-depth 规则不能外推为字面全阶排除。
- #2301 开头在列出相反 primary orientations 后称它们为同一 reciprocal branch，措辞不一致。按其明确的 one-sign 定理和复验记录为不兼容。
- #2411 是对字面整数 lift 的整轨道 veto，#2417 是辅助曲线的全地局部判据，两者适用对象不同。#2424、#2433 未完成残余因数分解或 rational Kummer 判定。#2442、#2466、#2479、#2482、#2497、#2504 限定了 graph、marked branch 或指定次数的有理函数恒等式。#2505 只排除 integral `tau`。#2512 的分母判据只同时处理 2 和分母素数。
- #2484、#2508、#2588 的 modular operators 使用指定输入。#2515 给出理论覆盖表，#2520 在 pure-order model 中给出下界并另验原生 order-221 情形。#2530 只给 ordinary binary Bézout multipliers 的输出下界。#2548、#2553 依赖已匹配的根及相应 lattice 或 row-span 假设。
- #2538 的计数是不同值的个数。#2539 只有右端点被判定，#2543 只排除两端同时平方。#2549 的几何判据成立，其数值界所需的小残余素因子尚未找到。#2555 排除旧 grid 的有理纵坐标，旧基点的模 `R` 开平方仍未定。#2562、#2563 的排除周期存在但未求出。
- #2569、#2607、#2611、#2617 的 coverage 计数属于 formal stock。#2617 包含并沿用 #2611 的两个 ratio cylinders。#2617 对 expanded-model bit budget 的讨论未由 42 个 gcd 复验确认。原生 all-top support 与完整 `H_B` 仍未定。
- #2578 的 clock 结论只适用于已知 prime component。#2586、#2590、#2593、#2598 依次处理原 fibre、old-gate 条件及额外必要条件的相对频率。`CONDITIONAL` 不用于 #2590 的旧门筛选，因为 clock coprimality 已有证书。#2605 的整段排除保留这些局部门通过率的原有含义。
- #2610 和 #2613 的 fractions 来自指定 valuation gates 在指数网格中的计数。#2616 排除明确的细化 residue class。#2620 和 #2624 证明 ordinary lift 的限制，#2626 完成指定有限范围的异常素数筛查，更大的 exceptional primes 仍开放。

所有条目均使用现有 `H91` route，无新增 route proposal。没有缺行。没有条目因主张无法确定而记为 `UNKNOWN`。表中所列的 `H_B`、第十个见证及 rational Kummer 等开放问题保留在相应行的 `notes`。

=== TASK CARD ===
Task: K01-B17
Result (one sentence): 完成 131 条 H91 pass-1 分类，3 条 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): 冻结 B17 的 131 个 PR，按清单顺序，编号范围 #1959 至 #2626。
Validator result (errors / warnings): 0 / 0。
Mismatches / failures / UNKNOWN items: 缺行 0，UNKNOWN 分类 0。#2078 的高度比较已由 #2082 更正，#2301 的开头措辞与正式判据不一致，#2549 的数值界仍缺小残余素因子。开放问题及其他范围见上文。
How to verify (one command): B17_SEED=analysis/consolidation/_seed; python3 -B "$B17_SEED/tools/validate_ledger.py" --seed "$B17_SEED/seed/ledger_seed.jsonl.xz" --digests "$B17_SEED/seed/digests.jsonl.xz" --batches "$B17_SEED/seed/batches.json" --batch B17 --repo . --strict analysis/consolidation/K01-B17/rows.jsonl
Out-of-scope leads (at most 3 lines): #1989 may supersede #1985，留待 K03 核对。
=== END CARD ===
