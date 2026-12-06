# W3 审稿材料 · A303656 quantitative chain

以 `e(X)` 表示实际半开窗 `X < n ≤ 2X` 中无 `n = a² + b² + 3^c + 5^d` 非负整数表示的比例，以 `e_r(X)` 表示固定模 216 切片中按该切片实际整数数目归一化的比例。#166 结算固定相位的局部 terminal zero 概率。1 ppm 等于概率尺度的 10⁻⁶。

Seed `0edeb6280e93a646435948b27e6ac60c786fc49a`。

按覆盖整条结论的逻辑门、可量化解析项、有限证书与数值结算依次排列。可量化项按各适用主上界中最大的绝对净 share 排序。权重以发表上界为分母，负项保留扣减方向。各引用使用固定提交。

## 发表上界与计算口径

- **#166** 每个固定相位 P(S∞=0) ≤ (10769/9040)·(C_finite + C_inert + C_split) < 665/10^6。 [#166 `README.md` L3–7](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md#L3-L7)
- **#238** x_r=(273/10^6) K K_r，q_r=x_r/(1+x_r)。limsup e_r≤q_r，limsup e≤mean(q_r)，统一切片界 max(q_r)。 [#238 `README.md` L20](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L20)
- **#327** α=E/(1−E)，β=(C−D)/(1−E)，g(q)=f(α+(β/C₀) q/(1−q))，f(x)=x/(1+x)。limsup e≤g(0)+(g(qmax)−g(0))qavg/qmax；切片 ≤g(qmax)。 [#327 `README.md` L21](https://github.com/Samsen879/a303656/blob/1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b/analysis/r12_fully_fresh_second_moment/README.md#L21)
- **#1529** F(a,r)=E+r/[A(r+u)]·[1+(u−1)/(r+(u−1)/(u a−1))]。对地址上取整 s，再取切片 S_r=Σs。limsup e≤ΣS_r/(216 M 10^15)，切片 ≤S_r/(M 10^15)。 [#1529 `README.md` L3–8](https://github.com/Samsen879/a303656/blob/dde725a74d7c85258f0a086ea28888298dd135af/analysis/crt-three-row-all-physical-addresses/README.md#L3-L8)
- **#1592** X≥2^(2^1280)，e_r≤S_r/(M 10^15)+ε+e·(1 if even, ρ if odd)，全窗 ≤ΣS_r/(216 M 10^15)+2ε+(1+ρ)e/2，其中 e=3107461996/10^18，ρ=243/250，ε=10^-18。 [#1592 `README.md` L3–13](https://github.com/Samsen879/a303656/blob/27496280c675f3af9ed72a1aeb078505c6a8a8a2/analysis/multiplicative-order-double-exponential-threshold/README.md#L3-L13)
- **#2056** limsup e_r≤[1000S_r−149656799 g_r−253371525(M−g_r)]/(M 10^18)，全窗取等权平均；最终 floor+1。 [#2056 `README.md` L3](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/README.md#L3)
- **#2091** X≥2^(2^s)，e(X)<B_head+ceil[10^18·(Δ_square+Δ_signed)]/10^18+2·10^-18。Δ_square=f(R_new+Φ+3ε)/t²，Δ_signed=2f(sqrt⁺(225·10^-6·Φ)+3ε)/t。s=117 取 #2060 的 strict head，s=118 取 #2056/#2057 的 strict head。 [#2091 `README.md` L3](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L3)

| 口径 | 发表上界 ppm | 最大加法项 ppm（占比） |
| --- | ---: | --- |
| 166-x5 | 664.964000000000 | `166_inert` 651.122015477 (97.918385%)，`166_finite` 13.815323338 (2.077604%)，`166_split` 0.026513942 (0.003987%)，`publication_margin` 0.000147241 (0.000022%) |
| 238-global | 227.803047565269 | `238_large` 131.401293052 (57.681973%)，`238_small` 109.388979954 (48.019102%)，`238_endpoint` -22.180587628 (-9.736738%)，`238_finite` 9.162467251 (4.022100%) |
| 327-global | 226.436847965759 | `238_large` 131.401475226 (58.030076%)，`238_small` 109.389131611 (48.308891%)，`238_endpoint` -22.180618379 (-9.795498%)，`238_finite` 9.162479953 (4.046373%) |
| 1529-global | 224.202027299178 | `238_large` 130.102933694 (58.029329%)，`238_small` 108.308121445 (48.308270%)，`238_endpoint` -21.961424081 (-9.795372%)，`238_finite` 9.071934084 (4.046321%) |
| 1592-global | 224.205091256709 | `238_large` 130.102933694 (58.028536%)，`238_small` 108.308121445 (48.307610%)，`238_endpoint` -21.961424081 (-9.795238%)，`238_finite` 9.071934084 (4.046265%) |
| 2056-global | 224.201827084073 | `238_large` 130.102933694 (58.029381%)，`238_small` 108.308121445 (48.308313%)，`238_endpoint` -21.961424081 (-9.795381%)，`238_finite` 9.071934084 (4.046324%) |
| 2091-117 | 224.202311948323 | `238_large` 130.102933694 (58.029256%)，`238_small` 108.308121445 (48.308209%)，`238_endpoint` -21.961424081 (-9.795360%)，`238_finite` 9.071934084 (4.046316%) |
| 2091-118 | 224.202356135645 | `238_large` 130.102933694 (58.029244%)，`238_small` 108.308121445 (48.308199%)，`238_endpoint` -21.961424081 (-9.795358%)，`238_finite` 9.071934084 (4.046315%) |

每项的 share 等于有符号的精确概率贡献除以发表上界。表中的十进制按整数运算向零截断。对非线性包络，共用冻结分母，按线性系数分摊分子。#238 的第 i 项在切片 r 为 `C_i K K_r / (1 + C₀ K K_r)`。#327 取出独立常数 `g(0)=E`，把余量按 `C−D` 的各项分摊。#1529 及沿用该分数的版本先从冻结整数聚合减去 `E`，把剩余包络按同一比率分摊，保留原分数的向外舍入成本。各项合计等于发表上界。拆分适用于冻结参数。没有独立加法份额的解析门按依赖范围列在前面。其余按各适用总体主结果中相关项净贡献的最大绝对 share 排序，#166 使用 X5 的局部上界。不同 premise 可对应同一项，premise 权重不可相加。


以下短位置中的 PR 编号对应这张表。GitHub 路径为 `https://github.com/Samsen879/a303656/blob/<SHA>/<目录>/<文件>#L<首行>-L<末行>`。

