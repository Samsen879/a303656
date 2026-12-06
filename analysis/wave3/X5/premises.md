# 沿用的解析前提

以下引文和公式来自所列冻结版本。复算对象是有限证书、有限枚举和代入后的精确比较。

## #166 · `e758a42be8f61cc3ee5091f3ee6e2b04a195aefe`

- 36 个固定相位分别使用跨素数共享的两个 Haar 指数，目标 CRT 坐标彼此独立且均匀。Inert primes 用模 \(p\)，split primes 用模 \(p^2\)，\(p=5\) 取 \(5^d\equiv0\bmod25\) 的极限行。原文 “Use the same two Haar exponent indices in all rows”。
- 用无条件原子的 multiplicative-order 上界控制旧纤维的后验原子。归一化存活量是 \(L^2\) martingale，条件方差定理给出 \(\operatorname{Var}(S_\infty\mid\mathcal F_y)\le S_y C_y\)。原文 “Conditional Cauchy–Schwarz yields” \(\mathbb P(S_\infty=0)\le C_y\,\mathbb E(1/S_y)\)。Conditional Jensen 把 \(35803\) 的有限逆矩上界传到 \(35801\)。
- 无限尾使用 Rosser–Schoenfeld (3.9)、(3.29) 的 dyadic 素数计数和 Mertens product 上界。Inert 行依赖 \(\operatorname{ord}_p(9)\) 的奇性、同阶素数整除 \(9^d-1\)、以及 \((\log p)/p\) 递减。Split 行用 \(\operatorname{ord}_{p^2}(9)>2\log p/\log9\) 和平方倒数积分界。代码代入 README 给定的无限余项。有限扫描截至 \(10^7\)。 [Rosser–Schoenfeld 原文](https://doi.org/10.1215/ijm/1255631807)
- 若把此局部概率用于 fixed-\(Q\) 长窗口，原文指定 “the earlier fixed-\(Q\) long-window bridge”。本阶段目标是局部概率的数值。

[冻结 README](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md) · [条件方差说明](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/LINEAR_CONDITIONAL_VARIANCE.md)

## #238 · `2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a`

- 原文 “所有行共用同一对 Haar 指数 \(u,v\)，不同素数的目标坐标独立”。冻结五个共同目标坐标后选相位。低模 \(216\) kernels 与 #212 的分裂坐标投影把实际 Gaussian profile 的零事件约束到所保留的惯性行相位。
- “因子对任意旧后验成立”是把 ordinary rows 和四个 pencil blocks 的逆矩界用于冻结相位的前提。条件方差由先验原子上界和 conditional orthogonality 得到，Conditional Jensen 把端点 \(35803\) 转到 \(35801\)，Conditional Cauchy–Schwarz 与凹性推出 \(q_r=C_*KK_r/(1+C_*KK_r)\)。
- 原文 “小阶的不同素数乘积整除 \(\Phi_d(9)\)”。无限 order tail 另用 cyclotomic 对数界、奇数阶 \(\sum\varphi(d)/d\) 的 Möbius 展开和分部求和。大阶部分用 Montgomery–Vaughan 形式的 Brun–Titchmarsh 界并保留负下端点，归一化用 Rosser–Schoenfeld。 [Montgomery–Vaughan](https://doi.org/10.1112/S0025579300004708) · [Rosser–Schoenfeld](https://doi.org/10.1215/ijm/1255631807)
- #208 的加权实际窗口 \(L^2\) 逼近和 #212 的 Gaussian split-coordinate 投影是固定的解析输入。原文 “闭集 \(\{0\}\) 的 Portmanteau 上界适用于每个切片”。还沿用 Haar 极限与配对 \(O(Q(X)/X)\) 的总变差界，以及加权与布尔计数的零事件等价。结论的范围是实际整数窗口 \(X<n\le2X\) 的总体及固定模 \(216\) 类的上极限。

[冻结 README](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md) · [#208 冻结提交](https://github.com/Samsen879/a303656/commit/44bbb5b97bad5ff75649cb48895be9ed92d0f390) · [#212 冻结提交](https://github.com/Samsen879/a303656/commit/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60)

## #1529 · `dde725a74d7c85258f0a086ea28888298dd135af`

- 原文 “七行 \(K_7\)、原尾界和 #208/#212 的实际整数转移继续适用”。源文件 #1488 提供 \(K_7\) 及条件逆矩、方差和零事件的包络公式，#1491 提供 pair-lcm capacity majorization。在固定种子上把可用的单行和非独立的两行直方图约束写成能量上界，保留旧尾常数及其归一化。
- #367 的冻结赢家、平局次序、右类归并和原直方图是有限输入。#1520 的队列和 #1522 的 CRT 投影是原文标注的先前步骤。本次数值通过物理目标地址的整数重数重新汇总整个包络。
- 实际整数的转移沿用 #238 的共同目标模型与模 \(216\) 的 216 个切片，切片等权平均作为全窗上极限的上界。原文 “量词仍是实际整数全窗和各固定切片的渐近上极限”。
- 原数值程序使用 IEEE 754 binary64 对包络逐运算向外舍入，再向上取至 \(10^{-15}\) 的整数网格，并运行 108 个精确有理数控制。最终聚合及本复算比较用整数。这里沿用原程序封装，解析前提与数值舍入的普遍有效性均沿用源说明。

[冻结 README](https://github.com/Samsen879/a303656/blob/dde725a74d7c85258f0a086ea28888298dd135af/analysis/crt-three-row-all-physical-addresses/README.md) · [#1484](https://github.com/Samsen879/a303656/commit/07fae0785f49e42c7834d71d8e4ace1ab4853c81) · [冻结的 #367 选择器](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/replay.py)

## #2056 · `adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc`

- 原文 “The convex inverse lemma itself is the prior project result in #1177”。在归一化七行存活比 \(R\) 上沿用 \(\mathbb E R=1\)、正 support lower bound \(\ell\) 和 variance upper bound \(V\)，令 \(b=1+V/(1-\ell)\)。凸 slack \(\psi\) 及 Conditional Jensen 给出 \(\mathbb E(1/R)\le1+V/(\ell b)-\mathbb E\psi(\mathbb E[R\mid\mathrm{target}_{43}])\)。应用 \(\psi\) 对 \(x,\ell,b\) 的单调性。
- 原文 “the same original support/variance inputs”。沿用 projection gate 的偶相位 \((\ell,b)\le(479/500,251/250)\) 与奇相位 \((467/500,401/400)\)，旧的 \(K_7,C,D,E\)、包络 \(F(a,r)\) 和 \(r,a\) 的一致范围。C++ 复算所有相位的整数 slack 最小值。包络导数下界与保守向下取整后得到两个 decrement。
- 原文 “We deduct from the original unrefunded score exactly once”。#2056 使用 #1592 保存的 216 个冻结切片总分作为 #1529 baseline，在本复算中逐字节核对。Python 重算冻结赢家的物理重数和有理 decrement，以 \(10^{18}\) 进位得到严格上界。
- 原文 “The unchanged #208/#212 Gaussian L2 and closed-zero-event transfer”。沿用实际窗口 \(X<n\le2X\) 和固定模 \(216\) 切片的渐近转移，以及 Gaussian profile 的零事件与无所求表示的对应。

[冻结 README](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/README.md) · [冻结公式](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/all43-proof.md) · [#1177 冻结提交](https://github.com/Samsen879/a303656/commit/d287b230ec84ce2b5ee4de55316ba8538bb95ec4) · [#1592 冻结切片数据](https://github.com/Samsen879/a303656/blob/27496280c675f3af9ed72a1aeb078505c6a8a8a2/analysis/multiplicative-order-double-exponential-threshold/slice-totals.json)
