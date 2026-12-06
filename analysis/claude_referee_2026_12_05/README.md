# A303656 外部审查（Claude）：A2 bridge · Theorem R(146) · #197 → #208 → #212

- 审查人：Claude（Opus 5.5），在 GPT Pro / Codex 流水线之外独立审查
- 日期：2026-12-05
- 性质：审查 + 独立数值复现。本目录只新增文件，不改动任何已有文件或 authority；A303656 仍为 **UNRESOLVED**，LP 仍为 **OPEN**。

## 0. 结论速览

| 对象 | 我的结论 | 建议标签 |
|---|---|---|
| A2 local-to-a.e. bridge（Lemma 8 → Thm 9–12 → Prop 13） | 逐行核过，没有发现缺口。唯一外部输入是 PS02 Theorem 3（fixed base）。triage 里 R1 对 PS02 引用的两处修补正确且足够 | PROVED（给定已发表的 PS02） |
| Theorem R(146)，`Q = ∅`（pure covering 至少 147 个 fibres） | 逻辑成立；全部 4×2301 个 budgets 用独立代码复现，最坏值 15 位一致；catalogue completeness 从零重算一致 | PROVED + FINITE COMPUTATION（已独立复现） |
| Theorem R(146) 一般情形（`f_q(a)=0` ⇒ 至少 147 个 joint-nonregular primes） | 在 (H1)(H2) 下归纳正确；(H1)(H2) 是上游结果，本轮没有重证 | CONDITIONAL (H1, H2) + FINITE COMPUTATION |
| #197 | 接受 | PROVED |
| #208 | 接受；两处 exposition 小建议 | PROVED |
| #212 | 作为 reduction 接受；"< 665 ppm" 的数值完全继承 #166 | PROVED（给定 #166） |

一句话：这三块都站得住，整体图景不变。A2 给出 POS ⟺ LP；#197 → #208 → #212 给出无条件的 limsup 例外密度 ≤ Haar{f∞ = 0} < 665 ppm；LP/POS 本身，以及逆向（η > 0 ⇒ 正密度例外），仍然 open。

## 1. 审查对象与固定版本

| 对象 | 位置 | 固定版本 |
|---|---|---|
| A2 report（Lane A2，2026-11-12） | `analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf` | main `21ca85c`（报告自身固定 `ba7f028`） |
| ACP REPORT §3.1–3.3（catalogue、Theorem A/R） | `analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` | PR #50 `4548059` |
| ACP certificates（catalogue、weights、四个 `ν0`） | 同上 `certs/` | 6 个 JSON 的 sha256 与 PR #50 逐字节一致 |
| #197 | `analysis/r9_actual_gaussian_correlation/` | `9fdecea` |
| #208 | `analysis/r10_actual_gaussian_growing_profile/` | `44bbb5b` |
| #212 | `analysis/r10_actual_sun_exception_density/` | `6a01fb2` |
| #166（#212 的输入，本轮未逐行审） | `analysis/squarefree_zero_665/` | `e758a42` |

注意：截至 2026-12-05，PR #50、#166、#197、#208、#212 都还是 open（未合并），所以上表中这些路径只在对应 PR 分支上存在，main 上没有；固定版本一律以 commit 为准。复现时，证书由 `scripts/fetch_acp_certs.sh` 从 commit `4548059` 取出，并按 `INPUTS.sha256` 校验。

对照材料：triage V audit（`a303656_lane_v_audit_20261112.pdf`）、`proofs/v_agent__review.md`、`proofs/a2_agent__a2_independent_audit.md`、`proofs/a2_agent__ps02_minimal_correction.md`、`c21_frozen/PROOF.md`。

## 2. A2 bridge：complete-coordinate relative second moment

### 2.1 被审的陈述

A2 主定理：`ρ = μ * ν = F dH`，`F ∈ L²(H)`，`{F = 0} = ⋃_q {f_q = 0}`（mod H-null）。bridge 是从 "每个有限 prime 层的 marginal" 走到 "a.e. 零集" 的那一段：

- Thm 10：存在与 `P`、`θ` 都无关的 `C0`，使 tail 条件密度满足 `∫ g_θ² dH_{>P} ≤ C0`（`θ` 是全部 low-primary exponent 坐标）。
- Thm 11：在 `F≤P(x) > 0` 处，`∫ (F(x,y)/F≤P(x))² dH_{>P}(y) ≤ C0`，从而 `H_{>P}{F(x,·) > 0} ≥ 1/C0`。
- Thm 12：`{F = 0} = ⋃_P {F≤P = 0}`。
- Prop 13：每个 finite-prime marginal 有 locally constant density，所以零集落在有限 modulus 的 cylinders 上。

