# Laurent rigidity of integral full-grid protected Pell stitching

The result covers all dimensions and denominator degrees on an independent full Pell grid. In the one-variable argument, after clearing fixed denominators, a nonzero remainder value would have a nonzero rational integer norm; this contradicts its tending to zero since the other real embedding is bounded. In several variables, the full independent grid—not merely a Zariski-dense sparse subset—is used to retain all points of a slice. The p=4259 check is not a new 47-row proof; the fixed #213 verifier was run separately and still accepts the original nine protected identities and 47 negative blocks.

原 832-bit \(C\) 保留 **UNKNOWN**。在 H91 的原保护 Pell-250 轨道上，我得到一个**任意参数数目、任意分母次数**的障碍：如果有理拼接在整张独立的 Pell 指数网格上都输出整数 Pell 点，它必定退化成指数的仿射和。对任何额外偏移，若这种拼接给出统一的有理两平方公式，固定其他参数就已经给出原保护轨道上一条一参数仿射子进程的公式。结合 #938，这严格排除了该类拼接为 \(+10\) 提供第十个统一恒等式。没有新增实际正项。 [#213](https://github.com/Samsen879/a303656/pull/213) · [#214](https://github.com/Samsen879/a303656/pull/214) · [#938](https://github.com/Samsen879/a303656/pull/938)

### 整数网格刚性

设 \(K\) 是实二次域，\(\lambda>1\) 是范数一的代数整数单位。若
\[
f\in K(X_1,\ldots,X_d)
\]
在所有 \(X_j=\lambda^{n_j}\)、\(n_j\ge0\) 上均有定义，且其值落在同一个固定分母的 \(\mathcal O_K\) 模中，则 \(f\) 是 Laurent 多项式。

一变量时，从 \(f\) 中减去无穷远处的多项式部分和零点的负幂部分。余项 \(r\) 在零点正则，在无穷远处趋零。因为 \(\lambda^n\) 及其逆都是代数整数，存在固定整数 \(D>0\)，使 \(D r(\lambda^n)\) 是代数整数。它在第一实嵌入下趋零，在第二实嵌入下保持有界，因为第二嵌入把 \(\lambda^n\) 送到 \(\lambda^{-n}\)。其整数范数因而最终为零，故 \(r=0\)。这一段只需要一组无界的 \(n\)。

多变量时，如果某一变量的约分后分母有非零有限极点，就固定其他变量到网格值，同时避开首项、常数项和分子分母结果式的零点。这样的选择存在，因为独立幂网格 Zariski 稠密。一变量切片于是仍有非零有限极点，矛盾。逐变量应用即得结论。

对 Pell 拼接，把输出写成 \(F=y+w\sqrt{250}\)。若每个网格点上 \(y,w\) 都是整数且范数为一，则 \(F\) 和 \(F^{-1}\) 都是 Laurent 多项式。Laurent 环的单位给出
\[
F=c\prod_j X_j^{b_j},\qquad b_j\in\mathbb Z.
\]
现在取 \(\beta=39480499+2496966\sqrt{250}\)，\(\lambda=\beta^M\)。若每个输出都属于 #213 的保护轨道 \(\beta^{R+Mk}\)，比较网格原点得到 \(c=\beta^{R+Mk_0}\)，从而
\[
k=k_0+\sum_j b_jn_j.
\]
若拼接非恒定，选一个 \(b_j>0\)，并把其他参数固定到避开公式分母的网格点，就得到一条真正的一参数保护子进程。统一的两平方公式随之特化。对 \(+10\)，#938 排除了所有这类平移幂映射的有理函数范数公式。这里新增的是把**原本允许有限极点的多参数有理拼接**降到该既有障碍。#214 的低度局部论证无需用于这一步。 [#938 的证明](https://github.com/Samsen879/a303656/pull/938/files) · [#214 的范围](https://github.com/Samsen879/a303656/pull/214)

### 实际保护门与反控

我重跑了 #213 的冻结标准库检查器，得到 `PASS: 9 integer identities +47 coprime negative blocks`。真正的双输入乘法拼接 \(F=\beta^R X_1X_2\) 取 \(k=n_1+n_2\)，所以其所有输出都继承该证书。独立检查 \(e=73\) 时，\(k=0\) 与双输入 \((n_1,n_2)=(1,2)\) 都给出 \(2t+73\equiv4259\cdot4017\bmod4259^2\)。 [冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)

Run the [standalone e=73 replay](verify.py) using `python3 -I -S -B verify.py`.

反控是带真分母的范数一映射 \(F(X)=(X+2)/(2X+1)\)。在网格原点它输出 \(1\)，但在每个实 \(X=\lambda^n>1\) 上有 \(1/2<F<1\)，故 \(2<F+F^{-1}<5/2\)。其迹无法为整数。这个例子区分了有理范数一恒等式、单个整数命中与整张网格上的整数输出。

该定理覆盖独立乘积网格和统一有理公式。稀疏耦合指数集、其他 Pell 模型以及孤立的第十个整数范数仍开放。未写 GitHub。
