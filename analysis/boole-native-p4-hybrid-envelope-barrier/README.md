# Certified low-mark obstruction for the exact hybrid sieve envelope

**低标记带本身足以阻断这两种上筛的逐点混合。** 在 #1402 的完整原生盒内，即使对每条纤维、每个标记素数都取 #1408 线性上筛与 #1413 换元 Selberg 上筛中较小的一个，并允许后者使用**完整精确分母**、逐标记选择截断，单标记 Richert 的归一化主项仍至多为 \(-1/32\)。只用 \(t=\log\ell/\log D\le21/25\) 的低带就能证明这一点。在 \(D=X^{.233}\) 时，这正是 \(\ell\le X^{.19572}\)。结果约束的是该混合证书的可达上界，实际标记和及 \(P_4\) 仍未决定。 [原生盒 #1402](https://github.com/Samsen879/a303656/pull/1402/files) · [Richert 参数 #1408](https://github.com/Samsen879/a303656/pull/1408/files) · [换元上筛 #1413](https://github.com/Samsen879/a303656/pull/1413/files)

### 完整换元分母的上界

令 \(L=\log X\)，固定 \(0<\kappa\le.235\)、\(0<x<1/2\)，取 \(D=X^\kappa,\ z=D^x\)。保留原方程 \(Rr_2-Cp=h\)、模 \(168\) 地址和两端 \(X<s+9Cp\le2X\)。对 \(\ell\ge z\) 且 \(\ell\nmid168CRh\)，换元 \(p=\ell u\) 后，
\[
u=u_0+168Rj,\qquad r_2=r_{20}'+168C\ell j,\qquad
N=\frac{X}{1512CR\ell}.
\]
\(N\) 是实际整数 \(j\) 窗的长度参数。排除的标记素数每纤维只有 \(O_{\kappa,x}(1)\) 个，倒数总和为 \(O_{\kappa,x}(z^{-1})\)。下界只使用其余标记的非负惩罚。低带上 \(N\ge X^{.2836+o(1)}\)，且 \(\log r_2=\log(X/R)+O(1)\) 在原窗内一致。

用 \(r\) 表示筛素数。设 \(\nu_1(r)\) 是 \(r_2\) 的坏根数，\(g_r\) 是保留 \(r_2\ne0\bmod r\) 后 \(u=0\bmod r\) 的条件比例。对于 \(r<z\)，换元保留原纤维的 \(g_r\)。记
\[
a_r=\frac{\nu_1(r)}{r-\nu_1(r)},\qquad
\Delta_r=(1+a_r)\frac{g_r}{1-g_r},\qquad
V(z)=\prod_{r<z}(1-g_r),\qquad
A_1=\prod_r(1-1/r)(1+a_r).
\]
对可行纤维，#1413 的精确 Selberg 分母满足
\[
G(Q)=
\sum_{\substack{b<Q\\b\mid\prod_{r<z}r}}\Delta(b)
\sum_{\substack{d<Q/b\\(d,b)=1}}a(d)
\ \le\
\frac{A_1}{V(z)}\bigl(\log Q+o(L)\bigr).
\tag{1}
\]
这里 \(a,\Delta\) 按平方自由乘法延拓，误差对原盒、低带和所有可用 \(Q<\min r_2\) 一致。只筛更少的 \(u\) 根也满足同一上界。

为证 (1)，将内和的 Dirichlet 积提取 \(\zeta(1+s)\)。余下卷积 \(c(n)\) 的常规局部因子为 \((1+a_r r^{-s})(1-r^{-1-s})\)，其中 \(a_r=1/(r-1)\)，非常数项的绝对质量为 \(O(r^{-2})\)。例外素数除 \(168C\ell b\)，其对数乘积为 \(O(L)\)。在 \(L^2\) 处分割，这些素数的倒数和为 \(O(\log\log L)\)，带 \(\log r\) 的倒数和为 \(O((\log L)^2)\)。因此 \(\sum_n |c(n)|\log(2n)\ll(\log L)^{O(1)}\)。调和和给出内和
\[
 A_1\prod_{r\mid b}(1+a_r)^{-1}\log(Q/b)
 +O((\log L)^{O(1)}).
\]
首项系数及其倒数均在 \((\log L)^{O(1)}\) 内，故可统一以 \(\log Q+o(L)\) 上界。最后去掉外和的 \(b<Q\) 限制，利用 \(\Delta_r/(1+a_r)=g_r/(1-g_r)\)，即得 \(1/V(z)\)。

原素数参考量乘标记密度为 \(N/(A_1\log(X/R))(1+O(L^{-1}))\)。因此使用 #1413 的实际区间余项 \((N+O(1)+Q^2)/G(Q)\) 时，归一化系数至少为
\[
(1-o(1))\,\frac{\log(X/R)}{\log Q+o(L)}
\left(1+\frac{Q^2}{N}\right)\ \ge\ 2-o(1).
\]
若 \(Q\le\sqrt N\, L\)，直接用 \(\log(X/R)\ge\log N+O(1)\)。若 \(Q>\sqrt N\, L\)，则 \(Q^2/N>L^2\)，而 \(\log Q=O(L)\)。这给出了可迁移的瓶颈：**即使给足第二条式子的全部小素数生存积，固定纤维的区间余项仍把第一条式子的可用对数水平限制在半个窗长。** [Selberg 区间上界，Nowak Lemma 1](https://arxiv.org/pdf/math/0410010)

### 低带的混合预算

线性上筛系数至少是 \(\max\{1,(10/3)x/(1-t)\}\)。所以即便逐点选择两种上界中较强者，低带的归一化惩罚仍至少为 \(\frac54 I(x)+o(1)\)，其中
\[
I(x)=\int_x^{21/25}
 \frac{\max\{1-t,\min\{(10/3)x,\,2(1-t)\}\}}{t}\,dt .
\]
这里使用真实标记素数的倒数和，有限个坏素数的一致删除已计入。因子 \(5/4\) 来自原大小认证 \(p\le D^k\) 和 \(y=D^Y\)：原盒内 \(k\ge21/5\)，而可行的 \(Y\le1\) 满足 \(Y>k/5\)，故
\[
\lambda(1-t/Y)\ge\frac{Y-t}{5Y-k}\ge\frac54(1-t)
\qquad(x\le t\le21/25).
\]
该比较逐纤维成立，故保留原非负权 \(2\log q/L\) 和完整标签求和。这里的范围是每组**固定**可行指数参数，切换截断 \(Q\) 可随纤维和标记移动。 [线性筛函数与加权包络](https://doi.org/10.1017/S0305004125000258)

下面的纯有理复验给出 \(I(x)-\tfrac45 f(1/x)>\tfrac1{40}\)。对 \(x\le .19\)，只用 \(1-t\) 分支。对其余参数，以 \(1/1000\) 分格，取格内最小的 \(x\)、最大的积分起点和向下取整的右矩形和。\(x\ge1/4\) 时用标准下筛公式 \(f(1/x)=2e^\gamma x\log(1/x-1)\) 给上界。因而 \(f(1/x)-\tfrac54 I(x)<-1/32\)。




实跑输出 `309 49679669`。#1413 的高带改进仍成立。要用同一 Richert 权关闭 \(P_4\)，下一项有效输入是能低于上述混合下限的**真实低带标记和上界**，例如对多条纤维共同估计 Selberg 区间余项。单纤维内进一步计算分母或调整截断，无法消除已认证的缺额。
This constrains the two specified certificate envelopes, not the actual weighted count or more general sieve methods.