### 2.2 逐行核对

1. **Lemma 8**（`M_b(y) = Σ_{p>y, P⁺(ord_p b) ≤ y} 1/p ≪_b 1`，对 `y` 一致）。PS02 Theorem 3 只在其合法范围内使用：到 `X0 = y^{8 log log y}` 为止（`log X0 · log log X0 = o((log y)²)`，所以 `[y, X0]` 落在 `exp√(log x log log x) ≤ y` 的范围里）；`p > X0` 用 exact-order 计数（order 为 `t` 的 primes 都整除 `b^t − 1`，个数 `≪_b t`）加 Rankin。没有把有限范围的估计外推到无穷。PS02 的范围，以及 "base 2 可换成任意固定 `a ≠ 0, ±1`"，我对照了 Naccache–Shparlinski 综述 §9.13（arXiv:0810.2067），与报告引用一致。
2. **R1 的两处修补**（见 `ps02_minimal_correction.md`）：
   - shell 上指标 `i0 = ⌊log(y/z0)⌋`：原印刷的 `⌊log z0⌋` 让 shells 的最低端约为 `y/z0`，当 `y > e·z0²` 时 `(z0, y/(e·z0))` 没有被覆盖；修补后每段上端 `≥ z0`、最后下端 `< z0`，再加 `π(x, z0)` 才完整。
   - 有界 `u`：`v²ρ(v−1)` 的单调性只在 `v ≥ 2` 成立（导数 `≤ 0` 用到 `(v−1)ρ(v−1) ≤ ρ(v−2)`，以及 `v ≥ 2` 时 `2 ≤ v`）；有界区间单独用 trivial bound。
   两处都正确，也足够。
3. **Thm 9**：Euler product majorant 包含每个 prime 的全部 powers，是合法上界，不会漏掉 squareful conductors；`A_P(T) ≪ max(1, log T / log P)`，Tonelli 积分给出与 `P` 无关的常数。
4. **Thm 10**：条件化的是全部 low-primary 坐标 `θ`（对每个 `θ` 成立，不只 a.e.）。对 `P`-rough conductor `q`，`β mod t`（`t = ord_q 5`）在大小为 `r_P(t)` 的 coset 上均匀，Parseval 给 `q / r_P(t)`；odd primitive conductor 处 `|ν̂|² = q^{−2}`；丢掉模 `≤ 1` 的 base-3 因子，得 `‖g_θ‖² ≤ Σ_q 1/(q · r_P(ord_q 5)) ≤ C0`。
5. **Thm 11**：`F(x,y) = ∫ k_θ(x) g_θ(y) dλ(θ)`，`F≤P(x) = ∫ k_θ(x) dλ(θ)`。Minkowski 给 `∫ F(x,·)² ≤ (∫ k_θ(x) ‖g_θ‖ dλ)² ≤ C0 · F≤P(x)²`，再用 Paley–Zygmund 得 `≥ 1/C0`。整条 bridge 的关键就是 `C0` 与 `P` 无关；每个固定 `P` 的有限界不够。
6. **Thm 12**：`P` 只取整数，exceptional null sets 的并仍是 null；Lévy upward 给 `E[1_A | F_P] → 1_A`，在 `{F≤P > 0}` 上每一步 `≥ 1/C0`，极限不可能为 0。
7. **Prop 13**：条件于 `α mod M3`、`β mod M5` 后，principal unit `g = 1 + p^k u` 满足 `v_p(g^{p^j} − 1) = k + j`（odd `p` 要 `k ≥ 1`，`p = 2` 要 `k ≥ 2`；`M3` 取偶数保证 `k_{3,2} ≥ 3`、`k_{5,2} ≥ 2`），所以 power law 是 ball `b^r + p^{k_{b,p}} Z_p` 上的 additive Haar；两个 ball 之和是深度 `K_p = min(k_{3,p}, k_{5,p}) < ∞` 的 ball（own-base depth 记为 `∞`）。所以 finite marginal locally constant。

### 2.3 补充与结论

