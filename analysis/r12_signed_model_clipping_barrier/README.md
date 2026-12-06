# Prove a real L² obstruction to clipping the signed approximation

**平方根对数权的负项在真实整数窗里有正的主阶质量。** 因此，把先前的有符号近似逐标签裁剪成非负值，会与真布尔计数产生一个严格正的归一化 \(L^2\) 误差。这个障碍来自实际四惰性素数余量，在完整两组原生标签上成立。原有符号近似的 \(L^2\) 残差仍未判定。

### 真命中与非范数项的分离

保留 \(X<n\le2X\)、\(n\equiv11\bmod216\)、\(n\equiv a\bmod7\) 的实际均匀平均。沿用两组标签
\[
s=3^{c_0+6i}+5^d,\qquad
d\in\{5,23\},\qquad
0\le i<J=\left\lfloor\frac{\log X}{12\log3}\right\rfloor,
\]
其中 \(c_0\) 使标签避开目标的模 \(7\) 余数。写 \(L=\log X\)、\(D=\sqrt X\)、\(m_s=(n-s)/9\)。于是 \(m_s\equiv5\bmod24\) 且 \(7\nmid m_s\)。记 \(b\) 为真两平方指示，\(V_X=L^{-1/2}\sum_s b(m_s)\)。令 \(I(m)\) 为 \(m\) 的完整惰性素数部分，定义
\[
w_D(m)=\sum_{\substack{d\mid I(m)\\d\le D}}(-1)^{\Omega(d)}
                  \frac{\log(D/d)}{\log D},
\qquad Z_X=\frac1{\sqrt{2L}}\sum_s w_D(m_s).
\]

这里有一个精确反射式。令 \(M=\log I(m)\)，
\[
R_m(x)=\sum_{d\mid I(m)}(-1)^{\Omega(d)}(x-\log d)_+.
\]
因为 \(m\equiv1\bmod4\)，互补除子 \(d,I(m)/d\) 同号。逐项相减得
\[
R_m(x)-R_m(M-x)=(x-M/2)b(m).
\]
特别地，若 \(I(m)\le D\)，就有 \(w_D(m)=(1-\log I(m)/(2\log D))b(m)\)。因此平方根权的真实分解是
\[
Z_X=2^{-1/2}V_X+W_X+o_{L^2}(1),
\qquad
W_X=\frac1{\sqrt{2L}}\sum_s
 w_D(m_s)\mathbf1_{\{b(m_s)=0,\ I(m_s)>D\}}.
\]
误差只来自真命中：在 \(I\le e^{\sqrt L}\) 上，系数误差为 \(O(L^{-1/2})\)，用已证的 \(\|V_X\|_2=O(1)\) 即可。在 \(e^{\sqrt L}<I\le D\) 上，真命中强制一个大平方因子，每标签的实际点比例为 \(O(e^{-\sqrt L/2}+X^{-1/2})\)。在 \(I>D\) 上，同一倍数计数给每标签 \(O(X^{-1/4})\) 的比例，此时用 \(|w_D|\le\tau(m)\ll_\epsilon X^\epsilon\)。后两段即使用标签 Cauchy 也趋零。

### 一个严格的 \(L^2\) 障碍

取四个不交的指数区间
\[
\mathcal B_4=[.182,.189]\times[.190,.197]\times[.198,.205]\times[.206,.213].
\]
考虑实际余量 \(m=A p_1p_2p_3p_4\)，其中 \(A\) 无惰性素因子，各 \(p_i\) 是对应区间内的惰性素数，\(u_i=\log p_i/L\)。设 \(\sigma=\sum_i u_i\)。所有单素数和二素数积低于 \(D\)，所有三素数积高于 \(D\)。直接加原权得到
\[
w_D(m)=3-4\sigma\le-0.104,\qquad b(m)=0.
\]
这个分解唯一。令 \(N_{4,X}\) 为只保留此盒的 \(-w_D\) 标签和，归一化为 \(1/\sqrt{2L}\)。记 \(C_f=K\prod_{p\equiv3(4)}(1-p^{-2})\)，即无惰性素因子整数的首项常数，允许因子 \(2\)。则
\[
\mathbb E_{\mathcal C}N_{4,X}\longrightarrow
\gamma_4=
\frac{7C_f}{32\sqrt2\,6\log3}
\int_{\mathcal B_4}\frac{4\sigma-3}{\sqrt{1-\sigma}}
                  \prod_{i=1}^4\frac{du_i}{u_i}>0.
\]

这一步数的是实际整数。固定 \(P=\prod_i p_i\) 和实际标签 \(s\) 后，商 \(A\) 的两端点为 \((X-s)/(9P)\) 和 \((2X-s)/(9P)\)，模 \(168\) 地址为一个 \(1\bmod4\) 的单位类。固定模 Selberg–Delange 给该类内无惰性素因子整数的首项 \(C_f y/(48\sqrt{\log y})\)。在模 \(168\) 的字符展开中，只有主字符和 \(\chi_4\) 有指数 \(1/2\)，删掉偶数使两项各带 \(1/2\)。由于 \(\sigma\le .804\)，两端点都在正幂尺度，固定模误差可以一致求和。除以实际目标点数 \(X/1512+O(1)\) 后，商计数给 \(168/48\)，四个素数调和和各给 \(1/2\)，合为 \(7/32\)。再用 \(2J/L\to1/(6\log3)\) 即得公式。整个计算没有使用标签独立性。[Selberg–Delange 方法](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/200/4/114347/remarks-on-the-selberg-delange-method)

现在逐标签裁剪，定义 \(Z_X^+=(2L)^{-1/2}\sum_s\max(w_D(m_s),0)\)。有 \(Z_X^+-Z_X\ge N_{4,X}\)。先前已证的校准给 \(\mathbb E_{\mathcal C}(Z_X-V_X)\to0\)，所以 Jensen 直接给出
\[
\boxed{\displaystyle
\liminf_{X\to\infty}\mathbb E_{\mathcal C}(Z_X^+-V_X)^2
\ \ge\ \gamma_4^2>0.}
\]
四素数盒自身的二阶下界也来自异标签项。它的权一致有界，而同标签项为 \(O(L^{-1/2})\)。

相反符号也有实际主阶子族。取两惰性素数的指数窗 \([.18,.22]\times[.54,.58]\)，商仍无惰性素因子。此时只有 \(1,p_1\) 进入除数和，故 \(w_D(m)=2u_1>0\)，而 \(b(m)=0\)。同一实际商计数给严格正的归一化首矩，公式把 \(7/32\) 换成 \(7/8\)，并把积分分子换成 \(2u_1\)。所以高惰性部分确实含两个主阶符号。原有符号残差的下一项是这些部分在**共同目标 \(n\)** 上的交叉抵消，以上各自的首矩无法决定它。

### 原生正反控

下面用同一个窗、同一目标单元和同一实际标签核查两个符号。指数窗比较全用整数。

Replay the independently validated two- and four-inert-prime controls with `python3 -I -S -B verify.py`.

输出为 `560817292141955 [1, 4, 6, 0, 0]` 和 `308607949335107 [1, 1, 0]`。此次只读，未改变例外率或原有符号残差的结论。
The four-prime witness uses the exact stated exponent box; its values were independently chosen and checked. The positive lower bound applies to the clipped model, not to the unmodified signed residual.
