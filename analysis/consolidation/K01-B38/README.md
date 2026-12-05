# K01-B38 · B38 ledger pass 1

逐条分类冻结 B38 的 130 个 PR，按原顺序写入 `rows.jsonl`。冻结 seed 为 `0edeb6280e93a646435948b27e6ac60c786fc49a`，工作分支基点为 `consolidation/integration` 的 `a61c4c09abfd234bd49826b9778d5ca9a649ef7e`。分类使用本批 digest 及必要的冻结 PR 文件。严格校验得到 **0 errors、0 warnings**。其中 5 条引文由 #49、#62、#84 的对应 head 复核，完整命令及 SHA 见 [REPLAY.md](REPLAY.md)。

| 字段 | 分类与条数 |
| --- | --- |
| `status` | `SUPPORTING` 123，`SPINE_CANDIDATE` 5，`ABANDONED` 1，`INFRA` 1，`SUPERSEDED` 0，`DUPLICATE` 0，`DRIFT` 0 |
| `claim_type` | `PROVED` 102，`FINITE` 24，`CONDITIONAL` 2，`UNKNOWN` 1，`NONE` 1，`OBSERVATIONAL` 0，`HEURISTIC` 0 |
| `polarity` | `POSITIVE` 77，`NEGATIVE` 48，`NEUTRAL` 5 |

## SPINE_CANDIDATE

- #47 在任意固定有限个独立 two-square conic 的 full product 上封闭了产生额外 monic linear residual 的 rational fusion 方法。
- #135 给出本批最强的 uniform primitive dyadic menu 长度指数 $136/365+\varepsilon$，并使用 #119 的 gcd tail。
- #321 完成 180 个原始分支的 66-row common-parent certificate，覆盖 348,511 行中的 348,497 行，且保有联合 5/29 条件。
- #488 在实际 mod-216 切片上转移完整 normalized inert profile，适用于相差固定幂次的移动截点。
- #503 在本批同一 deterministic CRT certificate 模型中给出 $5/3$ 指数下最强的 almost-all modulus loss term。

## 跨批替换线索

- #166 may supersede #158（#178 第 46–51 行明确指出 F19 旧 cutoff 已被替换，#178 的 incidence bound 仍可单独使用）。
- #379 may supersede #375（仅核对 `k=14809874775616` 的 offset-9 literal trial；#381 第 44 行提供 valuation-one 线索）。

## Route proposals

0 条。已有 taxonomy 覆盖本批各条目的主结论。

## 边界判定与待解项