- Prop 13 是真正必需的一步。triage A2 independent audit 里的 2-adic 反例 `W = 6 Σ_j 2^{−j} 1_{A_j}` 满足 relative L² 与连续性，却有 `H(W = 0) ≈ 0.5776 > 0`。我同意：没有 local constancy，Thm 12 的零集落不到 finite cylinder 上。
- 结论：**接受**。剩下的外部依赖只有 PS02 Theorem 3 背后的 sieve / smooth-number inputs（已发表文献）。说明一下：本轮我没有重新打开 PS02 原 PDF，印刷页（p. 344 / p. 346）与根号位置的核对，依赖 triage 的 R2 与 minimal-correction 记录，加上上面那篇综述的二手确认。

## 3. Theorem R(146)：genuine 147-prime implication

### 3.1 逻辑

陈述（ACP REPORT §3.3）：`Q`、`T` 是不相交的有限 inert prime 集，`Q` 中每个 prime 至少对一个 base regular、带任意 norm 数据，`T` 带任意 unit targets 且 `|T| ≤ K`，再加任意 2-adic 与 prime-3 norm 条件，则存在正 Haar 测度的 clopen exponent set 同时满足全部条件；`K = 146` 成立。

逐步核对：

1. 先固定 parity class `c` 与一个允许的 2-primary cylinder。`c` 可能被对手强制，所以四个 classes 都要过；budgets 确实对四个 classes 分别计算。
2. 用 (H2) 按递增顺序恢复 `q > M` 的 regular norm factors，于是可设 `Q ⊆ [7, M]`。每次恢复的是当前最大的 regular norm prime，其余约束不依赖它的 `q`-primary 坐标，averaging 只乘一个正常数 `1/q`，正测度保持。
3. **Fresh fibre step（`t < M`）**：删去 actives；若 `M ∈ Q`，换成一个 artificial unit target。因为 `M = M(T)` 至少由一个 active 达到，`t ≥ 1`，所以 target 数仍 `≤ K`（这正是 typed target invariant 要求的：artificial target 要计入 budget，ACP 做到了）。artificial target 在 prime `M` 处的 `P⁺(L_M) < M`，所以 `M` 严格下降，归纳给出不依赖 `M`-primary 坐标的正测度集。每个 active 在 fresh fibre 上的 trace `≤ 1/M`（`M` 只整除一个 order 时，另一坐标每个值至多对应一个类；两个都整除时，`x + y = z′` 在两个 coset 上的解数不超过较小 coset 的大小），所以剩余比例 `≥ 1 − t/M > 0`。
4. **Direct budget（`t ≥ M`，以及 base `M ≤ 7`）**：norm 条件加强为 unit 条件后，所有 bad events 都是 fibres；`μ = ν0 ⊗ Haar ≪ Haar`，所以 `μ`-正测度蕴含 Haar-正测度；union bound 为 `C_M + A_M(t) + I_M(K − t) < 1`。catalogue 外的 inert primes 有 `H_p ≥ B`，fibre 计数 `≤ min(h3, h5)` 给出 mass `≤ ρ_max / H_p ≤ τ`，所以 placeholder 合法。critical cases 恰为 `7 < M ≤ K`、`M ≤ t ≤ K` 再加 base。

判断：在 (H1)(H2) 下，"`f_q(a) = 0` ⇒ 至少 147 个 distinct joint-nonregular primes" 的推理是对的；`Q = ∅` 情形不需要 (H1)(H2)。(H1) 对应 A2 §8 的 regular-prime 消元（A2 中标 PROVED NEGATIVE STRUCTURAL THEOREM；A2 自己的门槛是 Theorem 18 的 10 个 targets ⇒ 11 个 primes，R(146) 相当于把它推到 146）；(H2) 是 C21 `PROOF.md` §1–2 的 regular averaging lemma，`(1/q) ∫ W 1_A ≤ ∫ W 1_A β_{q^k} ≤ (1 + 1/q) ∫ W 1_A`。我核对了 R(146) 引用它们的方式，但没有在本轮重证它们本身，所以 ACP 把一般情形标为 CONDITIONAL 是恰当的。

### 3.2 独立数值复现

全部用我自己写的代码（见 `scripts/`），不调用 ACP 的 `src/core_tools.py`。输入的 6 个 certificate JSON 与 PR #50 逐字节一致。

**(a) Catalogue completeness：从零重算**