| PR | 固定 SHA | 目录 |
| --- | --- | --- |
| #166 | `e758a42be8f61cc3ee5091f3ee6e2b04a195aefe` | `analysis/squarefree_zero_665` |
| #197 | `9fdecea0dffc32192dba31318407beedea1d32eb` | `analysis/r9_actual_gaussian_correlation` |
| #208 | `44bbb5b97bad5ff75649cb48895be9ed92d0f390` | `analysis/r10_actual_gaussian_growing_profile` |
| #212 | `6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60` | `analysis/r10_actual_sun_exception_density` |
| #238 | `2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a` | `analysis/r12_joint_phase_228ppm` |
| #326 | `d500629173b741501781f839e681b50d8471c9e7` | `analysis/research/r12_combined_tail_226779ppm` |
| #327 | `1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b` | `analysis/r12_fully_fresh_second_moment` |
| #367 | `71d8af2349acfc9cd77a1e15d98aafa6a711441b` | `analysis/.r12_weighted_integration` |
| #376 | `df3852b31db99d9a601c8759fdbfc0919dbe5885` | `analysis/.r12_explicit_order_tail` |
| #380 | `f8485e63239610e94efaef24d263f73537dad0f9` | `analysis/.r12_cube_root` |
| #1174 | `4cdf769f052c159a84baeed12cc673a5a8f04725` | `analysis/zero-event-conditional-marker-43` |
| #1177 | `d287b230ec84ce2b5ee4de55316ba8538bb95ec4` | `analysis/zero-event-joint-marker-convex-minorant` |
| #1484 | `07fae0785f49e42c7834d71d8e4ace1ab4853c81` | `analysis/a303656-zero-event-paid-seven-marker-capacity` |
| #1488 | `52a45c62a70c9ea889cac0c9e3dbee2237d4671d` | `analysis/a303656-zero-event-paid-seven-actual-phase-winner` |
| #1491 | `8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c` | `analysis/a303656-zero-event-paid-seven-two-row-capacity` |
| #1520 | `d94cb68f2e1ed41d6db1924a28d6455c13435d8a` | `analysis/a303656-zero-event-active31-three-row-global-cohort` |
| #1522 | `71f50cfcac66c225b66aa1b789e0ac0027804eca` | `analysis/crt-all-early-veto-projection` |
| #1529 | `dde725a74d7c85258f0a086ea28888298dd135af` | `analysis/crt-three-row-all-physical-addresses` |
| #1534 | `85017e9e06975689683a3c1632d3874f609cc836` | `analysis/finite-window-explicit-stop-raw-gaussian-gate` |
| #1548 | `635fd6d6e473fec8aa9da730e89c61599eefafb4` | `analysis/actual-gaussian-shift-effective-raw-moment` |
| #1560 | `376fa9986285fa1a6bc3cbc0725478ebe3096f89` | `analysis/effective-real-window-all-216-class-bounds` |
| #1587 | `23a992041d3ceec1d570f574b268b84066399b50` | `analysis/odd-slice-split-fiber-cube-root-gain` |
| #1589 | `5f45b8662a3fa3c26a6478735cf025871f167276` | `analysis/explicit-real-window-improved-stopping-caps` |
| #1592 | `27496280c675f3af9ed72a1aeb078505c6a8a8a2` | `analysis/multiplicative-order-double-exponential-threshold` |
| #1616 | `a164aa50b5a50b47ff4acd3345e9885ed4f685de` | `analysis/actual-signed-soft-threshold-finite-window-cap` |
| #2056 | `adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc` | `analysis/analysis/pro_all43_strict_asymptotic` |
| #2057 | `44316a4502ed45df8908caa74749ac0c0664dcf1` | `analysis/analysis/pro_effective_window_174` |
| #2060 | `33075aeebf44e6392d59cb35d9ada86ae17f3936` | `analysis/shared-43-127-actual-window-224201493278458` |
| #2077 | `5f185f872d60bcf0a21708edd9cb3858251b1278` | `analysis/quadratic-hermite-gap-effective-window-135` |
| #2081 | `b413989539d4656a9ecfe1e6ca25c7bd6e0aaaab` | `analysis/two-base-fourier-packed-tail-effective-window-127` |
| #2085 | `e56e0dc5c71d01d79f741618a28e33866f2c753a` | `analysis/refined-two-base-packed-deep-powers-effective-123` |
| #2091 | `997ba505b28b4379bc48152b0cb01557d4a26d4d` | `analysis/selected-marked-primes-reference-effective-window-117` |
| #3725 | `9d78cf8cc177790d847ec9266b3ff837cdcc1cef` | `analysis/wave3/X5` |

