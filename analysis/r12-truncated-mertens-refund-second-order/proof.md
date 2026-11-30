**受限辅因子可以把 #642 所选族的余项进一步降到 \(\Theta(X\log\log X/(\log X)^2)\)。** 取 \(c\le X^\eta\) 的平方自由光滑辅因子，不必纳入整个 primorial 的除子集。证明的关键是原 Selberg 权的一阶变形在辅素数的三种放置中精确抵消，剩下的二阶项可显式求和。辅因子截断、混合根的真实窗口误差和权重变形分别计入同一个预算。 [#642](https://github.com/Samsen879/a303656/pull/642/files)

### 量词与结论

保留 #639/#642 的核心族 \(\mathcal M_X\)、\(X<m\le2X\)、\(s=152,\ t=78152,\ J=432,\ B=220\) 和实际窗口 \(I=(X,2X]\)。核心有固定偶数 \(K\ge4\) 个互异好素数，均为 \(7\bmod12\)，每个至少为 \(X^\epsilon\)。令 \(Z=X^{1/2+1/(2K)}\)。把指数箱取得足够窄，使某个固定 \(\gamma>0\) 满足：

- 任意 \(K/2\) 个核心素数的乘积至多为 \(ZX^{-\gamma}\)。
- 任意 \(K/2+1\) 个核心素数的乘积超过 \(Z\)。