- 判据：inert `p` 有 `v2(p − 1) = 1`，`ord_p 3 ∈ {h3, 2h3}`，所以 "存在奇数 `h < B` 使 `p | 3^{2h} − 1`" ⟺ `h3(p) < B`；5 同理。因此 `H_p < B` 的 inert primes 恰为 `G = gcd(∏_{h 奇, h<B} (3^{2h} − 1), ∏_{h 奇, h<B} (5^{2h} − 1))` 的 inert prime factors。
- 用 gmpy2 product tree 重算：`P3` 有 850,920,264 bits，`P5` 有 1,246,575,654 bits，gcd 有 445,503 bits，耗时约 8–9 分钟（`outputs/logs/10_catalogue_gcd.log` 中为 521 s）；与 catalogue 存档的 `G`（134,110 位十进制）**完全相等**。
- 存档分解（5709 个 primes：4161 个 inert、1547 个 `≡ 1 mod 4`、以及 2；最大 `p = 2,094,938,071`）乘回去等于 `G`，每个因子都是 prime。
- 4161 个 inert rows 的 `ord_p 9 = h3`、`ord_p 25 = h5` 用 `pow` 加 prime-factor 检查逐个确认；`supp` 与 producer 一致。

**(b) Masses**

- `h3·h5 ≤ 4·10^6` 的 525 个 primes：每个 class 独立算 exact mass（`supp ∩ {3,5} = ∅` 用 Haar，否则用 `ν0`-weighted）。整数量级 `≤ 2·10^10`，float bincount 是精确的，top candidates 另用整数复核。
- 其余 3636 个 primes：凡是 mass 可能超过 `τ` 的 (class, prime) 对，全部重算 exact fibre maximum：
  - producer 上界 `> τ` 的 419 对：brute-force fibre 计数（最大 `h3·h5 = 939,116,025`）；
  - producer 上界 `≤ τ` 但 trivial bound `ρ(g3,g5)/H > τ` 的 386 对（185 个 primes）：exact 整数计数（`spot_exact_pairs.py`，chunked bincount，不经过浮点）；另用两个 coset indicator 的 cyclic convolution（FFT）做快速交叉核对，与整数的最大偏差 3.3·10⁻¹¹，argmax 处整数复数；
  - 结果：**0 mismatch**。
  - 剩下的 pairs，trivial bound 本身 `≤ τ`，与 producer 数据无关。
- 这在 budget 相关的范围内补上了 ACP 自己列的 GAP-3（mass 计算的独立核对此前只覆盖 `h3·h5 ≤ 40000`）。

**(c) Budgets（`K = 146`，每个 class 2301 个）**

| class | ACP 最坏值 | 我的复现 | 位置 `(M, t)` | `τ` |
|---|---|---|---|---|
| 00 | 0.808940 | 0.808939538897722 | (83, 83) | 4.15085·10⁻⁴ |
| 01 | 0.986416 | 0.986415753956080 | (83, 83) | 4.25196·10⁻⁴ |
| 10 | 0.922261 | 0.922261216015464 | (61, 61) | 4.95058·10⁻⁴ |
| 11 | 0.998929 | 0.998929394815141 | (83, 83) | 5.40338·10⁻⁴ |

class 11 的 (83, 83) 行拆开是 `C_83 = 0.676366792725627`、`A_83(83) = 0.060478738914671`、`I_83(63) = 0.262083863174843`。

另外：

- `K = 147` 在 class 11 失败：1.000564596242226 at (83, 83)，与 ACP 的 1.000565 一致。所以 146 是这套 `ν0` 下的精确门槛。
- Haar-only：`K = 29` 四个 classes 全部通过（最坏 0.995116314165492，class 10，(13, 13)），`K = 30` 失败（1.002910742444962，class 10，(17, 17)）。这一版完全不用 producer 的 fibre maxima（大 primes 用 trivial bound `1/H` 或 exact 重算）。

**(d) 敏感度**

如果把 `2·10^6 < h3·h5 ≤ 4·10^6` 那批 primes 的 exact `ν0`-mass 换回较粗的 `ρ(g3,g5)·maxN/(h3·h5)`，class 11 变成 1.011858（失败），class 10 变成 0.934440（仍通过）。所以 `K = 146` 依赖这批 exact weighted masses，而这批我已经独立重算过。class 11 的 margin 只有 1.07·10⁻³，ACP 自己的风险提示是准确的。

## 4. #197 → #208 → #212 逐行审查

### 4.1 #197（actual Gaussian shift correlation）