- #49 以新的 almost-all synthesis 为主，joint-Wieferich 素数总数上界仍是假设。A2、V、C22 的 component reviews 与合成结论的复核范围分别记在证据和备注中。
- #62 后半部使用 weighted sieve 达到 positive lower density。第二个表达式是 signed identity，所以只计一个正表示。
- #65 主结果是 sub-square-root screen 的零密度限制。平方根阈值恢复的是 residual recognition。
- #66 主结果是可复验的七素数 deletion-minimal 反例。Helly 上界随 panel 变化，普通高度 coverage 另属一问。
- #69 主结果是 225 个 allocation 中唯一成功的明确 target，两素数角覆盖上界另有固定预算条件。
- #70 forest message 是可行性 reduction，逐边可行性的反例记录为辅助结果。
- #76 effective mesh 已证明，critical $K^{-2}$ asymptotic 仍开。有限 resonance 只限制 K703 的 uniform coverage。
- #84 区分 all-distinct power-law construction、重复坐标模板和原 offsets 的 affine obstruction。
- #87 主结果构造一条 genuinely mixed edge。第二条 edge 的限制针对指定 affine 模型。
- #88 四个全异 labels 的普通高度构造已给出，该 offsets 下的 rational affine deformation 被排除。
- #91 以固定标签的 menu 与最大位移下界为主。增长位移允许另行提升。
- #92 主结果是 fixed-phase parity reduction 和带符号的 CRT 计数。有限的 inert panel 确定相应测试范围。
- #93 3,875,464 个 targets 的双 critical-seed 输出是有限结果。cofinal construction 证明三个正 norm，complete base-6 block 另有反例。
- #101 主结果是 sparse layers 上的三真实 labels 与两条增长 mesh。两条边的预算已证，层的选择限制了结论范围。
- #102 固定 quartic layer 上恰有三条 rational-function identity，另有四标签的单整数 specialization。两类量词分别记录。
- #108 两个 7-adic formal poles 成立，single-positive-power polynomial 分支受阻。#110 处理剩余 cubic 问题。
- #116 同一有限表出现四种真正的最小 rank，构成 valuation-table 判定法反例。原 $N$ 的 unrestricted minimum 仍在 7、14、19 之间。
- #123 更大 cutoff 的同表现象仍成立，原 $N$ 的 ranks 7 与 14 仍待定。
- #127 主结果实现 rank 19 并达到最小额外素数积。该 cutoff 的完整 quartet 与原 $N$ 的早期 ranks 仍待定。
- #129 两个新正 rank 与 #127 的 rank 19 共用同表，full cover stride 是证书方法的限制。cutoff 883 的 infinity 与原 $N$ 的最小 rank 仍待定。
- #130 主结果确定任意固定模数的 false-positive 阈值，配套的 specified-target certificate 使用阈值以下的逻辑。
- #134 max–min 公式与 lower bound 针对可随模数变化的一对标签，固定同一标签的问题另立。
- #135 优化的是带 $\varepsilon$ 的 uniform menu 长度，精确端点仍开，#119 的 gcd tail 仍是依赖。
- #136 上下界吻合于全参数 progression 的 forced divisors。五类有限证书和 logarithmic $L$ 的 asymptotic 分别记录。
- #162 同表、同 mod 8 的两目标有严格分离的 rank 区间。原 rank 7 与 frozen ranks 27、108 仍未决定，冻结目标的 570 行中有 25 行待定。
- #178 通用 incidence bound 有效，F19 旧 cutoff 已被后续结果覆盖，F23 只处理指定 line count。
- #277 以 dual certificate support reduction 为主。literal norm 的五点 sharpness 是独立对照。
- #282 主结果揭示 naive degree filtration 在非线性 section 上失败，修正使用实际 multiplier functions。
- #283 moving-shift factorization 的两个权重均为 Selberg squares，Boolean pair constant 仍开。
- #292 已证明 disjoint true-axis capture，另有 single-switch 区域的上界。多因子采用独立结论。
- #297 finite recovery frontier 只剩 $r=1$，且两项 octic gates 均失败。projective gate 是另一个已证结果。
- #301 主结果是 second-axis coverage envelope 1。固定因子数的限制与 pair-scale 问题另列。
- #307 27 个候选只清除一条 native branch。原 ledger 在其他两处失败。#321 使用变化后的 joined laws。
- #308 rank-one 方向已穷尽，Jacobian 的全局 rank 与平凡扭曲的全局分类仍开。
- #312 改善属于按实际 exponent labels 计重的平均，单个 native shift 的碰撞因子可无界。
- #321 provisional margin 3,776,245 源于 fallback loop 覆写 anchor mask。修正后的 immutable mask 给出 757,557。
- #323 67-row certificate 只覆盖 phase (1,0)。全局纪录为 #321 的 66，phase (1,14) 有 fixed-ledger obstruction。
- #368 common-label capacity 有严格改进。首个 finite-panel survivor 被遗漏素数 18859 排除，实际域中的 true norm 另有位置。
- #372 不同 square-removal depth 的 join 已证，frozen residuals 的 shifted ray 判定仍开。
- #375 两条固定 mandatory-square residuals 都缺完整 cofactor 或已证 root packet，主结果为 `UNKNOWN`。记录具备单 row 决策规则和独立有限对照。
- #381 主结果是两个 integral conic 的独立 ray test，完整 norm back-lift 还有 $S$ 的额外条件。历史 offset-9 trial 已有 #379 的否定线索。
- #398 显式 exception table 存在平方级下界。native packet 复验 extended join 和确切 cap。
- #399 七门 progression 的等价判据对所有 step 有效。基点 $k=205$ 的两个 norm questions 仍开。
- #402 inert valuations 排除整类距离并给出下界，两条 frozen norm 的决策仍开。Gaussian gcd 的逆向构造另有精确条件。
- #411 ranked menu 优化现有 exact objective，scope 为 join 运算及有限 sharpness 对照。
- #440 以 locked class 的 exact-minimum witness 为主。两项 general height bounds 对 second digits 的假设各异。
- #447 反例限制固定前缀、独立分组与 product-capped edge 的证书。
- #454 window transfer 适用于 coprime-private 行族。已给出超越 product cap 的真实有限 edge。一般可选行族仍开。
- #462 sparse tree elimination 是主要 reduction。边缘区间对 disconnected products 的排除适用于指定有限切片。
- #467 growing-panel approximation 保持 common row tuple。square-digit folding 需要 private digit，row 43 给出严格对照。
- #471 54443 的 two-cell 修正精确填补该 native gap，主反例针对 single-cell relaxation。
- #475 native 反例阻断分开取两个局部上端再相加的规则。带状态的 remainder 给出可用界。
- #482 对任意 quadratic branch cover 只确定 bad reduction 的必要条件。global square-class 与 scalar 判定仍开。
- #483 normalized uniform legal rows 的 depth-two 最优性与 raw 成本走势使用不同分母，whole box 和 subgrid 的例子各有适用域。
- #484 以完整终端层 transfer 为主，另有 normalized star 产生 block coefficient 的方法限制。
- #487 深 3-adic row 改善固定 tuple 的实际证书。sharp raw-expectation cutoff 与 #535 的不同 residue class 分别保留。
- #488 保留完整 profile 和 actual-slice cross terms，条件是两个 growing subpolynomial 截点。
- #503 强化 $5/3$ 指数的 loss，精确停止参数 $\xi=1$ 仍开。
- #507 tail bound 涉及 Gaussian weighted variance，真实窗口的正跨层 covariance 要求保留 shell 交叉项。
- #508 下界约束有限 seed 加 zero-residue 或 bounded-hit rows 的证书。合法 mod-49 行给出逃逸对照。
- #535 最小 modulus 是 local congruence certificate 的最优值。旧 target 的最优值与最小 witness height 各有独立量词。

## TASK CARD

=== TASK CARD ===
Task: K01-B38
Result (one sentence): 完成冻结 B38 的 130 条 ledger pass 1 分类。
Exact scope (which PRs or files, how many): seed batch B38 的全部 130 个 PR，仅提交 analysis/consolidation/K01-B38/ 下四个文件。
Validator result (errors / warnings): 0 / 0（strict，覆盖全部 130 条）
Mismatches / failures / UNKNOWN items: 无缺行或引文不符。#375 为唯一 UNKNOWN，两条 frozen residuals 均未决定。#321 的 provisional margin 已由该 PR 自行修正。
How to verify (one command): 在依照 REPLAY.md 取到三条冻结 PR head 后，运行 `S=analysis/consolidation/_seed && PYTHONDONTWRITEBYTECODE=1 python3 "$S/tools/validate_ledger.py" --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" --batches "$S/seed/batches.json" --batch B38 --repo . --strict analysis/consolidation/K01-B38/rows.jsonl`
Out-of-scope leads (at most 3 lines):
#166 may supersede #158，见 #178 的旧 F19 cutoff 说明。
#379 may supersede #375 的 offset-9 literal trial 判定，线索见 #381。
=== END CARD ===
