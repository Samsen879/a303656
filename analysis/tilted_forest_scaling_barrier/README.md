**固定前缀的星形下界不能沿增长截点给出固定的渐近节省。** 更一般地，只要组内仍按剩余阶数坐标分离，每条森林边的修正至多等于两组缺额的乘积，那么即使允许任意森林、选根和分组随目标变化，下界画像也会在几乎所有实际目标上变成零。这一结论对任意 \(Y(X)\to\infty\) 成立，无须假设完整截点模数小于 \(X\)。

### 森林证书的必要条件

固定实际目标和核心指数相位。令 \(e_p=\alpha_p\mathbb E_B I_p\) 为原前缀概率律下的抽薄命中率，令
\[
d_i=1-\prod_{p\in B_i}(1-e_p)
\]
为第 \(i\) 个独立组的缺额。设 \(S=\sum_i d_i\)，未分组行的逐行扣减为 \(U=\sum_{\rm ungrouped}e_p\)。所讨论的证书在截零前形如
\[
R=1-S-U+\sum_{ij\in F}c_{ij},\qquad 0\le c_{ij}\le d_i d_j .
\]
星形方法取独立子集作为边见证，正好满足这项乘积上限。有理向外取整只会降低该证书。

取 \(m=\max_i d_i\)，将含最大缺额的树以该顶点为根，其他树任意选根。每条边的修正至多为 \(m\) 乘其子顶点的缺额，因此 \(\sum c_{ij}\le m(S-m)\)。于是
\[
R\le (1-m)(1+m-S-U).
\]
每组有限且 \(e_p\le p/(p+1)<1\)，所以 \(R>0\) 必须有 **\(S+U<2\)**。这个常数对于一般森林乘积模型不可再统一降低：两个缺额都为 \(1-\varepsilon\) 的顶点，以乘积作为边修正，仍有 \(R=\varepsilon^2>0\)。[前缀加权证书固定版本](https://github.com/Samsen879/a303656/tree/eb941c72895855744f696b31787eb18c389655f7/analysis/weighted_tail_overlap1913)

### 一个原生的正密度障碍

取素数族
\[
\mathcal P=\{p>71:p\equiv7\pmod{12},\quad 3^{(p-1)/3}\not\equiv1\pmod p\}.
\]
它们都是惯性素数，且 \(3\mid\operatorname{ord}_p(3^{16})\)。原核心的 3 轴周期是 16，前缀中心分量的该轴剩余周期是 315。因此这些行共同读取 \(u\bmod3\)，在前缀加权的坐标表中都接触中心分量。同一个按坐标分离的组至多容纳其中一行。分组中的该行满足 \(e_p\le d_i\)，未分组的该行则计入 \(U\)。故每个正证书相位都必须满足
\[
\sum_{\substack{p\in\mathcal P\\p\le Y}}e_p<2.
\]

\(\mathcal P\) 的素数密度恰为 \(1/6\)。\(x^3-3\) 的分裂域有 Galois 群 \(S_3\)，唯一的二次子域是 \(\mathbb Q(\sqrt{-3})\)，故与 \(\mathbb Q(i)\) 的交为 \(\mathbb Q\)。所求素数对应 \(S_3\) 的两个三循环和 \(\mathbb Q(i)\) 的非平凡元素，在合成域的 12 个元素中占 2 个。固定域的无条件 Chebotarev 素数定理与分部求和给出
\[
\mu(T)=\sum_{\substack{p\in\mathcal P\\p\le T}}\frac1{p+1}
=\tfrac16\log\log T+O(1).
\]
[Chebotarev 素数定理，Lagarias–Odlyzko 式 (1.1) 与定理 1.3](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=2)

### 转到实际整数窗口

给定前缀目标余类和核心相位，\(e_p\) 只依赖新目标的 \(n\bmod p\)。在均匀 CRT 目标下，这些变量独立，均值为 \(1/(p+1)\)。这里的独立性来自**目标坐标**，共同指数的标签仍保持相关。因为 \(0\le e_p\le1\)，指数函数的弦界给出
\[
\Pr\!\left(\sum_{\substack{p\in\mathcal P\\p\le T}}e_p<2\right)
\le \left(\frac{\mathrm e\,\mu(T)}2\right)^2 e^{-\mu(T)}
\quad\text{当 }\mu(T)>2.
\]

对实际切片 \(X<n\le2X,\ n\equiv r\bmod216\)，只需检查这个必要条件的**短前缀**。取
\[
T=\min\!\left(Y(X),\left\lfloor\frac{\log X}{4\log\log X}\right\rfloor\right).
\]
该条件只读取固定前缀模数和 \(p\le T\) 的障碍行。其联合模数至多为 \(q_{71}T^T\le q_{71}X^{1/4}\)，所以实际切片与该小模数均匀分布的总变差为 \(O(X^{-3/4})\)。对 36 个压缩核心相位取并集，即得对每个固定 \(r\)
\[
\frac{\#\{X<n\le2X:n\equiv r\bmod216,\ L_{Y(X)}(n)>0\}}{N_{X,r}}
\ll
\frac{(\log\log T)^2}{(\log T)^{1/6}}+X^{-3/4}
\longrightarrow0 .
\]
即使分组根据实际目标自适应选择，正值仍必须通过同一个短素数条件。因而任何正阈值的直接窗口界，其低画像比例项已趋于 1，即使实际平方误差能精确算出。[#374 的实际切片总变差公式](https://github.com/Samsen879/a303656/blob/a0247aca327a327150169d6fefac1d7e8fad4c0a/analysis/.r12_finite_x_transfer/TRANSFER.md)

障碍针对**固定前缀、保留这项共享模 3 坐标、森林边修正受缺额乘积上限约束**的工具。进一步冻结该指数坐标，或使用能够超过缺额乘积的真实重叠下界，会改变证明的前提。结论不限制真实高斯画像的正值，也不判断孙猜想。


### Replay

Run `python forest_scaling.py`. The finite arithmetic control checks 630 members of the broad obstruction family, 320 eligible at the previous sharing budget, and the literal target/phase. The unbounded-cutoff claim is a theorem about this certificate class, not about vanishing of the true profile.
