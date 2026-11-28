# A sharply budgeted base-6 true-factor mesh

An asymptotic lower bound and matching forced-progression upper bound for the original mixed edges, with an independent finite five-class certificate. All asymptotic targets are generated targets, not externally prescribed targets.

## Portable replay

From this directory use Python 3.9+ with assertions enabled. `python3 -I -B verify_fast.py` checks the integer-only extremal certificate; `python3 -I -B verify_canonical.py canonical_base6_mesh_inputs.json result.json` enumerates every native seed; compare the prime count, period bits, targets and reversed-division failures with expected_results.json. The exact whole-window certificate is `python3 -I -B residue_population_replay.py`. Boundary controls are `ap_budget_replay.py` and `prime_power_hensel_replay.py`.

For additional mathematical details, see uniform_log_layers_extension.md, deterministic_fine_mesh_lemma.md, and sharp_ap_budget_audit.md.

## 1. 冻结来源与符号

仓库为 [Samsen879/a303656](https://github.com/Samsen879/a303656)，本轮读取的 [PR #93](https://github.com/Samsen879/a303656/pull/93) 头提交为

```text
9c4d7a9a01058749f4c0226fd4f5c7efd593e9b5
```

冻结的公式来自 [analysis/c3_quadratic_mixed_lift/README.md](https://github.com/Samsen879/a303656/blob/9c4d7a9a01058749f4c0226fd4f5c7efd593e9b5/analysis/c3_quadratic_mixed_lift/README.md)。原复验脚本本轮实际输出为

```text
finite: 1080 245 3875464
base6: 432 [72, 18, 12, 0]
conjugate: 180 [120, 70, 25, 10, 6, 0]
```

除 \(\log_2\) 外，下文 \(\log\) 均为自然对数。对高斯整数，\(N(z)=z\bar z\)。定义

\[
\begin{gathered}
A=9^L,\quad B=25^L,\quad H=3A+25B,\\
D=12B-3A,\quad E=A+10B,\quad h=D-5,\\
\Delta=h^2+20E,\quad
\alpha=(\Delta-100)+20(h+10)i.
\end{gathered}
\]

对 \(L\ge1\)，原参数整性恰好为 \(y\equiv0\pmod{10}\)。写 \(y=10z\)，置

\[
C_L=13\cdot5^{2L-1}-A-1,\qquad
t=50z^2-hz+C_L,
\]

\[
P=(h-3t,t),\quad
Q_1=P+(1,3),\quad Q_2=P+(3-y,-1-3y),\quad n=N(P)+H.
\]

于是精确地

\[
\begin{aligned}
n&=N(P)+3^{2L+1}+5^{2L+2},\\
n&=N(Q_1)+3^{2L+2}+5^{2L},\\
n&=N(Q_2)+3^{2L}+5^{2L+1},\\
N(Q_1)-N(P)&=2D,\qquad N(Q_2)-N(P)=2E.
\end{aligned}
\]

坐标允许有符号；取绝对值即得到所需非负平方坐标。两条边确实同时改变两个指数。

给定同范数旋转端点 \(R_i\)，令

\[
(x_i,z_i)=R_i-P,\quad q_i=(x_i^2+z_i^2)/2,\quad
2w_i=x_iP_2-z_iP_1,\quad S=N(P).
\]

本报告的“本原临界种子”指

\[
x_i,z_i\text{ 均奇},\quad\gcd(x_i,z_i)=1,\quad q_i>0,
\]

\[
2q_iS=(D_i-q_i)^2+4w_i^2,\qquad
64K^2q_i<S<64K(K+1)q_i,
\]

其中 \(D_1=D,D_2=E\)，\(2^K\le S<2^{K+1}\)。归一化坐标为

\[
\xi(q)=64K^2(K+1)\frac qS-K\in(0,1).
\]

## 2. 完整轴预算：统一平方根上界

设

\[
\pi_j=6^{2j+1}+(-1)^ji,\qquad j\ge0.
\]

**定理 A。** 固定实际锚点 \(P\) 与任意非零高斯端点 \(Q\)，考虑所有高斯约数

\[
Z\mid Q,\qquad
Z=\prod_j\pi_j^{f_j}\bar\pi_j^{g_j},\qquad f_j,g_j\ge0,
\]

并以 \(R=(Q/Z)\bar Z\) 旋转。不同旋转、因而不同数值种子的数量，至多

\[
\boxed{\exp\left(\frac\pi2\sqrt{\frac{\log N(Q)}{\log6}}\right).}
\]

若另允许单位和全局共轭，右边乘至多 8。无需假定完整独立开关盒，也无需假定所选轴互素。

**证明。** 在每个 \(j\) 消去 \(Z\) 中的有理因子 \(N(\pi_j)^{\min(f_j,g_j)}\)。剩余分母仍整除 \(Q\)，旋转比率不变。其符号指数 \(k_j=f_j-g_j\) 满足

\[
\sum_j(2j+1)|k_j|\le T:=\frac{\log N(Q)}{2\log6}.
\]

对 \(u>0\)，这些符号字的生成函数为

\[
F(u)=\prod_{j\ge0}\frac{1+e^{-(2j+1)u}}{1-e^{-(2j+1)u}}.
\]

绝对收敛展开给出

\[
\log F(u)=\sum_{r\ge1,\ r\text{ 奇}}\frac1{r\sinh(ru)}
\le\frac1u\sum_{r\text{ 奇}}\frac1{r^2}
=\frac{\pi^2}{8u}.
\]

故成本不超过 \(T\) 的字数至多 \(\exp(uT+\pi^2/(8u))\)。当 \(T>0\) 时取 \(u=\pi/\sqrt{8T}\) 即得结论；当 \(N(Q)=1\) 时只有空字，直接满足上界。字、旋转、数值种子之间的重合只会使上界更小。

因此在 \(N(Q)\le2^{K+O(1)}\) 的预算内，任意删轴、变方向、改重数都不能把种子指数提高到 \(K^\theta\)、\(\theta>1/2\)。在固定临界子弧上，最大间隙也至少是该子弧长度除以 \(R+1\)；不能仅靠此类字取得超平方根指数的网格分辨率。

### 2.1 更强预装假设下的锐常数

若预装完整盒 \(G=\prod\pi_j^{e_j}\)、允许 \(0\le f_j\le e_j\)，则

\[
\log\prod_j(e_j+1)
\le\sqrt{\frac{C_*\log N(G)}{2\log6}},\qquad
C_*:=\sum_{r\ge1}\log^2(1+1/r)=0.977189183\ldots.
\]

令 \(n_r=\#\{j:e_j\ge r\}\)，则 \(\sum_j(2j+1)e_j\ge\sum_rn_r^2\)，而
\(\log\prod(e_j+1)=\sum_rn_r\log(1+1/r)\)。Cauchy–Schwarz 即证。
取 \(n_r=\lfloor U\log(1+1/r)\rfloor\) 说明此常数在形式预算优化中渐近锐。它不保证有向整除、角度去重或实际同靶插入。

两种独立状态空间的整数优化在 84 个预算上相符。例如预算
\(16,32,64,100,128,256\) 的最大形式字数为
\(36,192,1920,14112,50688,5184000\)。

### 2.2 允许真因子确实改变预算类

\[
216-i=(6+i)(35-6i),\qquad N(35-6i)=1261.
\]

两个完整轴旋转的商可约成 \(\overline{35-6i}/(35-6i)\)。在端点 \(Q=35-6i\) 处，约分后的分母可整除，原完整轴分母却不能整除。这个过程已离开定理 A 的完整分母类，不能把定理 A 错用到它上面。

## 3. 真因子的明确同余类

设

\[
M_L=40DE\Delta N(\alpha).
\]

对所有 \(L\ge1\)，直接模 32 运算给出

\[
\Delta\equiv12,\quad \Re\alpha\equiv8,\quad
\Im\alpha\equiv24\pmod{32}.
\]

从而 \(v_2(\Delta)=2\)，\(v_{1+i}(\alpha)=7\)，\(v_2N(\alpha)=7\)，且
\(v_2(M_L)=12\)。写 \(M_L=4096m_L\)，其中 \(m_L\) 为奇数。定义单个可逆剩余类

\[
\boxed{\beta_L\equiv1\pmod{m_L},\qquad
\beta_L\equiv7+2i\pmod{4096}.}
\]

取这个类中的高斯素元 \(\varpi=a+bi\)。它不在实轴或虚轴上，因而 \(p=N(\varpi)\) 为有理素数。

### 3.1 两个有向二次方程都可解

令 \(I=-ab^{-1}\pmod p\)，则 \(I^2=-1\)。整除 \(Q_1,Q_2\) 所需的参数方程分别为

\[
5y^2-hy+5-E-(h+10)I\equiv0\pmod p,
\]

\[
5y^2+(-h+10I)y-5-E-hI\equiv0\pmod p.
\]

它们的判别式分别是 \(\alpha(I)\) 与 \(\Delta\)。本同余类满足

\[
\left(\frac{\Delta}{p}\right)=1,\qquad
\left(\frac{\alpha(I)}p\right)=1,\qquad
\left(\frac{\alpha(-I)}p\right)=-1.
\]

证明不需要分解巨大轴。写 \(\alpha=8(r+si)\)，其中 \(r\equiv1,s\equiv3\pmod4\)。因为 \((1+i)^7=8-8i\)，有

\[
\gamma=\alpha/(1+i)^7=(r-s)/2+i(r+s)/2.
\]

其实部奇、虚部偶，规范化只需乘 \(\pm1\)。\(\gamma\) 的奇高斯素因子均整除 \(m_L\)，所以高斯二次互反律与 \(\varpi\equiv1\pmod{m_L}\) 给出它们在 \(\varpi\) 处的平方字符为正；\(7+2i\) 的 \(1+i\) 补充字符也为正。使用的互反律和补充律见 Conrad [2] Theorem 8.6。\(\Delta/4\) 的奇因子同样整除 \(m_L\)，普通二次互反律给 \(\Delta\) 的正字符。

另一方面，\(N(\alpha)=2^7u\)，\(u\mid m_L\)，而 \(p\equiv5\pmod8\)。故 \((N(\alpha)/p)=-1\)，得到反向字符为负。这里只需正确方向可解；要求正反两个方向同时可解是多余限制。

### 3.2 每个因子都来自某个实际 base-6 轴

本类有 \(p\equiv5\pmod8\) 且 \(p\equiv1\pmod3\)，即 \(p\equiv13\pmod{24}\)。因此

\[
\left(\frac6p\right)=-1,\qquad
j(p)=\frac{p-5}{8},\qquad
6^{4j(p)+2}\equiv-1\pmod p.
\]

故 \(p\mid N(\pi_{j(p)})\)，而 \(\varpi\) 整除该轴或其共轭中的恰好一个。实际方向可用模幂核验，无须展开指数巨大的一整条轴。所选素因子都是完整轴的真因子；整个轴仍含 37，当前分母没有把 37 一起带入。

最强有限证书中的全部 28 个因子均实际整除所记录的共轭轴。主定理只需要“原轴或共轭轴”这一已证明的来源，不依赖额外的四次互反律方向加强。

### 3.3 本原性对所有子集同时保留

\(\varpi\equiv1\pmod{2DE}\)，故任意所选乘积 \(Z\) 亦然。对整除端点的 \(Z\)，

\[
R-Q=(Q/Z)(\bar Z-Z)\equiv0\pmod{2DE}.
\]

若奇素数 \(\ell\) 同时整除弦的两个坐标，则由范数差得 \(\ell\mid D_i\)。弦模 \(\ell\) 与原始弦相同，而原始弦 \((1,3)\) 和 \((3-y,-1-3y)\) 均本原。后者的公因子整除 10，\(y\equiv0\pmod{10}\) 又排除了 2 和 5。因此所有所选旋转都本原，不需要对指数多条弦逐一购买额外周期。

## 4. 提升定理：精确量词与证明

置

\[
\kappa=\frac{(\log2)^2}{8}.
\]

**定理 B（最终统一版本）。** 对每个 \(0<\varepsilon<\kappa\)，存在常数 \(c_\varepsilon,d_\varepsilon>0\) 和整数 \(K_0(\varepsilon)\)，使对每个 \(K\ge K_0\)、\(4\mid K\)，每个整数 \(1\le L\le c_\varepsilon\log K\)，以及每个 \(r\in\{0,1,2,3,4\}\)，存在一个由上述参数式生成的目标 \(n_r\)，满足：

- \(2^K\le S_r<2^{K+1}\)，且 \(n_r\equiv6+24r\pmod{120}\)；
- 同一个 \(n_r\) 上两条真实混合边各有至少
  \[\exp\big((\kappa-\varepsilon)K/\log K\big)\]
  个不同本原临界种子；
- 第一边种子的 \(\xi\) 在 \(J_1=[1/4,3/8]\)，第二边在 \(J_2=[5/8,3/4]\)，所以跨边数值亦不同；
- 可令每条边的 \(b\ge c'_{\varepsilon}K/\log^2K\) 个等宽子格各包含上述指数阶数量的种子，含子弧两端的最大归一化间隙为 \(O_{\varepsilon}(\log^2K/K)\)；
- 每个用于旋转的素因子均来自一条实际 base-6 轴的真因子。

还可同时要求每条指定子弧内的最大归一化间隙不超过
\(\exp(-d_\varepsilon K^{1/3})\)，并令指数多个小格中的每格均含上述数量主项的种子。细网的独立证明见第 4.5 节；最终层数范围见第 4.6 节。

固定任意 \(L\) 是这个定理的特例。阈值没有数值有效化；有限证书验证具体参数，不宣称已经达到该渐近定理的未知阈值。

第 4.1–4.5 节先证明较简单的统一范围 \(1\le L\le C\log\log K\)，其中 \(C>0\) 任意固定；第 4.6 节替换 bulk 素因子的供应证明，得到以上最终范围。两条证明路线都保留，以便独立审核所用解析输入。

### 4.1 基础素元计数输入

Kai [1] Theorem 1.2.1 给出固定数域中、任意可逆同余类以及半径 \(X\) 内任意开凸集 \(\mathcal C\) 的素元加权计数。对 \(\mathbb Q(i)\) 和 \(N(\mathfrak m)<(\log X)^a\)，它具有形式

\[
\sum_{\varpi\in\mathcal C,\ \varpi\equiv\beta\ (\mathfrak m)}\log N(\varpi)
=\frac{c_0}{\varphi(\mathfrak m)}\operatorname{area}(\mathcal C)
+O_a\big(X^2e^{-c_a\sqrt{\log X}}\big),\qquad c_0,c_a>0.
\]

这里误差对凸集的位置、宽度和剩余类一致。以下都是本轮对该定理的推导，并未假定 GRH 或素多项式猜想。

### 4.2 大量低成本因子

初等估计给

\[
M_L<2^{35}25^{8L},\qquad N((M_L))<2^{70}25^{16L}.
\]

对 \(L\le C\log\log K\)，后者至多 \((\log K)^d\)，其中可取 \(d=16C\log25+1\)。令

\[
P_0=K(\log K)^{d+3}.
\]

在半径 \(\sqrt{P_0}\) 内固定形状、避开坐标轴和对角线的一块矩形中应用素元计数，得到远多于 \(K/\log K\) 个不同有理素数范数。矩形只取第一象限中实部大于虚部的一块，故不重复选择同一有理素数的共轭或伴随元。

两边各选

\[
m=\left\lfloor\left(\frac{\log2}{8}-\delta\right)\frac K{\log K}\right\rfloor
\]

个这样的素因子，所有有理范数在两边之间也不重复。每个的对数范数成本为 \((1+o_C(1))\log K\)。

### 4.3 密集子集簇与逐格校正

每边的 \(2^m\) 个子集乘积给出不同的比率 \(\bar Z/Z\)：若相等，交叉相乘后高斯唯一分解迫使每个所选素因子的指数相等。

把相位圆分为 \(O(bK^2)\) 个足够短的小区间，保留最密的一格。所留子集至少为
\(2^m/O(bK^2)\)。对每个希望占据的临界子格，再选一枚校正素因子，把整个子集簇平移进该格的中部。

所需素元角度精度为 \(\asymp1/(bK^2)\ge cK^{-3}\)。取半径

\[
R=\exp(T_C(\log K)^2)
\]

的旋转薄开矩形。面积 \(\asymp R^2/(bK^2)\)，而误差为 \(O(R^2K^{-c\sqrt{T_C}})\)。充分大的固定 \(T_C\) 使主项支配误差，并允许排除先前用过的全部范数。每枚校正因子的成本仅 \(O_C(\log^2K)\)。

取 \(b=\lfloor K/\log^3K\rfloor\)，两边校正总成本为 \(o(K)\)；若希望 \(b\asymp K/\log^2K\)，把前面的固定系数取得足够小即可，从预留的 \(\delta K\) 中支付。

### 4.4 同一参数与实际数值种子

为所有因子选上述二次根，再与 \(y\equiv10r\pmod{50}\) 做 CRT。总周期 \(T\) 满足

\[
\log T\le\left(\frac{\log2}{4}-\delta\right)K
\]

（充分大 \(K\) 时）。它严格小于共同窗口

\[
13Y/16\le y<7Y/8,\qquad Y=2^{K/4},
\]

的长度 \(Y/16\)。这个窗口内，统一有

\[
t=\tfrac12y^2+O(By),\qquad
S=\tfrac52y^4(1+o(1)),\qquad2^K<S<2^{K+1}.
\]

同一 CRT 代表同时插入两边的所有素因子，因而确实是每个目标自身同时携带两组种子。

若旋转相位为 \(\theta\)，则精确地

\[
\frac qS=1+\frac{D_i}{S}
-\sqrt{1+\frac{2D_i}{S}}
\cos\big(\theta+\arg Q_i-\arg P\big).
\]

原始相位偏移为 \(O(B/y)+O(1/y)\)，远小于任意所用多项式尺度的格宽。在正临界子弧 \(\theta\asymp K^{-1}\) 上，右边对 \(\theta\) 严格递增。于是不同相位给出不同数值 \(q\)，即使相位间距极小，也无需靠误差界去分离相邻点。

最后

\[
\log\#\{q\}\ge m\log2-O(\log K)
\ge(\kappa-\varepsilon)K/\log K.
\]

这证明种子数量提升。校正因子的逐格安排另外证明所述最大间隙界；前者本身不能推出后者。

### 4.5 额外的确定性细网：立方根指数

另取与 bulk 因子及另一边均无重复范数的高斯素因子 \(\rho_j\)，使其旋转步长满足

\[
4^{-j}\le\theta_j=-2\arg\rho_j\le1.01\,4^{-j},\qquad 0\le j\le J.
\]

角度单位为弧度，必须从 \(j=0\) 开始。每位允许 \(k_j=0,\ldots,8\)。对任意圆周目标角做贪心减法：首位至多用 6 次，之后因 \(\theta_{j-1}/\theta_j\le4.04\)，每位至多用 4 次。余角小于 \(\theta_J\)。故整个数字集合是最大圆周间隙不超过 \(1.01\,4^{-J}\) 的真网格。

同一个统一凸集素数定理，在半径

\[
R_j=\exp(A_C(j+\log K)^2)
\]

的薄凸区域中供应所需素因子，成本 \(\log N(\rho_j)=O_C((j+\log K)^2)\)。预装 \(\rho_j^8\)，允许上述全部数字。因为判别式模其范数 \(p\) 为非零平方，二次根可通过 Hensel 提升到 \(p^8\)，实际 CRT 费用必须按 \(8\log p\) 支付。

两边总细网成本为

\[
O_C(J^3+J^2\log K+J\log^2K).
\]

取 \(J=\lfloor c_{C,\varepsilon}K^{1/3}\rfloor\)，系数足够小，就能从已有线性预算余量中支付，而 bulk 的 \(\kappa-\varepsilon\) 主项不变。

每个 bulk 子集乘上整个细网，仍是圆周细网。在已经生成的目标上，可从每个 bulk 子集中为每个足够宽的实际临界小格选择一个数字组合。所有数字均已预装，且都保持本原性。不同 bulk 支撑与细网支撑互不重合，唯一分解保证最终相位不同；正角弧单调性再给不同 \(q\)。

实际正临界角 \(\phi\) 上有

\[
\frac{d\xi}{d\phi}
=64K^2(K+1)\sqrt{1+2D_i/S}\sin\phi
\asymp K^2.
\]

可取每边小格数 \(b=\lfloor4^J/(4096K^2)\rfloor\)。每格中央半区都从每个 bulk 子集获得至少一点，故每格至少 \(2^m\) 个不同种子；各自 \(J_1,J_2\) 内含端点的最大间隙为

\[
O(K^2 4^{-J})\le\exp(-c_{C,\varepsilon}K^{1/3}).
\]

这里分别在两段子弧内测间隙，没有把两段之间本来就保留的固定空隙称为细网。

素因子幂也可给出实际轴地址：对 \(e\ge1\)，令
\(j_e=(\varphi(p^e)-4)/8\)，则 \(6^{4j_e+2}\equiv-1\pmod{p^e}\)，所以 \(\rho^e\) 整除该轴或其共轭。费用只计实际预装真因子的范数；不承诺原完整轴的范数或最大轴地址也在同一个线性预算内。详细证明在 `deterministic_fine_mesh_lemma.md`。

### 4.6 最终层数扩展：把 bulk 计数与角度供给分开

记 \(Q_L=N((M_L))=M_L^2\)，以免与数值种子 \(q\) 混淆。只为 bulk 因子要求射线同余类，不要求它们各自落在某个角扇区。令 \(F=\mathbb Q(i)\)，取模 \((M_L)\) 的射线类域，应用 Thorner–Zaman [5] Theorem 5.1（或 Theorem 1.4 的阿贝尔情形）。其参数为

\[
\mathcal Q=D_F Q[F:\mathbb Q]^{[F:\mathbb Q]}\le16Q_L,
\]

其中 \(Q\) 是相关 Hecke 特征的最大导子范数。固定基域始终是 \(F\)，不是次数随层数增长的整个射线类域。

该定理对 \(x\ge\mathcal Q^{a_0}\) 给出以
\([\operatorname{Li}(x)-\chi_1(C)\operatorname{Li}(x^\beta)]/|G|\)
为主项的**相对误差**估计。取足够大的绝对常数 \(a_0\) 后，误差小于主项的一半。即使有异常零，[5] Theorem 3.3 仍有效地给出

\[
1-\beta\gg Q_L^{-2}/\log(16Q_L)\gg Q_L^{-3}.
\]

这是对实原始特征、或它定义的二次扩张使用的弱有效界；不假设 Siegel 零不存在。不原始特征省略的 Euler 因子在实区间 \(0<\beta<1\) 不产生零。又 \(|G|\le Q_L\)，故最坏符号下仍有

\[
\#\{\mathfrak p\in C:N\mathfrak p\le x\}\gg
\frac{x}{Q_L^4\log x}.
\]

先删去所有整除 \((M_L)\) 的素理想，损失至多 \(O(\log Q_L)\)；这一步也涵盖射线类域实际导子严格小于所指定模数的情形。在类数为 1 的 \(\mathbb Z[i]\) 中，剩余的指定射线理想类 \([\beta_L]\) 恰好给出唯一的生成元 \(\varpi\equiv\beta_L\pmod{M_L}\)。模 4096 的条件排除了实轴、虚轴上的惰性素元；\(7+2i\) 与 \(7-2i\) 的单位轨道也不相交。因此这些理想产生不同的有理素数范数，并全部满足第 3 节条件。

把 \(a_0\ge4\) 固定得足够大，选

\[
P_0=K(16Q_L)^{a_0}(\log K)^3.
\]

它供应远多于 \(K/\log K\) 个可用 bulk 素因子。令 \(\lambda=16\log25\)，则

\[
\log P_0\le\log K+a_0\lambda L+O(\log\log K).
\]

对给定 \(\varepsilon\)，取

\[
\delta=\frac{\varepsilon}{4\log2},\qquad
0<c_\varepsilon\le
\min\left(1,\frac{\varepsilon}{4\kappa a_0\lambda}\right),\qquad
m=\left\lfloor\left(\frac{\log2}{8}-\delta\right)
\frac K{\log P_0}\right\rfloor.
\]

两边 bulk 的对数预算至多 \((\log2/4-2\delta)K\)，且对所有 \(L\le c_\varepsilon\log K\) 一致地

\[
\frac{m\log2}{K/\log K}\ge
\frac{\kappa-\varepsilon/4}{1+\varepsilon/(4\kappa)+o(1)}
\ge\kappa-\varepsilon/2-o(1).
\]

校正和细网仍需角度。对此使用 Kai [1] Theorem 3.1.1，保留它的异常零项。远离原点的凸集内，最坏积分因子至少为常数乘 \(Q_L^{-3}\)，加权主项至少为常数乘面积除以 \(Q_L^4\)。在

\[
R_j=\exp(A_0(j+\log K)^2),\qquad \eta_j\asymp4^{-j}
\]

的薄凸区域内，误差与主项之比至多
\(O(Q_L^4 4^j e^{-c\sqrt{A_0}(j+\log K)})\)。因为 \(Q_L\le K^{O(1)}\) 一致成立，足够大的固定 \(A_0\) 同时确保 Kai 的模数条件以及主项支配误差。细网费用仍为第 4.5 节的立方多项式；令 \(J\) 的固定系数足够小，以 \(\delta K\) 支付，CRT 还剩正的线性余量。

最后 \(B=25^L\le K^{O(1)}\)，远小于共同参数窗的指数尺度，故高度、原始角误差、全子集本原性和五个目标相位均保持。由此证明最终定理 B。\(c_\varepsilon,d_\varepsilon,K_0\) 没有计算数值；不能据此断言有限证书已跨过其渐近阈值。

本轮另保留了只用 Kai 3.1.1 与弱异常零界的中间扩展 \(L\le c_*\sqrt{\log K}\)，见 `uniform_sqrtlog_layers_extension.md`。最终扩展及独立审核见 `uniform_log_layers_extension.md` 与 `chebotarev_bulk_uniform_audit.md`。

## 5. 真因子预算的上界及锐常数范围

### 5.1 任意端点的一般天花板

任意范数 \(N\) 的整数端点数至多

\[
r_2(N)\le4d(N)
\le\exp\left((\log2+o(1))\frac{\log N}{\log\log N}\right).
\]

这里最后一步可完全初等证明：写 \(U=\log N\)，把素数分为不超过 \(V\) 与大于 \(V\) 两组，则

\[
\log d(N)\le V\log(1+U/\log2)+(\log2)U/\log V.
\]

取 \(V=U/(\log U)^3\) 即得。对 \(N\le2^{K+O(1)}\)，一般上界为

\[
\exp\left(((\log2)^2+o(1))K/\log K\right).
\]

因此新的 \(K/\log K\) 已达到任意高斯因子开关所可能达到的指数阶。这个一般上界的常数不同于双边 CRT 预算中的常数。

### 5.2 双边预装乘积预算

若只允许切换预装的 \(G_1,G_2\)，其有理素数范数支撑互不相交，并且

\[
\log(N(G_1)N(G_2))\le(\log2/4+o(1))K,
\]

则每边数量 \(R_i\le d(N(G_i))\)，且

\[
\boxed{\log\min(R_1,R_2)\le(\kappa+o(1))K/\log K.}
\]

所以定理 B 的 \(\kappa-\varepsilon\) 与该明确预算的最佳主项相匹配。这个上界不包含实际端点偶然具有、并未参与预装的额外因子。

### 5.3 完整参数等差数列的更一般锐上界

固定 \(G_1,G_2,a,T\)，要求 \(a,T\equiv0\pmod{10}\)，并且

\[
G_i\mid Q_i(a+Tu)\qquad\text{对每个 }u\in\mathbb Z.
\]

在一个 \(N(Q_i)\le2^{K+O(1)}\) 的目标上，只切换这些预装约数。若
\(\log T\le(\log2/4+o(1))K\)，则对固定或上述慢增长 \(L\)，仍有

\[
\log\min(R_1,R_2)\le(\kappa+o(1))K/\log K.
\]

这里不再要求两边范数支撑互素。令

\[
\mathcal B_L=10(h+10)(\Delta+100)\Delta N(\alpha).
\]

对 \(p\nmid\mathcal B_L\)，有向二次根简单，且一个端点不可能同时含 \(\pi,\bar\pi\)。若整个等差数列强制 \(\pi^e\) 整除，必须 \(p^e\mid T\)：否则该数列模 \(p^e\) 经过至少 \(p\) 个地址，而简单二次式最多只有两个根。

设好素数部分的范数为 \(M_i\)，则 \(\operatorname{lcm}(M_1,M_2)\mid T\)，且
\(\gcd(M_1,M_2)\mid4(B-2A)\)。利用精确恒等式

\[
d(M_1)d(M_2)=d(\operatorname{lcm}(M_1,M_2))d(\gcd(M_1,M_2))
\]

及坏素数只有 \(O(L)\) 个，得到

\[
R_1R_2\le64(K+O(1))^{O(L)}d(T)d(4(B-2A)).
\]

取对数并除二即得锐主项。它仍不限制单个幸运目标偶然拥有的额外因子。

**坏素数折价有真实反控，不能略去。** 在 \(L=9\)，整个 \(y=20+170u\) 都满足 \((4-i)^2\mid Q_1\)，其范数为 \(17^2\)，但周期 170 只含一枚 17。判别式在这个方向的赋值恰为 2，且端点没有有理 17 内容。更一般的局部折价界是
\(e-v_p(T)\le\lfloor v_\pi(\mathrm{Disc})/2\rfloor\)。详证和完整量词见 `sharp_ap_budget_audit.md`；精确复验见 `ap_budget_replay.py`。

该上界也适用于最终 \(L\le c_\varepsilon\log K\) 范围，因为坏素数损失 \(O(L\log K)=O((\log K)^2)=o(K/\log K)\)。

### 5.4 单个射线类的层数成本

对本显式射线类，若沿某层序列 \(L/\log K\to c\ge0\)，且预装乘积仍满足第 5.2 节预算，则格点计数进一步给出

\[
\log\min(R_1,R_2)\le
\left(\frac{\kappa}{1+16c\log25}+o(1)\right)\frac K{\log K}.
\]

证明以 \(Y=M_L^2K/\log^3K\) 分开小、大素因子。指定格点类中范数不超过 \(Y\) 的候选只有 \(O(K/\log^3K)\) 个，其全部重数选择的对数为 \(o(K/\log K)\)；其余每枚的成本至少 \(\log Y=(1+16c\log25+o(1))\log K\)。再用 \(e+1\le2^e\) 并平衡两边预算即得。详见 `ray_class_density_budget_upper.md`。

所以完整主常数 \(\kappa-o(1)\) 在这个射线类和预装预算内要求 \(L=o(\log K)\)。定理 B 让 \(c_\varepsilon\) 随 \(\varepsilon\) 变小，恰与此必要条件相容；它没有声称在任意固定正倍数 \(L\asymp\log K\) 上仍保留同一主常数。

## 6. 实际同余类及精确局部像

### 6.1 五个类可以先选，再生成目标

对所有 \(L\ge1,z\in\mathbb Z\)，

\[
\boxed{n(z)\equiv6+24z\pmod{120},\qquad n(z)\equiv78\pmod{96}.}
\]

第一式允许通过 \(y\equiv10r\pmod{50}\) 分别生成五个类；第二式说明这不是任意同余类覆盖。原 #93 的 \(L=12,K=1080\) 进度本身也已跨五类：前五个代表的模 120 值依次为 \(102,78,54,30,6\)。

模 3 的像恰为 \(3\mathbb Z_3\)，因为 \(n(0)\equiv0\) 且 \(n'(0)\equiv1\pmod3\)；限制 \(z\in3\mathbb Z_3\) 后 Hensel 提升即满射到整个 \(3\mathbb Z_3\)。模 5 的多项式为单位斜率的仿射映射，导数处处为单位，故 \(\mathbb Z_5\) 上为双射。特别地，模 1080 的全部 45 个 \(6\pmod{24}\) 类都可达。

任意固定的 \(2^k3^r5^s\) 可达类，都可先选一个参数原像，再与素因子根做 CRT，仍保留主定理的指数阶。量词是“预先指定可达余类，然后生成该类中的目标”，不是“预先指定整数”。

### 6.2 二进像的完整分类

令

\[
g=h/4,\quad \eta=25C_L-2g^2-30g,\quad
n_*=(2\eta^2+200g^2+125H)/125\in\mathbb Z_2.
\]

通过 \(x=25z-g\) 得到恒等式

\[
125n=2(\eta+2x^2)^2+200g^2+125H,\qquad
n-n_*=(8/125)x^2(x^2+\eta).
\]

\(\eta\equiv7\pmod8\) 当 \(L\) 偶，\(\eta\equiv3\pmod8\) 当 \(L\) 奇。所有像满足 \(n\equiv14\pmod{32}\)。令 \(v=(n-n_*)/32\)，则：

- **偶数 \(L\)：**精确像为 \(v\in2\mathbb Z_2\cup(7+8\mathbb Z_2)\)。模 256 足以判定；相对基础类的二进 Haar 比例为 \(5/8\)。
- **奇数 \(L\)：**精确像为 \(v\) 奇，或 \(v=0\)，或 \(v_2(v)=2s\ge2\) 且奇部为 \(7\pmod8\)。比例为 \(13/24\)；不存在一个固定二进模数能决定整个像。

证明把 \(x\) 分为奇数、\(2u\) 且 \(u\) 奇、以及更高偶赋值三类。奇平方恰为 \(1+8\mathbb Z_2\)，各分支相关多项式的导数为单位，Hensel 提升给出整个目标球。完整证明与有限精度末端截断见 `residue_dyadic_notes.md`。

这些是局部像的 Haar 比例，不是生成整数在正整数中的密度。

### 6.3 生成目标可以很多，整个固定层仍为零密度

若完整 CRT 周期满足 \(\log T\le(\log2/4-\delta)K\)，每个预定固定相位在窗口内至少有 \(\lfloor e^{\delta K}/16\rfloor\) 个参数。上述角度与本原性论证在整个窗口有效，故这些都是携带两边丰富种子的不同目标。

事实上该四次式在全部整数参数上单射，因为

\[
n(z_1)-n(z_2)=(z_1-z_2)[50(z_1+z_2)-h]
[10(t(z_1)+t(z_2))-6h].
\]

后两因子模 5 都为 \(-h\ne0\)。于是固定 \(L\) 的全部像满足精确计数

\[
\#\{n(z)\le X:z\in\mathbb Z\}
=2\cdot25000^{-1/4}X^{1/4}+O_L(1),
\]

自然密度为零。固定可达余类中的目标密度还取决于其参数原像重数，不能把总数平均除以可达类数。

### 6.4 两个超过百万的真实正反控

**通过全部 2、3、5 局部像条件，却没有本构造的整数参数：**

\[
\begin{aligned}
1001166
&=185^2+983^2+3^3+5^4\\
&=374^2+928^2+3^4+5^2\\
&=114^2+994^2+3^2+5^3.
\end{aligned}
\]

它的二进精确谓词通过，且被 3 整除；但

\[
3151^2<10(1001166-652)-268^2=9933316<3152^2.
\]

中项若来自原 source 直线，必须为 \((10t-3h)^2\)。因此不存在整数 \(t\)，更不存在整数 \(z\)。它不是因目标过小而失败。

**原 source 直线已经通过，仍被内层参数相位排除：**

\[
\begin{aligned}
1914030
&=(-1283)^2+517^2+3^3+5^4\\
&=(-1282)^2+520^2+3^4+5^2\\
&=510^2+1286^2+3^2+5^3.
\end{aligned}
\]

这里 \(t=517\)，外层判别式为 \(4366^2\)，但 \(n\equiv174\pmod{256}\)，被 \(L=1\) 的精确二进像排除。两数都有真实孙猜想表示；反控针对这一个构造以及局部到全局的误推。

对指定 \(L,n\)，还有无需搜索的精确本构造成员门：先检查 \(10(n-H)-h^2\) 是否为平方，再检查相应整数 \(t\) 的 \(h^2+200(t-C_L)\) 是否为平方，并检查分母 10、100 的整除。`target_membership.py` 返回唯一整数 \(z\) 或 `None`。在第二个反控，内层判别式为 \(164224\equiv128\pmod{256}\)，不可能是平方。该程序判的是四次构造，不是孙猜想。

## 7. 最强有限证书和独立复验

冻结输入为 `canonical_base6_mesh_inputs.json`。本轮主程序之外的独立程序 `verify_canonical.py` 没有导入或读取生成器核心，采用一次性 CRT 求和及直接整数旋转矩阵；生成器使用另一实现路线。

\[
L=1,\quad K=50000,\quad
Q_0=1085204392308464758785.
\]

28 个因子都具有形式

\[
\varpi(v)=(1+6Q_0^2)-2Q_0vi.
\]

其范数 \(p\) 有已知完全分解部分

\[
12Q_0^2\mid p-1,\qquad (12Q_0^2)^2>p.
\]

输入包含 Pocklington 见证。已知部分的全部素因子至多 4457，由试除证明；剩余大余因子没有分解。所有最终素性结论都是证明性验证，没有把 probable prime 当作 prime。

| \(n\bmod120\) | \(n\bmod1728\) | \(S\) 位数 | 第一边不同 \(q\) | 第二边不同 \(q\) |
|---:|---:|---:|---:|---:|
| 6 | 750 | 50001 | 4096 | 4096 |
| 30 | 654 | 50001 | 4096 | 4096 |
| 54 | 1230 | 50001 | 4096 | 4096 |
| 78 | 1230 | 50001 | 4096 | 4096 |
| 102 | 1422 | 50001 | 4096 | 4096 |

CRT 周期位数为 7977，参数窗口尺度为 \(2^{12500}\)。每边 10 个 bulk 因子和 4 个校正因子；每格使用全部 \(2^{10}=1024\) 个子集。第一边四格中心为 \((17,19,21,23)/64\)，第二边为 \((41,43,45,47)/64\)。每条弦均落在对应格的中央半区。

还有一个单独的全窗口证书：`residue_population_replay.py` 用 16 个理想旋转极端值及统一原始角误差界，证明同一 CRT 数列在整个窗口内的每个参数都保留全部种子。因此每个模 120 类中至少有 \(2^{4519}\) 个不同的 50001 位目标，每个仍有两边各 4096 个种子。这个目标数量使用窗口长度 \(2^{12496}\) 与周期 \(T<2^{7977}\)，并使用第 6.3 节的整数单射；它不是把同一目标的 8192 个种子误计为 8192 个目标。逐条枚举的五个代表与全窗口的解析压缩证书是两项不同核验。

独立程序逐条检查：素性、有向 Gaussian 整除、实际轴地址、三条真实标签、奇坐标、gcd、本原性、行列式恒等式、严格临界不等式、格归属、每格去重及跨边去重。共 40,960 条弦全部通过；140 次反向整除全部失败。

归一化格内簇跨度第一边不超过 \(0.000245935\)，第二边不超过 \(0.000609340\)；这些是向上取整的有理界。每边含子弧端点的最大间隙小于 \(3/64\)。最初额外试探的 \(10^{-10}\) 簇跨度界被独立程序否决，最终没有保留该错误加强；中央半格与所有主结论均通过。

本环境中完整独立检查一次实际墙钟为 142.98 秒，CPU 为 142.54 秒。它验证有限证书，不替代全 \(K\) 的解析证明。

最短复验入口是

```sh
python3 -I -B verify_fast.py
```

它在本环境约 0.44 秒完成，使用一个明确的压缩证明：全部 bulk 因子的相位同为正，精确有理数检查保证它们的总相位小于 0.1 弧度；每格空子集和全集两端相对 \(P\) 的叉积、内积均为正，故所有子集处于同一正角弧，\(q\) 严格递增。只需核验 80 条极端弦、28 个素性证书、全部因子整除与同余，便能证明全部 40,960 条弦的格归属、本原性和去重。它没有声称逐条枚举；逐条枚举已由另一个保留的程序实际完成。

四个实际破坏输入测试也均被指定的门拒绝：反转一个高斯方向、改动一个参数根、把同一因子重复当作新位、把 Pocklington 见证改为 1。

### 7.1 真正负控，不能只检查成功例

- **37 双边不可能：**每个完整轴范数含 37；两边范数若同时被它整除，须 \((25/9)^L=2\pmod{37}\)，但 \(25/9=11\)，其幂子群为 \(\{1,11,10,36,26,27\}\)，不含 2。更一般地，共享 split 素数必须 \(p\equiv1\pmod8\)，任何 \(p\equiv5\pmod8\) 均不能共享。
- **共享素数并非一律不可能：**\(L=3,y=1160\) 给 \(n=4342486519913550\)，两边范数 gcd 为 \(1828=4\cdot457\)，而 \(457=21^2+4^2\equiv1\pmod8\)。方向相反、同一参数实际成立。这是范数整除正控，不宣称临界网。
- **字数不等于种子数：**在真实 \(n=33\)，\(P=2+i\)、\(Q=(2+i)^2\) 分别对应标签 \((3,0)\)、\((1,1)\)。重复列两次同一素因子有四个二进字，却只有三个旋转端点、两个数值种子 \(5,13\)。
- **仅同余兼容不等于 base-6 来源：**早期 identity-ray 证书中的 22/28 个素数均未通过 \(v_2(\operatorname{ord}_p6)=2\) 的来源门，实际值在 19 至 26。最终证书已改用上述 canonical 类，并逐因子通过来源门。
- **真范数、本原也不等于临界：**不加校正的原始弦及仅用一个 bulk 因子的弦仍满足真实范数与本原性，却过短。实际反向因子则直接不能整除正确端点。

## 8. 普通高度的明确失败条件

对所有 \(L\ge1\)，\(D>9B,E>10B,h>8B\)，从而

\[
M_L>40\cdot9\cdot10\cdot64\cdot63^2 B^8
=914457600 B^8.
\]

所以 \(m_L=M_L/4096>B^8\)。Canonical 类的非实素因子虚部为非零 \(m_L\) 倍数，故

\[
N(\varpi)\ge m_L^2+1.
\]

两枚这样的素因子（含同一因子平方）已令范数超过 \(m_L^4>B^{32}>A^{32}\)。若要求 \(n\le A^{32}\)，每个端点最多只含一枚，不能形成增长的子集簇。

更一般地，若非实素因子与 \(D_i\) 互素，并逐个满足
\(\bar\varpi/\varpi\equiv1\pmod{D_i}\)，则 \(D_i\mid\Im\varpi\)，故 \(N(\varpi)>B^2\)。因此在同一高度窗每边至多十枚素因子，全部二进开关至多 \(2^{10}\)。若同时保持两边半差模数，则 \(\gcd(D,E)\mid7\)、\(\operatorname{lcm}(D,E)>B^2\)，给至多五枚。

这些结论不排除改用其他相容因子、采用本原性平均筛选、让合成块整体保持同余，或利用实际端点额外因子。它们说明：只缩小充分模数、却仍要求每个素因子单独保持所有原始弦同余，不能解决普通高度问题。

## 参考资料

[1] Wataru Kai, *Notes on Mitsui’s Prime Number Theorem with Siegel zeros*, arXiv:2209.11816v3，Theorems 1.2.1、3.1.1。<https://arxiv.org/html/2209.11816v3>；PDF：<https://arxiv.org/pdf/2209.11816>。本轮已直接检查凸集、模数和误差的一致性。

[2] Keith Conrad, *Using Quadratic Reciprocity (CTNT 2024)*，Theorem 8.6，PDF 第 21–22 页。<https://ctnt-summer-math.media.uconn.edu/wp-content/uploads/sites/1632/2024/06/CTNT-usingQR.pdf>。

[3] T. Mitsui, *Generalized Prime Number Theorem*, Japanese Journal of Mathematics 26，原始论文。<https://www.jstage.jst.go.jp/article/jjm1924/26/0/26_0_1/_pdf/-char/en>。本轮实际调用的是 [1] 给出的统一凸集表述。

[4] 项目 #93，冻结提交及路径见第 1 节。本报告所有新计数界、CRT 预算推导、canonical 类应用、局部像分类与有限正反控，均应按本轮给出的证明和代码审计，而不应从引用名称直接推定。

[5] Jesse Thorner and Asif Zaman, *A unified and improved Chebotarev density theorem*, Algebra & Number Theory 13(5), 2019。Theorems 3.3、5.1（以及 1.4），参数式 (3-1)。<https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf>。这里调用的是固定基域的导子参数版本，而非把整个射线类域判别式直接代入的较弱版本。