陈述：`D(X)/(X M²) → L = 4 Σ_{q odd} ρ(q)/q + 24 Σ_{4|q} ρ(q)/q`。

1. Chamizo, Mediterr. J. Math. 19 (2022), 44, Theorem 1.1：`θ = 7/64` 的无条件版本给出 `1 ≤ Y, h ≤ 2X` 上一致的 `O(X^{3/4})`；四个分支的指数 64/89、71/96、2/3 都 `< 3/4`。`M²` 只是 polylog，总误差为 `o(X M²)`。
2. 端点结构 `S₊(2X − t, h) − S₊(X − t, h) + 1_{X<t≤2X} r(h)`：main-term 长度是 `(2X − t)₊ − (X − t)₊`，不是两个长度的乘积。对。
3. main-term 系数：`h = 2^k u` 时为 `8|2^{k+1} − 3| σ_{−1}(u)/2^k`。`k ≥ 1` 时我直接展开验证了它等于 `4 Σ_{q|h, q odd} 1/q + 24 Σ_{q|h, 4|q} 1/q`（两边都是 `σ_{−1}(u)(16 − 24/2^k)`）；对 `h` 平均恰为 `π²`（`k = 0`、`k = 1`、`k ≥ 2` 三段分别贡献 1/2、1/8、3/8）。triage cross-review 写作 `8 κ2(h) σ_{−1}(odd h)`、`κ2 = 2 − 3·2^{−v2(h)}`，与此一致。
4. Divisor tail：`ord_{q0}(A) ≤ u` 的 `q0` 都整除 `∏_{j≤u} (A^j − 1)`，其对数为 `O(u²)`，倒数和 `O(log 2u)`；dyadic 求和给 `R_A(T) = O(log log 3T / log 2T)`。
5. 碰撞：`A^{c′}(A^u − 1) = B^d (B^v − 1)` 由两个 valuation 唯一决定 `c′, d`，所以 equal-label 有序对 `O(C²)`；diagonal 贡献 `O(X C³) = o(X C⁴)`。
6. 数值：`verify.py` 的 `q ≤ 512` 部分和为 11.0439（3/5）、12.8507（7/13），与 `L/π² ≥ ‖H_120‖² = 107/96` 相容。

结论：**接受**。

### 4.2 #208（growing finite profile）

陈述：固定 `q` 时 `(1/X) Σ (V_X − π H_q)² → L − π² ‖H_q‖²`；沿 `Q(X) = lcm(1, …, ⌊√(log log X)⌋)` 趋于 0。

1. residue pair `(u0, v0) mod q` 在半径 `√Y` 圆盘内的格点数 `= πY/q² + O(√Y/q + 1)`：平移 `q×q` 方格加边界环带。对。
2. 两个幂都 `≤ X/4` 的 labels 有 `s ≤ X/2`，残差窗口是完整的长度 `X`；对 `n ≡ a (mod q)` 的条件均值为 `π ν_q(a − s) + O(q²/√X + q³/X)`（用 `ν_q ≤ q`）。
3. 其余 labels 只有 `O(C)` 个，每个归一化后贡献 `O(q)`，合计 `O(q/C)`。
4. label 的经验分布与 `P_q` 的 total variation 为 `O(q/C)`（每个轴上 preperiod 加不完整 period 不超过 `q` 项，rectangle 是乘积结构），与 `ν_q`（sup `≤ q`）卷积后为 `O(q²/C)`。`q ≤ C^{1/8}` 时一致趋于 0。
5. Gauss sum：`|g(a,d)|² = d, 0, 2d`（`d` 奇 / `d ≡ 2 mod 4` / `4 | d`），所以 `|ν̂_q(ξ)|² = w(d)/d²`。按 `x − y = h` 重新推了一遍，对。
6. Parseval：`‖H_q‖² = Σ_{d|q} w(d) E_d / d²`，且 `d ρ(d) = Σ_{e|d} E_e`。
7. Möbius 交换：`c(e) = Σ_k w(ke) μ(k)/k²` 在 `e` 奇、`e ≡ 2 (mod 4)`、`4 | e` 时分别为 `8/π²`、`−8/π²`、`24/π²`；配合 `ρ(2u) = ρ(u)`，全级数 `= (1/π²)[4 Σ_{odd} ρ(q)/q + 24 Σ_{4|q} ρ(q)/q] = L/π²`，与 #197 的 `L` 完全一致。
8. `Q(X)`：`log Q ≤ T log T`，最终 `Q ≤ C^{1/8}`；每个固定 `d` 最终整除 `Q(X)`，`‖H_Q‖²` 单调升到 `L/π²`。
9. MSE 恒等式：交叉项为 `π² ‖H_q‖² + o(1)`，类大小差贡献 `O(q/X)`；得 `L − π² ‖H_q‖²`，沿 `Q(X)` 为 0。
10. Density criterion：Chebyshev 即可。对。

