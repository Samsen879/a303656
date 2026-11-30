# An unconditional coarse D-projection saving for the native f=11 signed square

Depends on #932. Covers its unweighted outer D counting measure and gcd(D,w)=1. Coarse block means, not the centered square, are controlled. The original Vaughan weights and real prime signs are retained in each single-side sum. Run `node verify.js` for two exact opposite-sign controls.

**在 #932 的实际 \(D\) 平均中，\(f=11,\ (D,w)=1\) 分支的单侧带符号和有无条件消去。** 结论对每段实际 \(D\) 子区间一致，因而也支付了该单侧和在粗 \(D\) 分块上的投影平方。原 Vaughan 权和真实伴随素数都保留。分块内的中心化平方仍需估计。 [#932 的内部平方和](https://github.com/Samsen879/a303656/pull/932/files) [#914 的硬带内窗](https://github.com/Samsen879/a303656/pull/914/files)

### 先固定 \(e\) 与读素数，再数 \(D\)

固定原生标签和 \(q,a,g\)，沿用 \(K=(De+w)/c\)、\(J=E/c\)。记 \(S_f(D)\) 为 #932 中 \(\delta=(D,w)=1\) 的单侧签名和，在 \(f\nmid K\) 或 \((D,w)>1\) 时相应项置零。每个命中仍使用 \(B(e)\chi_4(\ell)/r\)，其中 \(\ell\mid K\)，\((\ell,r)\) 是通过原门的两枚真素数。这里的 \(D\) 平均是 #905 式 (2) 的计数测度。

设 \(P\) 为读素数上界，\(f\) 小于所有读素数。对 \(D\) 盒中任意实际整数子区间 \(I\)、任意固定 \(A,\varepsilon>0\)，有
\[
\boxed{\quad
\left|\sum_{D\in I}S_f(D)\right|
\ll_{A,\varepsilon}|I|(1+J/f)(\log X)^{-A}+EPX^\varepsilon .
\quad}
\tag{1}
\]

证明如下。

- 固定 \(e\)。原目标窗和硬带在 \(D\) 上给出实际区间。按固定低模 \(W\) 的乘积类分支，\(f\mid K\) 与低模门可写成 \(De+w\) 的线性同余，模数整除 \(c\,\operatorname{lcm}(W,f)\)。再以 Möbius 反演保留 \((D,cw)=1\)。每个非空分支是一个整数进程。由于 \(e<\ell\)，且原门排除了 \(\ell\mid cwW\)，加上 \(\ell\mid K\) 恰将密度乘以 \(1/\ell\)。每个进程按原端点计数，误差为 \(O(1)\)。累加这些误差，以 \(B(e)\le\log e\) 支付其大小，得到 \(EPX^\varepsilon\)。
- 密度项仍含两枚真素数，其权为 \(\chi_4(\ell)/(\ell r)\)。固定低模下，余类对 \((u,v)\mapsto(-u,-v)\) 保持乘积类，却翻转 \(\chi_4(u)\)。对两条素数轴先后用固定模素数定理和分部求和，主项相消。实际移动乘积端点除以 \(\ell\) 后只给有限个单调段，总变差有界，故误差可取任意对数幂。排除 \(cwW\) 的素因子只删去 \(O(1)\) 枚原尺度素数，也可支付。 [#894 的固定模带符号素数输入](https://github.com/Samsen879/a303656/pull/894/files)
- 对 \(e\) 求和时，密度总量无需乘 \(\tau(c)\)。按真实 \(D\) 余类反数，若 \((D,cw)=1\) 且 \(cf\mid De+w\)，则自动有 \((D,f)=1\)。所以每个这样的 \(D\bmod cf\) 只读一个 \(e\bmod cf\)。在原 \(e\) 窗中至多有 \(O(1+J/f)\) 次。再施加固定低模门只能减少密度。这给出 (1) 的首项。

### 真正支付的平方分量

在 #914 的指数盒，\(cP/H\ll X^{-.085}\)。对 \(f=11\)，把真实 \(D\) 区间分成至多 \(X^{.075}\) 个近等长的连续块。令 \(P_{\mathcal I}\) 按各块实际整数数目取均值。由 (1)，每块均值为 \(O_A(J(\log X)^{-A})\)，因此
\[
\sum_D|P_{\mathcal I}S_{11}(D)|^2
\ll_A HJ^2(\log X)^{-A}.
\]
这个结论保留了真实单侧权。余下的明确输入是
\[
\sum_D|S_{11}(D)-P_{\mathcal I}S_{11}(D)|^2
\]
的节省。正交分解说明它恰是当前未支付的平方分量。式 (1) 也不覆盖在 \(D\) 外层重新乘入任意 \(A_g(D)\) 的版本。 [#905 的 \(D\) 平均](https://github.com/Samsen879/a303656/pull/905/files)

### 内联原生复验

两行使用同一个 \(w=4075500\) 和 \(f=11\)，保留正负两号。第一行来自 #932 的 \(v=11\) 非对角地址。第二行给出新的负号原生单侧命中。复验同时检查加入 \(\ell\mid K\) 后，低模 \(D\) 进程的步长确实乘以 \(\ell\)。

