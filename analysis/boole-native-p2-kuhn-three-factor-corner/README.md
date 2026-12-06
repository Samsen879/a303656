# Actual weighted three-factor corner subtraction and a precise remaining P2 threshold

**有序三因子扣除可以无条件支付 \(\ell_1\ell_2\le X^{.430}\) 的实际角区。** 在 #1402 的完整原生盒里，改用 Kuhn 权后，正权行至多有三个素因子。扣除已控制的角区后，要证 \(P_2\)，只需对其余真实三因子行证明一个明确的加权上界。该上界目前未证。 [#1402 原盒](https://github.com/Samsen879/a303656/pull/1402/files) · [#1422 余项预算](https://github.com/Samsen879/a303656/pull/1422/files)

### 真正的三因子扣除

取 \(z=X^{.120},\ y=X^{.291},\ D=X^{.480}\)。在 \(p\) 无小于 \(z\) 的素因子的行上，用
\[
W(p)=1-\frac12\#\{\ell\mid p:\ z\le\ell<y,\ \ell\text{ 为素数}\}.
\]
平方因子行沿用 #1405 的整数倍数界支付。对其余行，\(W>0\) 意味着至多一枚素因子小于 \(y\)。四枚素因子随即迫使 \(p\ge zy^3=X^{.993}\)，超出原窗的 \(p\le X^{.990}\)。因此只须扣除唯一排序的 \(p=\ell_1\ell_2\ell_3\)，其中 \(\ell_1<\ell_2<\ell_3\)、\(\ell_1\ge z,\ \ell_2\ge y\)。若 \(\ell_1<y\)，扣除权恰为 \(1/2\)，否则为 \(1\)。 [Kuhn 权与换元扣除](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C) · [#1405 平方因子预算](https://github.com/Samsen879/a303656/pull/1405/files)

把原参考和记为 \(\mathfrak M_X=\sum_{\mathfrak f}(2\log q/L)B_{\mathfrak f}V_{\mathfrak f}(z)\asymp XL\)。下述系数均以 \(2e^\gamma\mathfrak M_X\) 为单位。由 \(D=z^4\) 的下筛及 #1422 的单标记余项，扣除任何三因子之前的净下界系数超过
\[
\frac{\log3}{4}-
\frac12\int_{.120}^{.291}
 \frac{dv}{v\min\{3,(.480-v)/.120\}}
>.079.
\tag{1}
\]

在 \(\ell_1\ell_2\le X^{.430}\) 的角区，固定 \(e=\ell_1\ell_2\)，对真实 \(r_2\) 素数序列施加 \(e\mid p\)，再对 \(p/e\) 上筛到 \(w=(D/e)^{1/3}\)。因为 \(e\ge X^{.411}\)，有 \(w\le X^{.023}<z\)，而真 \(\ell_3\ge y\) 必然通过。所有余项的额外除数都是 \(ed\le D\)，可直接由 #1422 支付。同一 \(e\) 只有一个有序分解。记 \(v_i=\log\ell_i/L\)，上筛系数相对于原生存积、再除以 \(2e^\gamma\)，至多为 \(.120/(.480-v_1-v_2)+o(1)\)。这是 \(F(3)\) 与 \(V(w)/V(z)\) 的乘积。局部标记密度至多 \(1/((\ell_1-1)(\ell_2-1))\)，移动坏素数在这些固定正幂带内的倒数和一致为 \(o(1)\)。

角区内 \(v_1\in[.120,.139]\)、\(v_2\in[.291,.310]\)，且权恒为 \(1/2\)。用整矩形覆盖，真实角区的扣除系数至多
\[
\frac{.120\, (.019)^2}{2(.480-.430)(.120)(.291)}+o(1)
<\frac1{75}+o(1).
\tag{2}
\]
因此，令 \(\mathcal T_>(X)\) 为 **\(\ell_1\ell_2>X^{.430}\)** 的真实有序三因子扣除，含原权 \(2\log q/L\) 和 \(W(p)\)。一个足够的 \(P_2\) 输入是
\[
\limsup_X\frac{\mathcal T_>(X)}{2e^\gamma\mathfrak M_X}\le .065.
\tag{3}
\]
(1)–(2) 给 (3) 留有严格裕量。此处仍使用完整原盒和原窗。

### 两个真实乘积的换元与余项缺口

固定原标签 \(s,t\)，置 \(h=(s-t)/9\)、\(U=C\ell_1\)、\(V=\ell_2\ell_3\)。换元后的精确读法是
\[
r_2=\frac{UV+h}{R},\qquad
\frac{X-s}{9}<UV\le\frac{2X-s}{9},\qquad
UV\equiv\frac{n_*-s}{9}\pmod{168},
\]
其中 \(n_*\) 是原模 \(1512\) 的目标地址。若对 \(r_2\) 施加筛除数 \(d\)，准确的测试为 \(UV\equiv-h\pmod{Rd}\)。这个式子也适用于 \(d\) 与 \(R\) 共因子的情形，此时模数仍是乘积 \(Rd\)。排序、\(W\) 和两个窗端点都在 \(U,V\) 的原和内。

在平衡三因子区，靠近 \(1/3\) 的两个最小因子的乘积远超 #1422 可读的 \(.481\)。反向读 \(R\) 时，即使只取 \(d=1\)，也有一个具体的两范数缺口。取留在实际乘积窗内、排序已分离的矩形，固定 \(U,V\) 的模 \(168\) 类。对 \(UV\equiv-h\bmod R\) 展开乘法字符，两乘积对应真实系数 \(A(u),B(v)\)。就本原导子等于 \(R\) 的部分，用完整字符 \(L^2\) 大筛分别估计两轴再做 Cauchy–Schwarz，所得预算为
\[
\ll L^{O(1)}
\frac{\sqrt{(U_0+Z^2)(V_0+Z^2)U_0V_0}}{Z},
\qquad R\asymp Z,\quad U_0V_0\asymp X.
\]
这里 \(U_0,V_0\) 是两个乘积的尺度，系数平方和由固定幂除数矩控制。在平衡区两者都远小于 \(Z^2\)，故该预算为 \(L^{O(1)}Z\sqrt X\)。原 \(Z\) 的指数在 \([.505,.507]\)，预算超出每标签对的 \(X\) 参考尺度 \(X^{.005}\) 至 \(X^{.007}\)，尚未计入对数节省及 \(d\) 的求和。**要推进 (3)，需要保留 \(\overline{\chi(-h)}\) 与两条实际乘积的联合信息，或利用 \(R=Sr_1\) 得到比完整两范数更强的余项界。** 这个计算约束该大筛用法，实际有符号余项可能更小。 [Montgomery–Vaughan，乘法大筛](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-ii/large-sieve/FB31A4B49C6B5F1DA3050135EE2EF1D5)

### 精确复验

下式复验 (1)–(2)，并在同一个原生窗用两个不同的 \(R\) 核对真实三因子、真 \(r_2\) 和两端点。有限行验证换元地址，宏观上界来自筛余项。


The exact verifier uses the maximum of the two interval endpoint kernel values, since the kernel has an interior minimum at v=.240. This certified upper sum preserves the stated .079 margin. No P2 lower bound is asserted.