数值（独立实现，精确有理数）：

| family | `‖H_20‖²` | `‖H_24‖²` | `‖H_120‖²` | Δ(120 − 24) |
|---|---|---|---|---|
| 3/5 | 207/200（min 4/5） | 155/144 | 107/96（min 7/15） | 11/288 ✓ |
| 7/13 | 3207/3200 | 11/9 | 23573/19200 | 319/57600 ✓ |

另外在 `q ∈ {4, 20, 24, 120}` 上精确验证了 `‖H_q‖² = Σ_{d|q} w(d) E_d / d²`。3/5 的 207/200、4/5、107/96、7/15 与 triage V cross-review 的数值一致。

两处 exposition 小建议（不影响正确性）：

- #208 用到 `ρ(q)` 但没有在本文定义（定义在 #197）。
- Möbius 交换的绝对收敛，除了 "内层和一致有界"，还需要外层 `Σ_e ρ(e)/e < ∞`。它确实成立（`Σ_d ρ(d)/d = ζ(2) Σ_e E_e/e²`，由 #197 的收敛性和 `ρ(2u) = ρ(u)` 给出），建议写明。

结论：**接受**。

### 4.3 #212（真实整数例外 < 665 ppm）

1. `H_Q` 是 martingale：`P_Q` 与 `ν_Q` 在约化下 compatible；`E[H_Q²] = ‖H_Q‖² ≤ L/π²`，L²-有界，所以有 a.s. 与 L² 极限 `H`。
2. split prime：`(a, b) ↦ (a + ib, a − ib)` 模 `p^k` 可逆（行列式 `−2i` 是 unit），范数变成乘积 `xy`；取 `x` 为 unit 得 `ν_{p^k}(u) ≥ 1 − 1/p`，对所有 `u`（包括非 unit）成立。
3. 有限 `T`：对每个 label，`T` 处的 kernel 积分为 1，所以逐点 `H_Q ≥ ∏_T (1 − 1/p) · E[H_Q | F_T]`，再取 L² 极限；结合非负性得 `{H = 0} = {E(H | F_T) = 0}`。
4. 无限 split 集：`Z = 1_{H=0}` 对每个 `F_{T_k}` 可测；nonsplit 坐标、`T_k` 的坐标、其余 split 坐标相互独立，所以 `E[Z | F ∨ σ(T_k 坐标)] = E[Z | F]`；Lévy upward 令 `k → ∞` 得 `Z = E[Z | F]`。由于 `∏_{split} (1 − 1/p) = 0`，"不用无限乘积" 这一点是必要的，这里处理正确。
5. Phase：`3^c + 5^d mod 8` 由两个 parity 给出 `{2, 6, 4, 0}`，覆盖全部偶类；`ord_27 5 = 18`；选择只依赖 `n mod 216`。kernels（精度 `≥ 3`）：dyadic 残差 `≡ 1, 2 (mod 8)` 时为 2；ternary `v3 ∈ {0, 2}` 时为 4/3；inert unit 为 `1 + 1/p`。独立计算全部吻合；216 个 cells 中 72 个有 2 个可用 phases、144 个有 9 个。
6. 系数：`(1/36)·2·(4/3) = 2/27`；inert 处 `(1 + 1/p)(1 − 1/p)`，split 处 `1 − 1/p²`，得 `(2/27) ∏_{5≤p≤y} (1 − p⁻²) → 2/(3π²) > 0`。对零集包含 `{E(H|F) = 0} ⊆ {S∞^{φ(n)} = 0}` 而言只需要正性，所以 #166 的归一化细节不影响这一步。不等式对任意 auxiliary split 坐标都成立。
7. `S∞` 只依赖 `p ≥ 5` 的坐标，Haar 下与 `n mod 216` 独立，所以 `P(H = 0) ≤ max_φ P(S∞^φ = 0)`。
8. 回到整数：窗口内 `n mod Q` 与均匀分布的 TV 为 `O(Q/X)`；L² 误差趋于 0，加 Slutsky 得 `V_X ⇒ πH`；Portmanteau 用于闭集 `{0}`；在 `(X, 2X]` 内 `V_X(n) = 0 ⟺ R(n) = 0`（`s ≤ 2X` 覆盖所有 `s ≤ n`）。固定 mod 216 的 cell 版本同理。

