# Eliminate both induced nonprincipal conductors on the full four-core 2+2 split

**四核 \(2+2\) 的两类非主非本原字符都可在完整范围内消去，带原硬权的总量为 \(O_\varepsilon(X^{9/10+\varepsilon})\)。** 关键是把商 \(v\) 留在大筛系数里，使乘积 \(Rv\) 的长度至多为 \(X\)。对 conductor \(p\) 固定另一个素数 \(q\)，最后只支付 \(\sum_q1/(q-1)\)。三种原筛配对、赋值屏蔽和 \(B=4,220\bmod432\) 两个模 7 条件权子单元均保留。

### 精确字符拆分

取原四核 \(K>X^{16/15}\)、\(Z=X^{3/5}\)，四枚核心素数均大于 \(X^{1/5}\)。固定实际 \(2+2\) 读法，令 \(R=r_1r_2\) 读 \(s\)，\(Q=pq\) 读 \(t\)。由原筛支撑，每枚核心素数都小于 \(X^{2/5}\)。在真实商窗中，
\[
n=s+4Rv,\qquad
\frac{X-s}{4R}<v\le\frac{2X-s}{4R},\qquad
Rv\equiv h=(t-s)/4\pmod{pq}.
\]
固定合格辅素数 \(\ell>W\)、\(\ell\nmid h\)。记 \(\nu(n)=w(n)\chi_{s,t}(n)\) 为原条件权乘屏蔽，\(\xi_\ell(n)=1-(\ell/2)\mathbf1_{n\equiv s,t\pmod\ell}\)。

对 \(d=p,q\)，令 \(J_d=\mathbf1_{Rv\equiv h\pmod d}\)、\(U_d=\mathbf1_{d\nmid Rv}/(d-1)\)、\(E_d=J_d-U_d\)。CRT 精确给出
\[
J_pJ_q=U_pU_q+E_pU_q+U_pE_q+E_pE_q.
\]
四项依次是主字符、conductor \(p\)、conductor \(q\) 和本原 conductor \(pq\)。例如 conductor \(p\) 的项是
\[
E_pU_q
=\frac{\mathbf1_{q\nmid Rv}}{(p-1)(q-1)}
\sum_{\substack{\chi\bmod p\\\chi\ne\chi_0}}
\overline{\chi(h)}\,\chi(r_1r_2v).
\]
这里的 \(\mathbf1_{q\nmid Rv}\) 保留了诱导字符在模 \(pq\) 非单位处取零的条件。

### 在原硬截止下应用大筛

固定 nuisance 素数 \(q\)。对每种原筛配对 \(\{a,b\}\)，将 \(C_\ell(Z/a,Z/b)\) 展开为三个精确层，分别使用 \((u_1,u_2)=(\ell,1),(1,\ell),(\ell,\ell)\)，系数为 \(1,1,g_\ell-1\)。每层再对公因子 \(e\) 以 \(g(e)\) 求和，保留
\[
aeu_1\le Z,\qquad beu_2\le Z.
\]
因此 \(q\) 的原筛伙伴可以是任一合格核心素数，实际根分组没有取代筛配对。 [#690 的原硬权二次型](https://github.com/Samsen879/a303656/pull/690/files)

固定 \(e,u_1,u_2\) 和各变量的低模剩余类。此时 \(\nu(s+4Rv)\xi_\ell(s+4Rv)\) 是常数，\(q\nmid Rv\) 是各变量的排除条件。窗口、核心下沿和两个硬截止均为整数乘积比较。可将各变量的对数舍入到 \(X^{-C}\) 网格，用 \(\log(\lfloor Y\rfloor+1/2)\) 表示乘积上限 \(Y\)。取 \(C\) 足够大时，舍入不会越过整数边界。有限循环群上的区间展开给每条比较 \(O(\log X)\) 的 Fourier 系数绝对和，从而精确分离各变量。

令 \(p\) 的倍长尺度为 \(P_0\)，\(r_1\) 的尺度为 \(U\)，将 \(r_2v\) 压成长度 \(O(V)\) 的第二序列。任一乘积地址中，合格的 \(r_2>X^{1/5}\) 只有 \(O(1)\) 枚，所以两序列平方范数分别为 \(O(U)\)、\(O(V)\)。可行箱满足 \(UV\ll X\)。对素数 \(p\) 的非主字符应用乘法大筛和 Cauchy–Schwarz，得到
\[
\frac{\sqrt{(P_0^2+U)(P_0^2+V)\,UV}}{qP_0}
\ll \frac{P_0\sqrt{UV}+UV/\sqrt U}{q}
\ll \frac{X^{9/10}}q .
\]
这里 \(U\ll P_0^2\)，因为 \(r_1<X^{2/5}\)、\(p>X^{1/5}\)。末步用 \(P_0\ll X^{2/5}\)、\(U\gg X^{1/5}\)。移动标签的 \(h\) 只进入单位字符值和素数排除。 [Montgomery–Vaughan 的乘法大筛](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-ii/large-sieve/FB31A4B49C6B5F1DA3050135EE2EF1D5)

对固定 \(q\) 已取绝对值，之后用 \(\sum_{X^{1/5}<q<X^{2/5}}1/q=O(1)\)。倍长分箱、分离成本及 \(\sum_e g(e)\ll\log X\) 均可吸收入 \(X^\varepsilon\)。交换 \(p,q\) 即处理另一个 conductor。结论一致于移动标签和两个实际子单元。乘回 \(2g_\ell/V_h(Z)^2\) 和原有序标签平均，规模为
\[
O_\varepsilon\!\left(
X^{-1/10+\varepsilon}\frac{\log\log X}{\log X}\,C_{B,X}
\right).
\]

剩下的 \(2+2\) 非主项是 \(E_pE_q\)，即两个局部字符都非主的本原 conductor \(pq\)。这里的 \(q\) 字符和不再提供上述倒数权。完整四核净符号及真实 \(0/1\) 异常率仍未决定。

### 真实商窗复验

下面的标准库程序按实际 \(v\) 区间分别计算四项。它保留 \(W=H=7\)、模 \(7^3\) 赋值屏蔽、模 7 条件权和三种原硬截止。最后两列分别为两个非本原项及本原项乘 \(10^{18}\) 后向下取整，以及三个 \(C_{11}\) 乘 \(10^6\) 后向下取整。

Run `python3 replay.py`.

```text
3 5 220 4315119463 4326129427 306 3969/4225 3277581041/4245169298657117442177196800 [891700995, -581049002, 939408283713016644] [1461251, 1461251, 1482415]
7 13 4 4304109499 4339236527 109 -441/128 147/796866096880005288448 [-88221165, -88941163, -3445312499822837674] [1461251, 1366013, 1366013]
```

For distinctness, order r1<r2 using one more logarithmic interval comparison; the conductor p character vanishes if either factor is p, and exclusion of the fixed nuisance q is already in the separated variables. Hence the sieve never counts non-squarefree cores.