引文取自 Samsen 的 A303656 repository。原项目的 MIT License 随附。 [LICENSE](https://github.com/Samsen879/a303656/blob/0edeb6280e93a646435948b27e6ac60c786fc49a/LICENSE)

## 先核对影响整条结论的解析门

### Shared exponents、独立 CRT targets（`shared_model`）

覆盖所列结论的逻辑或计算门。适用 #166、#238、#327、#1529、#1592、#2056、#2091。论证在当前或交叉引用的固定文件内。

~~~~text
Use the same two Haar exponent indices in all rows and independent uniform target coordinates modulo \(m_p=p\) for inert primes and \(m_p=p^2\) for split primes \(p\ge5\). The two bases are 9 and \(5^{18}\); \(5^d=0\bmod25\) is the late-exponent row at 5. Set \(\delta_y=\prod_{5\le p\le y}(1-1/m_p)\); \(S_y\) is the surviving exponent mass divided by \(\delta_y\). Put \(A_5=1/10\) and \(A_p=1/\max(\operatorname{ord}_{m_p}9,\operatorname{ord}_{m_p}5^{18})\) otherwise. Fixing one exponent proves the terminal label atomic bound \(A_p\).
~~~~

独立的是各素数目标坐标。两个指数在各行共享。#166 的 split rows 用 p²，#238 后的惯性筛另用 Gaussian 投影。 [#166 `README.md` L11](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md#L11) · #166 `LINEAR_CONDITIONAL_VARIANCE.md` L41–139 · #238 `README.md` L26–32 · #212 `README.md` L17–25

### 实际 Gaussian L² 逼近（`actual_l2`）

覆盖所列结论的逻辑或计算门。适用 #238、#327、#1529、#2056。证明见先前固定 PR，外部定理只引用。

~~~~text
**Theorem.** For fixed q, the real squared error between V_X and pi H_q(n) tends to L−pi²||H_q||², where L is the actual second moment from [#197](https://github.com/Samsen879/a303656/pull/197). Furthermore, put T=floor(sqrt(log log X)) and Q(X)=lcm(1,…,max(1,T)). Then the real mean squared error between V_X and pi H_{Q(X)}(n) tends to zero. These statements do not assume that the analogous indicator error vanishes.
~~~~

渐近链的逻辑前提。#197 使用实际移位的两个端点及 Chamizo Theorem 1.1。#166 本身的量词是局部概率。 [#208 `README.md` L11](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md#L11) · #208 `README.md` L13–30 · #197 `README.md` L11–36 · #212 `README.md` L31–41 · #238 `README.md` L51 · [Chamizo](https://doi.org/10.1007/s00009-021-01959-3)

### Split-coordinate 投影和闭零集转移（`split_zero_transfer`）

覆盖所列结论的逻辑或计算门。适用 #238、#327、#1529、#2056。证明见先前固定 PR。

~~~~text
Nonnegativity gives the opposite implication for zeros: on E(H|F_T)=0 one has H=0 almost surely. Hence the zero event is F_T-measurable up to null sets for every finite T.

Let F be the sigma-algebra of all nonsplit coordinates. Enumerate the split primes and increase initial finite sets T. Given F and the coordinates in T, the conditional expectation of the zero event equals its expectation given F alone, by independence of the coordinates in T from the remaining split coordinates conditional on F (the event is F_T-measurable). As T exhausts the splits, this conditional expectation tends to the event indicator. Therefore {H=0} is F-measurable, and is exactly {E(H|F)=0} up to null sets. This step uses only finite positive products, not the potentially vanishing product over all split primes.
~~~~

只使用有限正乘积。实际 V_X=0 的含义是无所求表示，Portmanteau 只转移闭集 {0}。每个固定切片使用自己的实际分母。 [#212 `README.md` L13–15](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md#L13-L15) · #212 `README.md` L7–15 · #212 `README.md` L19–29 · #212 `README.md` L31–41 · #238 `README.md` L26–32 · #238 `README.md` L51

### 局部 martingale 条件方差与零事件（`linear_166`）

覆盖所列结论的逻辑或计算门。适用 #166。论证在当前或交叉引用的固定文件内。

~~~~text
If the old unnormalized surviving mass is \(a=\delta_{p-}S_{p-}>0\), each new-row posterior atom \(w_t\le A_p/a\). The step ratio is \((1-w_{N_p})/(1-1/m_p)\); its conditional variance is \((m_p\sum_t w_t^2-1)/(m_p-1)^2\). Orthogonality and the martingale property give
\[
 \operatorname{Var}(S_\infty\mid\mathcal F_y)\le S_y C_y,\qquad
 C_y=\sum_{p>y}\delta_{p-}^{-1}m_p A_p/(m_p-1)^2 .
\]
The tail below is summable, also giving \(L^2\) convergence. Conditional Cauchy–Schwarz yields \(\mathbb P(S_\infty=0)\le C_y\,\mathbb E(1/S_y)\). The inverse moment checker independently replays all 3,802 rows through 35803, 36 phases, and the all-old-fiber covering/cost certificate; it gives \(10769/9040\) as an upper bound. Conditional Jensen gives the same bound at 35801. The scan through \(10^7\) computes coefficients only; it does not certify a viable full panel at that cutoff.
~~~~

在 Y=35801 使用 C_Y·E(1/S_Y)。35803 的逆矩经 conditional Jensen 传到 35801。 [#166 `README.md` L13–18](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md#L13-L18) · #166 `LINEAR_CONDITIONAL_VARIANCE.md` L99–140 · #166 `LINEAR_CONDITIONAL_VARIANCE.md` L212–283 · #166 `LINEAR_CONDITIONAL_VARIANCE.md` L343–384

### 低模 216 核与共目标冻结选择（`phase_gate`）

覆盖所列结论的逻辑或计算门。适用 #238、#327、#1529、#1592、#2056、#2091。论证在当前或交叉引用的固定文件内。

~~~~text
**共同目标与五行选择。** 固定低目标格 \(r\bmod216\)。36 个相位写作 \(c=c_0+2u,\ d=d_0+18v\)。所有行共用同一对 Haar 指数 \(u,v\)，不同素数的目标坐标独立。模 \(27\) 的最终 \(3^c\) 为零，保留 ternary 余量为单位或 \(9,18\bmod27\) 的相位。对高惯性素数，\(9\) 和 \(5^{18}\) 的阶均为奇数。积分 \(u\) 的二进部分时，\(9^u\) 均匀遍历固定模 \(8\) 类的提升，所以对每个相位得到精确的低核 \(\kappa=(1,2,2,0,1,2,0,0)\)。再保留 \(\kappa_\phi>0\) 的相位，记集合为 \(J_r\)。低三进 Gaussian 核为 \(4/3\)。由 #212 分裂坐标投影，真实 Gaussian 终端 \(H\) 的零事件蕴含
\[
0=H^-\ \ge\
\frac1{24}\prod_{p\equiv3(4)}(1-p^{-2})
\sum_{\phi\in J_r}\kappa_\phi S_\infty^\phi .
\]
这里 \(S_y^\phi\) 是仅按 \(7\le p\le y\) 的惯性行筛掉标签命中后，以 \(\prod(1-1/p)\) 归一化的存活质量。
~~~~

低模核限定可用相位，同一地址只取一个赢家。#238 与后续版本均从共同五行地址得到赢家。 [#238 `README.md` L26–32](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L26-L32) · #238 `README.md` L26–39 · #212 `README.md` L17–29 · #367 `README.md` L3–7

### 条件 inverse moment 与 four pencils（`inverse_238`）

覆盖所列结论的逻辑或计算门。适用 #238、#327。论证在当前或交叉引用的固定文件内。

~~~~text
**条件逆矩与完整尾。** 普通步骤中，若新行模数为 \(p\)，后验最大标签原子至多 \(1/q\)，则该步的逆矩因子至多 \(1+(p-q)/(p^2(q-1))\)。四个 pencil 步骤对每个旧纤维分别估计。任一非空行集的同时碰撞概率至多 \(1/\ell\)，因为其中任一行在至少一轴上读到阶为 \(\ell\) 的新位。至多两个零目标时使用轴与非零排除上界，三个以上零目标的概率至多 \((\sum 1/p)^3/6\)，并使用几何证书的全纤维存活下界。对归一化步长 \(R\) 应用 \(\mathbb E(1/R)=1+\mathbb E((R-1)^2/R)\)，再用 Jensen 混合旧纤维，即得程序中的四个条件因子。因子对任意旧后验成立，故可用于前五行选定的相位。条件 Jensen 将证书的 \(35803\) 端点转到 \(Y=35801\)，给出 \(\mathbb E(1/S_Y^\Phi\mid\mathcal F_B)\le K/S_B^\Phi\)。
~~~~

普通行和四个 pencil 因子要求对任意旧后验成立。逆矩经 Jensen 降端点，保存 K 区别于 K7。 [#238 `README.md` L41](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L41) · #238 `README.md` L34–49 · #238 `verify_228.py` L48–84 · #166 `LINEAR_CONDITIONAL_VARIANCE.md` L343–384

### Phase-wise linear tail、Cantelli 与凹性（`cantelli_238`）

覆盖所列结论的逻辑或计算门。适用 #238。论证在当前或交叉引用的固定文件内。

~~~~text
条件 Cauchy–Schwarz 给出 \(\Pr(S_\infty^\Phi=0\mid\mathcal F_Y)\le (C_*/S_Y^\Phi)/(1+C_*/S_Y^\Phi)\)。再用凹性和条件逆矩，得到每格界 \(q_r=C_*KK_r/(1+C_*KK_r)\)，最后等权平均 216 格。
~~~~

同一相位在种子选择后冻结。方差尾系数在非线性分母中出现，冻结总系数后才按加法项分配贡献。 [#238 `README.md` L49](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L49) · #238 `README.md` L41–49 · #238 `README.md` L64–68

### Fully fresh second moment 和混合递推（`fresh_tail`）

覆盖所列结论的逻辑或计算门。适用 #327、#1529、#1592、#2056、#2091。论证在当前或交叉引用的固定文件内。

~~~~text
Fix the entire history at Y = 35801. Write W = E(S^2 | F_Y) and m = S_Y. At a fully fresh row, replace W by (1+d)W. At all other rows retain the linear bound c*S from #326, which gives an additive increment at most c*m by the martingale property. The original normalized linear budget is C = 271772074279126736580 / 10^24. Deleting the exact certified ledger entries for the selected fully fresh rows subtracts D = 759407019371064967 / 10^24. On those rows the sum of all-phase upper bounds for d is E = 291803558458345998 / 10^24. Here D is part of the additive certificate, not a subtraction of a lower or conjectural value of the variance. Both classes retain upward rounding and all rows beyond 10^7 remain in the original residual budget.

For every finite terminal time the additive increments can each be multiplied by at most the full product of (1+d), bounded by 1/(1-E): use 1+d <= 1/(1-d) and product (1-d) >= 1-sum d. The original finite linear bound gives L2 convergence. Thus, at every history with m > 0, the terminal conditional variance divided by m^2 is bounded by alpha+beta/m, where alpha = E/(1-E) and beta=(C-D)/(1-E). The bound is applied on the positive seed histories used by #238.
~~~~

只有两轴分别与完整旧阶 LCM 互素才能用先验卷积能量；其他行继续线性收费。#327 README L28 的 p=45127 为冻结反控。 [#327 `README.md` L15–17](https://github.com/Samsen879/a303656/blob/1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b/analysis/r12_fully_fresh_second_moment/README.md#L15-L17) · #327 `README.md` L7–17 · #326 `README.md` L9–39 · #327 `verify_fresh.py` L39–88

### Cantelli 的 secant 及切片平均（`secant_327`）

覆盖所列结论的逻辑或计算门。适用 #327。论证在当前或交叉引用的固定文件内。

~~~~text
With f(x)=x/(1+x), conditional Cantelli followed by the #238 inverse-moment bound and concavity of f yields the new per-cell bound g(q)=f(alpha+(beta/C0)*q/(1-q)), C0=273/10^6, where q denotes the original per-cell Cantelli expression after the inverse-moment step. Here alpha is nonnegative and 0 < beta/C0 < 1. Indeed, with s=beta/C0 the denominator in the fractional-linear expression for g is (1+alpha)+(s-1-alpha)q; g' is positive and g'' is nonnegative on the certified range. Use the secant from zero to the original certified worst cell to propagate the original averaged upper bound. The real-integer transfer from #208/#212 on each fixed mod-216 slice then gives:
~~~~

代入 #238 上取整后的平均和最大切片，不重新优化 secant。 [#327 `README.md` L19](https://github.com/Samsen879/a303656/blob/1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b/analysis/r12_fully_fresh_second_moment/README.md#L19) · #327 `README.md` L17–22 · #327 `verify_fresh.py` L85–98

### 七行 inverse budget 和两点 terminal envelope（`terminal_envelope`）

覆盖所列结论的逻辑或计算门。适用 #1529、#1592、#2056、#2091。证明见先前固定 PR。

~~~~text
At seed size k, put `m=(k/1575)/d0`, `r=beta/(A m)`. The envelope is

    F(a,r)=E+r/[A(r+u)]*[1+(u-1)/(r+(u-1)/(u a-1))].
~~~~

用于物理地址原始分数和后续 head。冻结 (C,D,E)、A、beta、a、r 和 u=7/4；源文件中的 u 不是七行局部归一化乘积。 [#2056 `all43-proof.md` L122–124](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/all43-proof.md#L122-L124) · #1488 `README.md` L22–34 · #1484 `README.md` L31–54 · #1174 `README.md` L15–21 · #2057 `LOW_HEAD_PROOF.md` L44–85

### Already-paid 379 与 K7 条件续段（`k7_379`）

覆盖所列结论的逻辑或计算门。适用 #1529、#1592、#2056、#2091。证明见先前固定 PR。

~~~~text
它们的 \(u\) 阶均不含 \(27\)。在原生种子 `566731091`、相位 \((0,5)\) 的活点 \((u,v)=(0,0)\) 上，三个提升 \(u=0,315,630\) 的 379 读值是 **94、41、144**。379 原条件因子是 \(1+188/143641=143829/143641\)，故
\[
K_7=K_6\,\frac{143641}{143829},\qquad
K_6=K_5\,\frac{73441}{73575}.
\]
271 的因子只移出一次。2971 留在续段中并保留原 \(q=2\)，4159 到达时的已揭示行集合也与冻结证书相同。[原 \(K_5\) 预算 #367](https://github.com/Samsen879/a303656/pull/367/files)
~~~~

移出 271、379 的因子各一次。#1484 的 2971 反控界定跨行私人位假设。K7 没有独立加法份额。 [#1484 `README.md` L20–25](https://github.com/Samsen879/a303656/blob/07fae0785f49e42c7834d71d8e4ace1ab4853c81/analysis/a303656-zero-event-paid-seven-marker-capacity/README.md#L20-L25) · #1484 `README.md` L12–27 · #1488 `README.md` L55–57 · #1484 `paid379.py` L24–80

### 同一 Haar 指数的 single/pair capacity（`capacity`）

覆盖所列结论的逻辑或计算门。适用 #1529、#1592、#2056、#2091。证明见先前固定 PR。

~~~~text
对任意两行 \(i,j\)，令 \(h_{ij}(a,b)\) 是**同一对 Haar 指数**产生联合标签 \((a,b)\) 的先验容量。在两轴分别取实际乘法阶的最小公倍数，直接构造这个联合分布。给定冻结种子和赢家相位，若活质量为 \(\rho=k/1575\)，则联合后验满足
\[
\rho\,w_{ij}(a,b)\le h_{ij}(a,b).
\]
将联合容量降序填满 \(\rho\)，再归一化，得到碰撞能量上界 \(e_{ij}\ge\sum_{a,b}w_{ij}(a,b)^2\)。

对任一非空行集 \(S\)，两份独立抽取的**完整后验指数**在 \(S\) 上同时撞标签的概率，至多是
\[
\min\bigl(\{e_i:i\in S\}\ \cup\
          \{e_{ij}:i,j\in S,\ i<j\}\bigr).
\]
因为 \(S\) 上同时撞标签蕴含每一个所列的单行和两行事件。二阶矩展开中，这些概率的系数均为正，可以逐项替换。七行只需 21 张联合容量表和 127 个非空子集。实现将各能量向上舍入至 \(10^{-18}\)，再与原单行方差上界取较小值。支持下界 \(\ell\) 沿用原单行原子界。
~~~~

Subset collision 使用单行及成对的最小上界；因此不能用边际乘积替代。#2056 的 gate 选择更弱的单行比较上界。 [#1491 `README.md` L9–20](https://github.com/Samsen879/a303656/blob/8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c/analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md#L9-L20) · #1484 `README.md` L29–46 · #1488 `README.md` L22–34 · #2056 `projection-gate.md` L46–76

### 实际有限窗平方、signed mixed 和物理端点（`window_validity`）

覆盖所列结论的逻辑或计算门。适用 #2091。证明见先前固定 PR，外部定理只引用。

~~~~text
对 \(g=(1-H/t)_+\)，有 \(E_rg^2\le B_r+At/3\)。逐点地

\[
{\bf1}_{Y=0}\le g^2+(Y-H)^2/t^2-2g(Y-H)/t.\tag{8}
\]

实际有符号混合项由 Cauchy、(4) 和两个实际端点控制。固定切片的 Haar
测试平方范数为 \((B_r+At/3)/216\)；全窗则没有分母 216。
真实分母转换可用 \(f=217\)（切片）或 \(f=1+10^{-18}\)（全窗）。
若把各端点上界都压到 \(\varepsilon=2^{-220}\)，一个统一充分付款为

\[
\Delta=\frac{At}{3}
 +\frac{f(R+\Phi+3\varepsilon)}{t^2}
 +\frac{2f}{t}\left[\sqrt{V\Phi}+3\varepsilon\right],\tag{9}
\]

其中全窗 \(V=225\cdot10^{-6}+At/3\)，切片
\(V=(227\cdot10^{-6}+At/3)/216\)。切片再付 \(10^{-18}\) 的 TV 预算；
全窗再付 \(2\cdot10^{-18}\) 的 TV 与权重预算。
~~~~

有限证书使用实际端点、真实整数分母、TV 和 signed mixed term。解析的原始移位常数沿用 #1548；外部谱与移位输入在其 README 中标注。 [#2057 `FINITE_WINDOW_THEOREM.md` L250–269](https://github.com/Samsen879/a303656/blob/44316a4502ed45df8908caa74749ac0c0664dcf1/analysis/analysis/pro_effective_window_174/FINITE_WINDOW_THEOREM.md#L250-L269) · #2057 `FINITE_WINDOW_THEOREM.md` L195–238 · #2057 `FINITE_WINDOW_THEOREM.md` L271–286 · #1548 `README.md` L5–57 · #1616 `README.md` L26–60 · [Chamizo](https://doi.org/10.1007/s00009-021-01959-3) · [Kim–Sarnak](https://doi.org/10.1090/S0894-0347-02-00410-1)

### Soft test 的 Hermite gap 及 23/4 门（`window_soft`）

覆盖所列结论的逻辑或计算门。适用 #2091。证明见先前固定 PR。

~~~~text
The established pointwise comparison \(H\ge (8\kappa_\phi/(225C_{\rm sp}))S_A\), with \(\kappa_\phi\ge1\), now gives
\[
\mathbb E(1-H/t)_+^2\le B_{\rm head}
\quad\text{for}\quad
(225/8)t C_{\rm sp}\le(23/4)\beta .
\]
~~~~

以同一冻结 head 控制平方 soft test。#2077 明说 lower support ell 属于七行 R，不能作为 S_Y/m 的 pointwise lower bound。 [#2077 `README.md` L50–55](https://github.com/Samsen879/a303656/blob/5f185f872d60bcf0a21708edd9cb3858251b1278/analysis/quadratic-hermite-gap-effective-window-135/README.md#L50-L55) · #2077 `README.md` L9–46 · #2057 `LOW_HEAD_PROOF.md` L1–41 · #2091 `verify.py` L68–101

## 按权重核对解析项

### #166 inert odd-order dyadic remainder（`166_inert_tail`）

97.918385879233%（`166-x5`）。适用 #166。项目推导在固定文件内，外部定理只引用。

~~~~text
On a dyadic inert block \((P,2P]\), the order \(d=\operatorname{ord}_p(9)\) is odd and primes of given order divide \(9^d-1\). For integer \(j\ge1\), summing the \(j\) small odd orders and bounding the rest by \(\pi(2P)-\pi(P)\) gives reciprocal order sum at most
\[
 [j\log9+(7/5)P/(2j+1)]/\log P.
\]
Taking \(j=\lfloor\sqrt{7P/22}\rfloor\), \(\log9<11/5\), gives less than \((5/2)\sqrt P/\log P\). Since \(\log p/p\) decreases on this block, the inert part uses exactly this reciprocal sum times \(g\,(\log P)/P\), with the common factor \((H/(H-1))^2\) for \((1-1/m_p)^{-2}\). Summing gives \(g(5/2)(2+\sqrt2)/\sqrt H\) times that factor. At split \(p\), the order of 9 modulo \(p^2\) is greater than \(2\log p/\log9\); sum \(1/p^2<1/H\). With \(2+\sqrt2<41/12\) and integral square root, the combined remainder is bounded by
\[
 g\left(\frac H{H-1}\right)^2
 \left(\frac{205}{24\lfloor\sqrt H\rfloor}+\frac{11}{10H}\right).
~~~~

README 使用 (log p)/p 单调性、(H/(H-1))² 和整数 sqrt；详细 note 的早期更松版本只用于定位先前论证。 [#166 `README.md` L24–31](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md#L24-L31) · #166 `README.md` L22–31 · #166 `EXPLICIT_TERMINAL_ZERO_BOUND.md` L74–110 · #166 `EXPLICIT_TERMINAL_ZERO_BOUND.md` L112–188 · [Rosser–Schoenfeld](https://doi.org/10.1215/ijm/1255631807)

### Inert-only Mertens 归一化（`238_mertens`）

96.543469149285%（`327-global`）。适用 #238、#327、#1529、#1592、#2056、#2091。项目推导在固定文件内，外部定理只引用。

~~~~text
Conditional orthogonality and the martingale mean identity give the full-tail bound by summing the coefficients. For \(p>T\), rewrite \(\delta_{\rm old}^{-1}\) as the full Mertens product below \(p\), times \(1/3\) for 2 and 3, times the product of \(1-1/q\) over previous split primes. The latter is bounded above by \(r_T\xi_Y\), since \(1-1/q=(1+1/q)^{-1}(1-1/q^2)\). The remaining factors are the explicit Mertens bound and \((T/(T-1))^2\), as in the verifier. This also shows why the infinite tail cannot be replaced by the finite table.
~~~~

分裂素数修正 r_T·xi_Y 乘在所有无限阶尾项上，解析系数为共同乘数。 [#238 `README.md` L68](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L68) · #238 `README.md` L64–68 · #166 `README.md` L22 · #238 `verify_228.py` L155–169 · [Rosser–Schoenfeld](https://doi.org/10.1215/ijm/1255631807)

### Cyclotomic 小阶尾（`238_small_order`）

48.308891681736%（`327-global`）。适用 #238、#327、#1529、#1592、#2056、#2091。论证在当前或交叉引用的固定文件内。

~~~~text
### Details of the order-tail estimate

Let \(w(d)=\min(1,D^2/d^2)\), \(T=10^7,\ D=3833\), and \(d=\operatorname{ord}_p(9)\). If \(p>T\) is in the small-order part then \(1/p\le w(d)/T\). The distinct primes of order \(d\) divide \(\Phi_d(9)\), whose log is at most \(\varphi(d)\log 9+9/64\): in the cyclotomic product bound the correction by \(\sum_{j\ge1}(9^j-1)^{-1}\le9/64\). Since these orders are odd, set \(A(x)=\sum_{d\le x,\ d\ {\rm odd}}\varphi(d)/d\) and \(B(x)=\sum_{d\le x,\ d\ {\rm odd}}1/d\). Möbius expansion and counting odd multiples with error at most \(1/2\) give
\[
A(x)\le \frac{4x}{\pi^2}+\frac12B(x)+\frac{x}{2}\sum_{k>x,\ k\ {\rm odd}}k^{-2}.
\]
Here \(B(x)\le1+\frac12\log x\) by the decreasing integral over intervals of length 2; the last term is at most \(1/4+1/(2x)\) by that same integral from the first odd integer above \(x\). Thus for \(x\ge1000\), \(A(x)\le4x/\pi^2+\frac14\log x+751/1000\). Integrating \(A\) and \(B\) against \(2D^2t^{-3}\,dt\) from \(D\) to infinity gives the weighted sums against \(w\), yielding exactly the small-order expression in the checker.
~~~~

奇阶的 Möbius、分部求和及 log Phi_d(9)；#326 与 #327 之后保留 p>10^7 的原尾。 [#238 `README.md` L54–60](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L54-L60) · #238 `README.md` L43–47 · #238 `README.md` L54–60 · #238 `verify_228.py` L161–165

### Brun–Titchmarsh 大阶尾及负下端点（`238_large_order`）

48.234577467549%（`327-global`）。适用 #238、#327、#1529、#1592、#2056、#2091。项目推导在固定文件内，外部定理只引用。

~~~~text
For large order, comparison with \((\sqrt T/D)(\log p)/p^{3/2}\), then partial summation against \(\pi(t;4,3)\), gives a negative term \(-\log(T)\pi(T;4,3)/(TD)\). In the remaining integral the ratio \(((3/2)\log t-1)/\log(t/4)\) is at most \(115/73\) for \(t\ge T\), using \(\log T>16,\ \log4<7/5\). Integrating \(t^{-3/2}\) gives \(230/(73D)\). Below \(T\) the checker uses the larger of the two true orders, not the estimate based on 9 alone.
~~~~

大阶正式使用正积分与负端点两项；代码用有限扫描的 pi(T;4,3)=332398（含 3）。 [#238 `README.md` L62](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L62) · #238 `README.md` L43–47 · #238 `README.md` L62–68 · #238 `verify_228.py` L155–170 · [Montgomery–Vaughan](https://doi.org/10.1112/S0025579300004708)

### 纤维碰撞、先验原子和有限替换（`326_fiber`）

0.438860089209%（`327-global`）。适用 #327、#1529、#1592、#2056、#2091。论证在当前或交叉引用的固定文件内。

~~~~text
- **纤维碰撞。** 令 \(\nu_\xi\) 为旧指数纤维 \(\xi\) 上的标签分布。由凸性，
  \[
  m\left(\sum w_t^2-\frac1p\right)
  \le \int_{\rm 存活}\left(\sum\nu_\xi(t)^2-\frac1p\right)d\xi
  \le \mathbb E_\xi\sum\nu_\xi(t)^2-\frac1p .
  \]
  最后一步使用被积项非负。只需便宜上界时取 \(1/\max(a,b)-1/p\)。精算时设 \(H_j\) 为阶 \(j\) 的乘法子群，\(L=\operatorname{lcm}(A,B)\)，\(\ell=\operatorname{lcm}(a,b)\)。对相位 \((c,d)\)，相对陪集在 \(5^d3^{-c}H_L/H_\ell\) 上均匀。故可对这 \(L/\ell\) 个陪集取**平均碰撞率**，再取最坏相位。即使存活后验偏向某些陪集，这个上界仍成立。
- **先验原子。** 若真实先验最大原子为 \(\mu\)，则 \(mw_t\le\mu\)，所以
  \[
  m\left(\sum w_t^2-\frac1p\right)
  \le\min(m,\mu)-m/p\le(1-1/p)\mu .
  \]
~~~~

重算上界之间相减。全部有限尾的便宜界和 66 行精算是两个分开的变化。 [#326 `README.md` L28–39](https://github.com/Samsen879/a303656/blob/d500629173b741501781f839e681b50d8471c9e7/analysis/research/r12_combined_tail_226779ppm/README.md#L28-L39) · #326 `README.md` L9–39 · #326 `README.md` L46–58 · #326 `replay.py` L76–138

### #166 split-square remainder（`166_split_tail`）

0.003987274885%（`166-x5`）。适用 #166。项目推导在固定文件内，外部定理只引用。

~~~~text
Taking \(j=\lfloor\sqrt{7P/22}\rfloor\), \(\log9<11/5\), gives less than \((5/2)\sqrt P/\log P\). Since \(\log p/p\) decreases on this block, the inert part uses exactly this reciprocal sum times \(g\,(\log P)/P\), with the common factor \((H/(H-1))^2\) for \((1-1/m_p)^{-2}\). Summing gives \(g(5/2)(2+\sqrt2)/\sqrt H\) times that factor. At split \(p\), the order of 9 modulo \(p^2\) is greater than \(2\log p/\log9\); sum \(1/p^2<1/H\). With \(2+\sqrt2<41/12\) and integral square root, the combined remainder is bounded by
\[
 g\left(\frac H{H-1}\right)^2
 \left(\frac{205}{24\lfloor\sqrt H\rfloor}+\frac{11}{10H}\right).
~~~~

p² 阶的下界与平方倒数和，公用 Mertens 乘数与 inert 项相同。 [#166 `README.md` L28–31](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md#L28-L31) · #166 `README.md` L22–31 · #166 `EXPLICIT_TERMINAL_ZERO_BOUND.md` L190–217 · #166 `replay_665.py` L35–44 · [Rosser–Schoenfeld](https://doi.org/10.1215/ijm/1255631807)

### #1592 有效分支的 cube-root 和真实整数归一化（`1592_cube`）

0.001366586954%（`1592-global`）。适用 #1592。证明见先前固定 PR。

~~~~text
当 \(X\ge2^{2^{1280}}\) 时，\(C\ge2^{1279}\)。对数项按其在此范围的单调上界计算，得到 \(\eta_X<2^{-400}\)。两个窗口比较误差各小于 \(10^{-18}\)。因此可以逐项代入上一轮的冻结立方根预算，得到开头三条数值。
~~~~

与 #2091 的 soft-test 有效分支不同。2^(-400) 只进入立方根误差上界，#2056 只取 #1592 的原表。 [#1592 `README.md` L88](https://github.com/Samsen879/a303656/blob/27496280c675f3af9ed72a1aeb078505c6a8a8a2/analysis/multiplicative-order-double-exponential-threshold/README.md#L88) · #1592 `README.md` L17–67 · #1592 `README.md` L78–88 · #1589 `README.md` L21–58 · #1560 `README.md` L54–87 · #380 `README.md` L1–27 · #1587 `README.md` L1–20 · #376 `README.md` L1–25 · #1534 `README.md` L1–24

### Joint 43/127 channel、bucket 条件 Jensen（`2060_joint`）

0.000238186982%（`2091-117`）。适用 #2091。证明见先前固定 PR。

~~~~text
Write \(H_{43}(x)\) and \(H_{127}(y)\) for the hit counts and \(H(x,y)\) for their joint hit count on that channel. I refined the proposed two-bucket test by partitioning the 127 targets according to their occupancy on the unconditioned, phase-specific \(63\times7\) exponent box. For a bucket \(S\) of size \(s\), the exact conditional mean of the normalized seven-row survival \(R\) is
\[
\mu_{x,S}
 =\frac{43\cdot127}{42\cdot126}
 \frac{s(n-H_{43}(x))-\sum_{y\in S}H_{127}(y)
                    +\sum_{y\in S}H(x,y)}{sn}.
\]
The numerator is inclusion–exclusion on the same labels. The other five target factors average to one for each fixed label. Thus the calculation uses independence of the *target CRT coordinates* and preserves the dependence of the two label images.
~~~~

共享 u、v，保留交集项；取两种 refund 下界的较大值后仍只扣一次。s=117 的 head 取 #2060。 [#2060 `README.md` L17–24](https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/README.md#L17-L24) · #2060 `README.md` L13–36 · #2060 `README.md` L38–44 · #1177 `README.md` L12–23

### 选入昂贵 marks 与 near mixed-cofactor tail（`2091_near_packing`）

0.000227236743%（`2091-117`）。适用 #2091。当前推导沿用先前固定 PR。

~~~~text
The residual separates into missing primes between \(Z\) and \(Y\), all of which have \(D_p>T\), and the far marked tail above \(Y\). [Independent \(s=123\) replay](https://github.com/Samsen879/a303656/pull/2085/files)

### Complete tail, including the new primes’ deep powers

For the near missing primes, the marked integral starts at \(T\). The established two-base bound on reciprocal prime mass, up to \(t=Z/1024\), is
\[
\frac{Z/(Z-1)}{\log Z}\,\frac{32}{5}Z^{-2/5}t^{3/5}.
\]
Integrate this against \(F(t)/t^2\), where \(F(t)\le(6/5)\log t+2/5\) includes the **entire mixed-cofactor mass**. Using \(T\ge Z^{2/3}/8704\) and \(\log T\le(2/3)\log Z\) gives a near bound of \(517Z^{-2/3}\), including the old one-base allowance above \(Z/1024\). The far marked sum is bounded by \((113/20)Y^{-4/7}\) using the verified \(s=123\) estimate at \(Y\).
~~~~

Near 积分从 T 开始，F(t) 包含全部 mixed cofactors；分配 log Q 的补充额度，验证器只证整数参数门，不枚举所选大素数。 [#2091 `README.md` L29–37](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L29-L37) · #2091 `README.md` L7–29 · #2091 `README.md` L60 · #2081 `README.md` L5–31 · #2085 `README.md` L7–34 · #2057 `PACKED_PRIME_MIXED_TAIL.md` L45–174

### Far marked tail 的 113/20 常数（`2091_far_packing`）

0.000137516353%（`2091-117`）。适用 #2091。证明见先前固定 PR。

~~~~text
Integrate this against \(F(t)/t^2\), where \(F(t)\le(6/5)\log t+2/5\) includes the **entire mixed-cofactor mass**. Using \(T\ge Z^{2/3}/8704\) and \(\log T\le(2/3)\log Z\) gives a near bound of \(517Z^{-2/3}\), including the old one-base allowance above \(Z/1024\). The far marked sum is bounded by \((113/20)Y^{-4/7}\) using the verified \(s=123\) estimate at \(Y\).
~~~~

Far 部分用 cutoff Y 满足更强的 3^76 和 log≥82 条件；近段 log-mass 用较弱的 packing gates。 [#2091 `README.md` L37](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L37) · #2085 `README.md` L25–34 · #2091 `README.md` L60 · #2091 `verify.py` L27–32 · #2091 `verify.py` L89–104

### Convex slack 与 conditional Jensen（`2056_convex`）

0.000089301282%（`2056-global`）。适用 #2056、#2091。证明见先前固定 PR。

~~~~text
Let R be the normalized seven-row survival mass conditional on one native
seed and one phase. The frozen computation supplies support ell>0 and a
variance upper bound V, with E R=1. Put b=1+V/(1-ell). The prior inverse
bound has the exact nonnegative slack

    psi(x)=(x-ell)(x-b)^2/(ell b^2 x),  x>b;
    psi(x)=0,                          x<=b.

It is convex. For x>=b, psi'(b)=0 and
`psi''(x)=2/(ell b^2)-2/x^3>0`, so it is also increasing there.
Conditional Jensen gives the valid strict-improvement mechanism

    E(1/R) <= 1+V/(ell b)-E psi(E[R|target43]).          (1)

For fixed x>b, psi decreases when either ell or b increases. The separate
independently verified projection gates therefore allow the uniform pairs

    ell <= 479/500, b <= 251/250,   when c+d is even;
    ell <= 467/500, b <= 401/400,   when c+d is odd.     (2)
~~~~

在同一 V 与 ell 的原始 inverse budget 里扣一次 Jensen slack；#1177 给原二次 minorant 的来源。 [#2056 `all43-proof.md` L11–29](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/all43-proof.md#L11-L29) · #1177 `README.md` L5–16 · #2056 `independent-audit.md` L3–13 · #2056 `all43-proof.md` L100–110

### 真实 mod-43 conditional mean 与投影（`2056_channel`）

0.000089301282%（`2056-global`）。适用 #2056、#2091。论证在当前或交叉引用的固定文件内。

~~~~text
For one such state let W(u) count its surviving v mod5 labels at u mod315.
The 43 channel has orders 21 and7. Since gcd(5,7)=1, its second exponent
coordinate remains uniform mod7 after conditioning on the seed. Define

    H_t=sum_(u mod315) W(u)
             *#{v mod7: 3^(c+2u)+5^(d+18v)=t mod43}.

Then `sum_t H_t=7k`, and the exact conditional mean in (1) is

    mu_t=(43/42)*(1-H_t/(7k)).                         (3)

This calculation preserves the shared native exponent variables. The
other six target coordinates average their normalized row factors to one
for each fixed native label; it does not assume independent label images
~~~~

以 gcd(5,7)=1 保持旧 u 轴并均匀提升 v。其余六个 target factors 逐固定标签均值为一。 [#2056 `all43-proof.md` L48–61](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/all43-proof.md#L48-L61) · #2056 `all43-proof.md` L35–79 · #2056 `projection-gate.md` L3–44 · #1522 `README.md` L5–32

### 统一 derivative lower bound（`2056_slope`）

0.000089301282%（`2056-global`）。适用 #2056、#2091。论证在当前或交叉引用的固定文件内。

~~~~text
Its derivative is exactly

    dF/da = r u (u-1)^2
            /{A(r+u)[u-1+r(u a-1)]^2}.

The prior independently verified range is

    r_min=beta*d0/A <=r<=r_max=r_min/(1095/1575),
    a<=a_max=K7*(1+926977884/10^12).

Consequently a common positive derivative lower bound is

    slope=r_min*u*(u-1)^2
       /{A(r_max+u)[u-1+r_max(u a_max-1)]^2}.

Multiplying (5) by K7 and slope, then rounding the resulting score
decrement down at scale 10^18, gives

    even phase decrement: 149656799/10^18,
    odd phase decrement:  253371525/10^18.              (6)
~~~~

应用原逆矩范围和 k≥1095。扣量先向下，再从已向上舍入的原分数扣。 [#2056 `all43-proof.md` L126–145](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/all43-proof.md#L126-L145) · #2056 `all43-proof.md` L112–149 · #1484 `README.md` L40–54 · #2056 `replay.py` L44–53

### 前缀、对角、整周期和 signed mixed（`2091_prefix_period`）

0.000000391858%（`2091-117`）。适用 #2091。证明见先前固定 PR。

~~~~text
The improved main term permits a finite-prefix factor \(101/100\). In Young’s inequality the corresponding additive cost is \(202(1/L_3+1/L_5)<562/\log X\). The smooth and rough costs together are then below \(20000(1+2\log\log X)/\log X\). The complete budget used in the replay is
~~~~

signed 指原 mixed 项，脚本为其支付正的绝对上界。根用整数定向上取；平方及 signed 的 endpoint allowances 独立列项。 [#2091 `README.md` L43](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L43) · #2057 `FULL_PERIOD_L2_PROOF.md` L7–94 · #2057 `FINITE_WINDOW_THEOREM.md` L128–163 · #2057 `FINITE_WINDOW_THEOREM.md` L250–269 · #2091 `verify.py` L103–118

### 旧及新增素数的 missing higher powers（`2091_deep`）

0.000000002868%（`2091-117`）。适用 #2091。当前推导沿用先前固定 PR。

~~~~text
Deep powers of primes at most \(Z\) still cost at most \(5/W\). A selected prime above \(Z\) is included to exponent one, so its missing higher powers must also be paid. Their total is at most
\[
\sum_{p>Z}\frac1{p(p-1)}\le\frac5{4Z}.
\]
~~~~

旧素数深幂预算 5/W，新增 p>Z 入模数一次，仍需支付高幂。 [#2091 `README.md` L39–42](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L39-L42) · #2085 `README.md` L36–44 · #2085 `README.md` L55 · #2057 `PACKED_PRIME_MIXED_TAIL.md` L175–199 · #2091 `verify.py` L101–104

### Split Euler、divisor norm 及 lattice modulus（`2091_split_euler`）

0.000000000000%（`2091-117`）。适用 #2091。项目推导在固定文件内，外部定理只引用。

~~~~text
The added primes increase the log Euler product by at most \((Z/(Z-1))/(2\log Z)\). At \(\log Z\ge78\), the resulting **squared** split-product factor is less than \(101293/100000\). This still permits \(C_{\rm sp}\le23/2\) at both gates. The full divisor norm remains below the old \(15L/8\) budget, where \(L=\max(128,\log Z)\). Thus no larger period or signed mixed allowance is needed. [Split Euler proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Rosser–Schoenfeld, Theorem 7](https://doi.org/10.1215/ijm/1255631807)
~~~~

用于 Csp≤23/2、真实端点及整周期误差。Rosser–Schoenfeld Theorem 7 在项目引用中使用，外部原文不在这些 PR 文件里。 [#2091 `README.md` L53](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L53) · #2091 `README.md` L20–29 · #2091 `README.md` L60 · #2057 `SPLIT_EULER_GAUSSIAN_CHEB.md` L113–176 · #2057 `SHAPED_LATTICE_PROOF.md` L25–87 · #2091 `verify.py` L92–111 · [Rosser–Schoenfeld](https://doi.org/10.1215/ijm/1255631807)

### 低素数 overflow 与精确 Gaussian 权重（`2091_overflow`）

0.000000000000%（`2091-117`）。适用 #2091。证明见先前固定 PR。

~~~~text
The improved main term permits a finite-prefix factor \(101/100\). In Young’s inequality the corresponding additive cost is \(202(1/L_3+1/L_5)<562/\log X\). The smooth and rough costs together are then below \(20000(1+2\log\log X)/\log X\). The complete budget used in the replay is
\[
R_{\rm new}=
\frac{24\left[
\frac{101}{100}\left(\frac{517}{Z^{2/3}}+\frac{113}{20Y^{4/7}}\right)
+\frac5W+\frac5{4Z}\right]+3936/(25Z)}{\pi^2}
+\frac{20000(1+2\log C)+512}{C},\qquad C=\log X.
\]
The \(2,3\)-overflow, diagonal, squared period, and signed mixed costs are retained. [Packed mixed-tail input](https://github.com/Samsen879/a303656/pull/2057/files)
~~~~

以系数 24 和 2、3 overflow 的 3936/(25Z) 实付，前缀、对角项另计。 [#2091 `README.md` L43–51](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L43-L51) · #2057 `PACKED_PRIME_MIXED_TAIL.md` L175–199 · #2057 `PRIME_LCM_MIXED_TAIL.md` L213–244 · #2057 `FINITE_WINDOW_THEOREM.md` L164–193

## 有限证书和数值结算

### #238 物理地址有限 K_r 与逆矩因子（`238_hist`）

4.046373210083%（`327-global`）。适用 #238、#327。有限复验。

~~~~text
前五行 \(B=(7,19,31,11,71)\) 的共同目标数为 \(M=3220063\)，指数盒为 \(315\times5\)，归一化分子为 \(2268000\)。对每个共同目标 \(t\)，选择使存活数 \(k_\phi(t)\) 最大的相位，平局取字典序首项，之后冻结。故冻结后的种子倒数期望为
\[
K_r=\frac{1575\cdot2268000}{M^2}
       \sum_{t\bmod M}\frac1{\max_{\phi\in J_r}k_\phi(t)} .
\]
程序先计算各相位的 *共同* 五维地址，再逐个目标取最大值。
~~~~

114 组相位资格集和 216 格。每格的 K_r 从真实共同五维地址直方图得出。 [#238 `README.md` L34–39](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L34-L39) · #238 `README.md` L9–22 · #238 `verify_228.py` L48–84 · #238 `verify_228.py` L128–173 · #238 `verify_228.py` L175–222

### #166 的 35803 逆矩及双有限筛（`166_panel`）

2.077604703176%（`166-x5`）。适用 #166。有限复验。

~~~~text
Run **python replay_665.py** with assertions enabled in a disposable checkout. Only the Python standard library is required. It rebuilds the full 35803 finite cost certificate, verifies a native true positive and two exact negative residual controls, reruns both 660,776-row tails, and checks the final rational bound. The two compressed files are the finite order rows and geometry certificate, not executable artifacts. The accompanying proof notes give the detailed martingale justification and original conservative tail; the sharper constant uses the monotonicity step above.
~~~~

3,802 行、36 相位、有限双尾 660,776 行；保存向上分子与 r_H 整数网格。 [#166 `README.md` L37](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md#L37) · #166 `independent_extension35803_check.py` L100–139 · #166 `explicit_native_tail_independent.py` L65–103 · #166 `replay_665.py` L19–44 · #3725 `make_ppm.sh` L130–136

### #327 的 D、E 有限账本（`327_ledger`）

0.150982270160%（`327-global`）。适用 #327、#1529、#1592、#2056、#2091。有限复验。

~~~~text
Run `python3 verify_fresh.py` with the standard library (sieve bound 10^7). It verifies both exact budgets, results, and the native shared-row control. For a separate ledger audit run `python3 audit_d.py`, which uses the full #326 replay and totals exactly those ledger entries removed by the new step. These scripts inherit the analytic budget beyond 10^7 and frozen seed bounds from the pinned prior proof; they do not reprove the integer transfer.
~~~~

逐行上取整，删原账条目 D，另计 fresh d 总和 E。 [#327 `README.md` L26](https://github.com/Samsen879/a303656/blob/1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b/analysis/r12_fully_fresh_second_moment/README.md#L26) · #327 `verify_fresh.py` L39–88 · #327 `audit_d.py` L107–145 · #326 `README.md` L46–53

### Support/variance 整数 gates 与全 43 余量（`2056_certificate`）

0.000089301282%（`2056-global`）。适用 #2056、#2091。部分有限复验，见记录。

~~~~text
The code proves the following strict integer inequalities on every feature:

| Phase parity | ell gate | b=1+V/(1-ell) gate |
|---|---|---|
| c+d even | ell < 479/500 | b < 251/250 |
| c+d odd | ell < 467/500 | b < 401/400 |

The b gates are just 250*v < D-l or 400*v < D-l. The ell comparison uses
~~~~

X5 及 pinned marker.cpp 重跑 J 的 36 个 minima；#2056 独立 audit 报告枚举过 (ell,b) 门，pinned 包未含其独立完整实现。 [#2056 `projection-gate.md` L77–84](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/projection-gate.md#L77-L84) · #2056 `projection-gate.md` L46–88 · #2056 `marker.cpp` L18–46 · #2056 `all43-proof.md` L64–98 · #2056 `independent-audit.md` L17–26

### 奇偶物理赢家和一次减法（`2056_count`）

0.000089301282%（`2056-global`）。适用 #2056、#2091。有限复验。

~~~~text
The physical chooser contains exactly M=3220063 addresses per slice. Its
independently reconstructed even-phase winner counts are g_r for each of
the 216 slices; `sum g_r=356478558`. For frozen slice score sum S_r, the
strict upper bound is

    [1000*S_r-149656799*g_r-253371525*(M-g_r)]/(M*10^18).

The program checks the SHA256 hashes of both the frozen #1592 slice sums
and the independently reconstructed 216 physical counts before aggregating.
The resulting ceilings, expressed as probabilities in units 10^-18, are

    global:       224201827084073;
    all/odd:      226886806759915;
    even:         225001625411569.
~~~~

对各原分数执行一次向下 decrement。精确复算分子和 floor+1 的 strict ceiling。 [#2056 `all43-proof.md` L151–164](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/all43-proof.md#L151-L164) · #2056 `replay.py` L23–58 · #2056 `independent-audit.md` L17–33 · #2056 `winner-counts.json` L1

### 冻结 selector、物理重数和三行 CRT（`1529_projection`）

覆盖所列结论的逻辑或计算门。适用 #1529、#1592、#2056、#2091。有限复验。

~~~~text
随后在每个冻结资格列表上逐**物理左地址**读赢家，按其相位、左签名和原右类提取 \(P_i,C_i\)。这样既保留同右类物理重数，也保留其他相位的竞争。每个切片的 \(C_i\) 总和都断言等于 \(3\,220\,063\)。所有 36 相位的模 7 静默物理地址上，CRT 活点数也都逐地址等于冻结选择器读数。
~~~~

验证每切片恰 3,220,063 物理地址，保留字典序冠军，右类压缩带回物理重数。 [#1529 `README.md` L21](https://github.com/Samsen879/a303656/blob/dde725a74d7c85258f0a086ea28888298dd135af/analysis/crt-three-row-all-physical-addresses/README.md#L21) · #1529 `README.md` L10–25 · #1529 `README.md` L46–50 · #367 `README.md` L3–9 · #1522 `README.md` L1–32 · #1520 `README.md` L1–18 · #1529 `all_project379.py` L188–215

### 原始分数及 binary64 向外舍入（`1529_scores`）

覆盖所列结论的逻辑或计算门。适用 #1529、#1592、#2056、#2091。有限复验。

~~~~text
投影整数、右类重数和最终加总均为精确整数。为避免对 **1,337,344** 个评分签名逐个求大分数，向量化包络使用 binary64 **逐运算向外舍入**，最终向上取到 \(10^{-15}\) 的整数网格。108 个独立有理数控制逐一验证包络向上，且距离相应精确有理值小于两格。普遍有效性来自向外舍入方向，有理控制用于核验实现。
~~~~

逐运算向外舍入是源 PR 的普遍方向前提。108 个 exact controls 不是全量 Fraction 逐签名重算。后续 K05 以冻结整数分数做精确汇总。 [#1529 `README.md` L25](https://github.com/Samsen879/a303656/blob/dde725a74d7c85258f0a086ea28888298dd135af/analysis/crt-three-row-all-physical-addresses/README.md#L25) · #1529 `all_project379.py` L22–68 · #1529 `all_project379.py` L140–174 · #1529 `replay_log.txt` L1–3 · #3725 `README.md` L7–12

### #1592 冻结 216 元基线表（`1592_frozen`）

覆盖所列结论的逻辑或计算门。适用 #1529、#1592、#2056、#2091。冻结输入逐字节相同。

~~~~text
raw = Path(__file__).with_name("slice-totals.json").read_bytes()
assert sha256(raw).hexdigest() == (
    "7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8"
)
v = [int(r["score"]) for r in json.loads(raw)]
assert len(v)==216 and sum(v)==155940044968311763172
~~~~

两份表逐字节同 SHA-256 与同源 #1529 总分；#1592 停机数值和 #2056 渐近扣减各自独立。 [#1592 `verify.py` L15–20](https://github.com/Samsen879/a303656/blob/27496280c675f3af9ed72a1aeb078505c6a8a8a2/analysis/multiplicative-order-double-exponential-threshold/verify.py#L15-L20) · #2056 `README.md` L5 · #1592 `slice-totals.json` L1–8 · #2056 `slice-totals.json` L1–8 · #3725 `README.md` L12

### 两个有限 gate 的支付及真实分母（`2091_assembly`）

覆盖所列结论的逻辑或计算门。适用 #2091。有限复验。

~~~~text
    eps=F(1,2**220)
    den=1+F(1,SCALE)
    a=F(225,10**6)*Phi
    p=2**300
    root=F(isqrt(a.numerator*p*p//a.denominator)+1,p)
    sq_err=den*(R+Phi+3*eps)/t**2
    signed=2*den*(root+3*eps)/t
    assert ceil(sq_err+signed)==payment and h+payment+2==cap<224202369437801
    print(s, "error components", ceil(sq_err),ceil(signed),"charge",payment,"cap",cap)
~~~~

平方与有符号付款之和只向上舍入一次，并另加两个 normalization ticks。s=117 使用 joint head，s=118 使用原 cap。 [#2091 `verify.py` L111–119](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/verify.py#L111-L119) · #2091 `README.md` L55 · #2091 `replay.txt` L1–3 · #2091 `verify.py` L68–110 · #2060 `README.md` L38–42 · #2057 `README.md` L5–14

## Repository license

~~~~text
MIT License

Copyright (c) 2026 Samsen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
~~~~