关于数值：`verify.py` 的最终组装 `(10769/9040)·(c + tail)`（`T = 10^7`）给出 6.649638548823749·10⁻⁴ `< 664964·10⁻⁹`（余量约 1.45·10⁻¹⁰）。按这个组装式的读法，`T = 10^7` 之外的 analytic remainder 约占 98%，有限部分 `c ≈ 1.16·10⁻⁵`。也就是说，665 ppm 主要来自 tail estimate 的上界，而不是有限证书本身；#238（228 ppm）和 #327（226.437 ppm）后来正是在这一块继续往下压。#166 的 3802-row certificate 与 tail lemma 本轮没有逐行重审。

结论：作为 reduction **接受**；"< 665 ppm" 的数值依赖 #166。

### 4.4 与 triage V 的一致性

- V1（R1-b PROVED）、V2（limsup ≤ η = H{f∞ = 0}，PROVED）、V3（逆向 UNRESOLVED）、I14（零集忽略 split 坐标）都与上面的链条吻合；#212 的 split 引理就是 I14 的 measurability 版本。
- v_agent cross-review 的 Chamizo main term 形式与 #197 的系数一致；triage 的 A2 independent audit 与 PS02 minimal correction，与我对 A2 的判断一致。

## 5. 残余风险与建议（按优先级）

1. #166 是 #212 唯一的数值输入，而且 bound 主要来自 analytic tail。如果要对外引用 665 / 228 / 226 ppm，建议给 #166（以及 #238、#327）做一次和本轮 R(146) 同等强度的独立复现。
2. (H1)(H2) 是 R(146) 一般情形的上游，建议请一位人类 referee 读 A2 §8 与 C21 `PROOF.md` §1–2（ACP 报告自己也是这么建议的）。
3. R(146) class 11 的 margin 只有 1.07·10⁻³。现在已独立复现；对外引用时，可以考虑把 `K = 146`（`ν0`）与 `K = 29`（Haar-only，不依赖任何 LP measure）同时给出，各带标签。
4. #208 的两处 exposition 小修。

这些都不改变主线判断：POS ⟺ LP（A2）；无条件 limsup 例外密度 < 665 ppm（之后 #238 / #327 压到约 226–228 ppm，本轮未审）；LP/POS 与逆向仍然 open。

## 6. 复现

依赖：Python 3、numpy、gmpy2；catalogue gcd 约需 1 GB 内存。脚本只读证书，结果写到 `outputs/`。

```bash
# 在 Samsen879/a303656 的 clone 里（main 即可）
D=analysis/claude_referee_2026_12_05
$D/scripts/fetch_acp_certs.sh /tmp/acp_certs_4548059     # 从 PR #50 的 commit 取出 6 个证书并校验 sha256
$D/scripts/run_all.sh /tmp/acp_certs_4548059 all           # 单核约 30 分钟；双核可以并行跑 A、B 两组
```

`run_all.sh` 的步骤如下。各步原始输出在 `outputs/logs/`，返回码与耗时在 `outputs/RUNLOG.tsv`，运行环境在 `outputs/ENVIRONMENT.txt`。

| 步骤 | 内容 | 预期 |
|---|---|---|
| 01 | `r146_fast.py`，K = 146，四个 classes（`EXACT = 4·10^6`，与 ACP 的 exact-mass 范围相同） | 全部 PASS，最坏值见 §3.2(c) |
| 02 | 同上，K = 147，class 11 | FAIL，1.000564596242226 |
| 03 | 同上，K = 146，class 11，`EXACT = 2·10^6`（敏感度） | FAIL，1.011857809967729 |
| 04 / 05 | `r146_indep.py`，Haar-only，K = 29 / 30（不用 producer 的 fibre maxima） | 全部 PASS / class 10 FAIL |
| 06 | `spot_large2.py`：producer 上界 `> τ` 的 419 对，brute force | 0 mismatch |
| 07 | `spot_large3.py`：生成 `todo_pairs.json` | 386 对 |
| 08 | `spot_fft.py`：386 对的 FFT 交叉核对 | 0 mismatch |
| 09 | `spot_exact_pairs.py`：386 对的 exact 整数计数 | 0 mismatch |
| 10 | `complete_gcd.py`：catalogue gcd 从零重算 | 与存档的 `G` 相等 |
| 11 | `chain_checks.py`：#208 controls、triage 数值、#212 phases 与 kernels | 全部 assert 通过 |