固定 \(0<\eta<\min(\gamma,\epsilon/18)\)，令
\[
L=\log X,\qquad
C_*>\frac{1000}{\min(\eta,\gamma-\eta)},\qquad
2\le Y\le \exp\!\left(\frac{L}{C_*\log L}\right).
\]
只取
\[
\mathcal C=\{c\mid E_Y:\ c\le X^\eta\},
\]
其中 \(E_Y\) 是不超过 \(Y\) 的好惯性筛素数之积。在每个 \(cm\) 上计入**全部**根分配，用同一实际窗口和原始 \(\lambda_d=0\)（\(d>Z\)）求带符号余项 \(R_{\mathcal C}\)。由于核心素数大于 \(Y\)，每个模数的分解唯一。 [#639 的核心和正权下界](https://github.com/Samsen879/a303656/pull/639/files)

设 \(N_B\) 为实际单元大小，\(B_X=N_B\sum_{m\in\mathcal M_X}W_h(m)/m\asymp X/L\)，并记
\[
P_Y=\prod_{\ell\mid E_Y}(1-2/\ell),\quad
b_\ell=(1-2/\ell)\log\ell,\quad
S_Y=\sum_{\ell\mid E_Y}\frac{2b_\ell^2}{\ell-2}.
\]
若 \(A_h\) 是 \(V_h(y)\) 的 \(\log y\) 首项系数，置 \(\kappa=A_h/V_h(Z)\)。则一致地对上述 \(Y\)，
\[
\boxed{\displaystyle
R_{\mathcal C}=
-2P_Y\left(
B_X+\binom K{K/2}N_B\kappa^2 S_Y
               \sum_{m\in\mathcal M_X}\frac1m
\right)
+O\!\left(XL^{-3}+X^{1-\delta}\right),
\qquad
0<\delta<\frac{\epsilon}{24}-\frac{3\eta}{4}.
}
\]
取 \(Y=\exp(L/(C_*\log L))\)，有 \(P_Y\asymp\log L/L\)。二阶项相对 \(B_X\) 为 \(O((\log L)^{-2})\)，所以该族余项为 \(-\Theta(X\log L/L^2)\)。

### 联合预算

**原权重的线性项消失。** 对固定标签和筛支持，设 \(g(p)=2/(p-2)\) 并平方自由乘法延拓。\(f(n)=ng(n)\) 的 Dirichlet 级数是
\[
\frac{\zeta(z)}{L(z,\chi_4)}H_h(z),
\]
其中 \(H_h\) 的 Euler 乘积在 \(\Re z>1/2\) 绝对收敛。好惯性素数处的一次项相消，其他改动只有固定的有限因子。固定模 \(4\) 的零点空区给出 \(H_h(z)/L(z,\chi_4)\) 在 Selberg–Delange 所需区域内的至多对数幂增长。系数非负，可自作主控；在维数 \(1\) 的展开中，\(1/\Gamma(1-j)=0\) 消去 \(j\ge1\) 的系数。分部求和遂给出
\[
V_h(y)=A_h\log y+D_h+O_A((1+\log y)^{-A}),\qquad A_h>0,
\]
对任意固定 \(A\) 成立。此处只用固定模数，移动的排除素数在下一步处理。 [Chang–Martin，Proposition 2.3 与 Theorem A.13](https://arxiv.org/pdf/1908.00035)

设 \(d\) 是一个 \(K/2\) 元核心子积，\(u\mid c\)。用精确卷积
\[
V_{h,du}(y)=
\sum_{\operatorname{supp}(r)\subseteq\operatorname{supp}(du)}
 a_{du}(r)V_h(y/r),\qquad
a_{du}(p^j)=(-g(p))^j,
\]
其中 \(V_h(v)=0\) 对 \(v<1\)。取 \(y=Z/(du)\ge X^{\gamma-\eta}\)。令 \(\nu=\min(1/4,1/\log Y)\)。卷积系数的绝对 \(\nu\) 矩，连同归一化因子 \(\prod_{p\mid du}(1+g(p))\)，为 \(O(L^{14})\)：对辅素数用 \(p^\nu\le e\)、\(g(p)\le3/p\) 和 \(-\log(1-g(p)p^\nu)\le3g(p)p^\nu\)；核心只有固定个数。于是 \(r>y^{1/2}\) 的尾，包括对数矩，至多 \(O(L^{16}e^{-(\gamma-\eta)\nu L/4})\)。其余项可一致代入 \(V_h\) 的展开。

对几何级数求和及求一阶对数矩，得到
\[
\lambda_{du}
=\mu(du)\left(T_d-\kappa\sum_{\ell\mid u}b_\ell\right)
+O(L^{-10}),
\qquad
T_d=\frac{A_h\log(Z/d)+D_h+
                  A_h\sum_{p\mid d}(2/p)\log p}{V_h(Z)}.
\]
截止的幂次余量保证恰好两个互补的 \(K/2\) 元核心子集可进入 \([d,e]=m\)，并且所有辅因子放置都经过真实截止。对一个辅素数，把“只在左、只在右、两边都在”的符号除以其 Möbius 符号，得到 \(+1,+1,-1\)。左右包含指标的带符号和各为零，同一素数的左右乘积和为 \(-1\)，不同素数的交叉项也为零。故
\[
W_h(cm)=\mu(c)\left[
 W_h(m)-\binom K{K/2}\kappa^2
                  \sum_{\ell\mid c}b_\ell^2\right]
+O(3^{\omega(c)}L^{-10}).
\]
一阶项的抵消发生在真实原权重的渐近式中，不需要给每个扩展模数强加精确的乘法关系。

**辅因子截断及纯根。** 纯根核心的命中数仍为零，因为 \(4m\mid n-s\) 或 \(4m\mid n-t\) 在实际窗口不可能。其贡献恰为 \(-2N_B2^{\omega(c)}W_h(cm)/(cm)\)。将上面的**主项模型**从 \(c\le X^\eta\) 延到全部 \(c\mid E_Y\)，只需控制
\[
\sum_{\substack{c\mid E_Y\\c>X^\eta}}
 \frac{2^{\omega(c)}}{c}\bigl(1+(\log c)^2\bigr)
 \ll L^5 e^{-\eta\nu L/2}.
\]
这是 Rankin 界，使用 \(\prod_{\ell\mid E_Y}(1+2\ell^{-1+\nu})\ll L^3\)。因此延拓尾远小于 \(L^{-3}\)；真实窗项仍只在截断集上计算。主项的 Euler 恒等式为
\[
\sum_{c\mid E_Y}\frac{\mu(c)2^{\omega(c)}}c
     \sum_{\ell\mid c}b_\ell^2=-P_YS_Y.
\]
权重误差求和至多支付 \(\prod_{\ell\mid E_Y}(1+6/\ell)\ll L^3\)。又有 \(S_Y\ll(\log Y)^2\)，给出结论中的二阶项及其相对大小。 [固定模 Mertens 公式](https://doi.org/10.1016/j.jnt.2006.12.015)

**混合根的真实窗口。** 继续用 #628/#634 的内层相位界 \(X^{-\epsilon/12+o(1)}\) 和低模乘法特征代价 \(O(\sqrt c)\)。这里核心 \(m\asymp X\)，完整模数为 \(cm\)。相位估计仍由**核心**尺度控制；在长单轴的 Type I 界中，多出的 \(c\) 因子由 \(\eta<\epsilon/18\) 吸收，Type II 的部分对角估计不变。需要保留的额外收益是，真实端点的变化项为 \((e-s_0)/(Jcm)\)。在相对宽度 \(\Delta\) 的箱内，它只漂移 \(O(\Delta/c)\)。低模偏移继续保留在相位中，端点上用 \(O(1/Q)\) 条带控制。

每个 \(c\) 的相对误差因此为
\[
X^{o(1)}
\left(\Delta/c+1/Q+\Delta^{-1}\sqrt c\,X^{-\epsilon/12}\right).
\]
取 \(\Delta=X^{-\epsilon/24}c^{3/4}<1\)。首尾两项均为 \(X^{-\epsilon/24}c^{-1/4}\)。保留原截止的区间掩码、根重数及标签后，每个 \(c\) 的核心箱总量至多 \(X^{1+o(1)}\)。即使用全部整数作上界，\(\sum_{c\le X^\eta}c^{-1/4}\ll X^{3\eta/4}\)，也得到显示的幂次节省。网格项由 \(Q\ge X^\epsilon\) 控制。 [#628 两轴](https://github.com/Samsen879/a303656/pull/628/files) · [#634 单素数轴](https://github.com/Samsen879/a303656/pull/634/files)

### 同窗原生复验

有限对照仍用同一对标签、同一单元和同一窗口。本例取 \(Z=\lfloor X^{3/4}\rfloor\) 检查截断边缘，使被排除的 \(253=11\cdot23\) **有非零原权重**。它是硬截止的有限对照；上述定理另有明确的核心截止余量。两个单素数扩展给出正的纯根退款，被截去的乘积给出负的纯根项。有限截断主项为 \(185/253\)，完整 Euler 乘积为 \(189/253\)。

Use the attached `replay.py` for the independent controls.