步骤 01–05 的返回码只表示脚本正常跑完，budget 是否通过看 JSON 里的 `PASS` 字段；其余步骤在不一致时返回非零。

关于精确性（对应 `CONTRIBUTING.md` 的 exact-arithmetic 要求）：决定性的计算都是精确整数或有理数。fibre 计数用整数 bincount；`ν0`-weighted 求和虽然放在 float64 里，但所有部分和 `≤ 2·10^10 < 2^53`，因此逐位精确，最大值候选另用整数复核；mass 用 `Fraction` 计算后按 10⁻¹⁵ 单位向上取整（与 ACP 相同的 directed rounding），budget 比较是整数比较；gcd 用 GMP 精确整数；#208 / #212 的检查用 `Fraction`。FFT（步骤 08）只是交叉核对，结论不依赖它。

`outputs/` 是 2026-12-05 用本目录脚本实际跑出的结果。

```
=== REFEREE CARD ===

Referee / date:
Claude（Opus 5.5），GPT Pro / Codex 流水线之外的独立审查；2026-12-05。本目录只新增文件。

Objects and pins:
A2 report §4–6（main 21ca85c；报告自身固定 ba7f028）；ACP REPORT §3.1–3.3 与 certs（PR #50 4548059，
6 个 JSON sha256 一致）；#197 9fdecea、#208 44bbb5b、#212 6a01fb2；#166 e758a42 仅作为输入。

Verdicts:
- A2 local-to-a.e. bridge（Lemma 8、Thm 9–12、Prop 13）：ACCEPT，PROVED（给定 PS02 Thm 3）。
  R1 对 PS02 引用的两处修补（shell 上指标、有界 u）正确且足够。
- Theorem R(146)：Q = ∅ 情形 ACCEPT，PROVED + FINITE COMPUTATION（已独立复现）；
  一般情形 ACCEPT AS CONDITIONAL (H1, H2) + FINITE COMPUTATION。
- #197、#208：ACCEPT，PROVED。#208 有两处 exposition 小建议。
- #212：ACCEPT as reduction，PROVED given #166。

Independent reproduction:
- catalogue G 从零重算（gmpy2，约 8–9 分钟）与存档完全相等；5709 个因子乘回 G；4161 个 inert orders 逐个确认。
- R(146) 4×2301 budgets 的最坏值 15 位一致（00: 0.808939538897722，01: 0.986415753956080，
  10: 0.922261216015464，11: 0.998929394815141）；K = 147 在 class 11 失败（1.000564596242226）；
  Haar-only K = 29 通过、K = 30 失败（1.002910742444962）。
- 525 个 primes 的 exact masses 独立计算；805 个 large (class, prime) 对 exact 重算，0 mismatch。
- #208 controls（11/288、319/57600）与 triage 数值（207/200、4/5、107/96、7/15）精确复现；
  #212 的 216-cell phase 计数（72×2、144×9）与四类 kernels 复现。

Gaps / risks:
- #212 的数值完全继承 #166；按组装式约 98% 来自 T = 10^7 之外的 analytic remainder；#166 本轮未逐行审。
- R(146) 一般情形依赖 (H1)(H2)，本轮未重证。
- R(146) class 11 margin 1.07·10^-3；若 2·10^6 < h3·h5 ≤ 4·10^6 的 exact ν0-masses 换成粗上界即失败（1.011858）。

Suggested status:
A2 bridge 可以考虑记为 "external referee: accepted"；R(146) 数值部分记为
"independently replayed (Claude, 2026-12-05)"；#197 → #208 → #212 记为 "line-by-line refereed"，
其中 #212 的数值注明 "conditional on #166"。

What the next verifier should check first:
1. #166 的 tail lemma（205/(24√T) 那一项的来源）与 3802-row certificate；
2. A2 §8 的 regular-prime 消元（H1）与 C21 PROOF §1–2 的 regular averaging（H2）；
3. #238 / #327 的 228 / 226 ppm 若要引用，同样需要一次独立复现。

=== END CARD ===
```
