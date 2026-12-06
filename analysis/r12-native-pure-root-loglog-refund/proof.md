**#639 的负主项在原模数内部没有被混合根补回；跨模数扩展则有同量级补偿。** 对同一个实际窗口，加入一个固定好素数 \(\ell\) 的扩展模数，退回原负主项绝对值的 \(2/\ell\)。进一步取所有不超过 \(\sqrt{\log X}\) 的好惯性素数作平方自由扩展，可把这族**完整根分配**的余项从 \(-\Theta(X/\log X)\) 降到 \(-\Theta(X/(\log X\log\log X))\)。这个结论使用原 Selberg 权，并保留扩展模数的真实命中数。 [#639 的原生族](https://github.com/Samsen879/a303656/pull/639/files) · [#568 的固定素数退款基线](https://github.com/Samsen879/a303656/pull/568/files)

### 精确结论

固定 #639 的偶数 \(K\ge4\)、窄指数区间和核心族 \(\mathcal M_X\)。每个 \(m\in\mathcal M_X\) 由 \(K\) 个互异的好素数 \(7\bmod12\) 构成，\(X<m\le2X\)。保留
\[
s=152,\quad t=78152,\quad J=432,\quad B=220,\quad I=(X,2X],
\qquad Z=X^{1/2+1/(2K)}.
\]
令 \(N_B\) 为实际单元目标数，\(B_X=N_B\sum_{m\in\mathcal M_X}W_h(m)/m\)。#639 的正权证明给出 \(B_X\asymp X/\log X\)。

令 \(E_Y\) 为所有不超过 \(Y\) 的好惯性筛素数的乘积。对每个 \(c\mid E_Y\) 和 \(m\in\mathcal M_X\)，把模数 \(cm\) 的**全部**根分配计入一次。定义
\[
R_Y=\sum_{m,c,\sigma} W_h(cm)
       \left(C_{cm,\sigma}-\frac{N_B}{cm}\right),
\]
其中 \(C_{cm,\sigma}\) 始终在上述同一窗口计数。对任意固定 \(0<\beta<1\)，一致地对 \(2\le Y\le(\log X)^\beta\)，有某个固定 \(\delta>0\) 使
\[
\boxed{
R_Y=-2B_X\prod_{\ell\mid E_Y}\left(1-\frac2\ell\right)
+O\!\left(\frac{X(1+\log Y)^4}{(\log X)^2}+X^{1-\delta}\right).
}
\]
只取 \(c=1\) 时，余项是 \(-2B_X+O(X^{1-\delta})\)。只加入 \(c=\ell\) 时，该扩展本身贡献 \(+4B_X/\ell+o(X/\log X)\)。取 \(Y=\sqrt{\log X}\)，乘积为 \(\asymp1/\log\log X\)，显示的误差更小。

### 为什么补偿发生在扩展模数

**原模数内的混合根。** 固定核心的根分配。两侧都非空时，使用 #628 的两轴估计或 #634 的单素数估计。这里需要核对一个尺度差异：这两份结果的陈述使用完整模数 \(\asymp X\)，而现在 \(cm\) 可达 \(X^{1+o(1)}\)。所需的内层证明仍适用。核心尺度仍由 \(m\asymp X\) 决定，\(c\le E_Y\le\exp(O(Y))=X^{o(1)}\)，扩大的低模和乘法特征只支付 \(X^{o(1)}\)。真实取整端点中的变化项为 \((e-s_0)/(Jcm)\)，故相对分箱时的漂移至多与 \(c=1\) 时相同。保留 \(Z=X^\theta\) 的原区间掩码和原分部求和；每个内层箱用核心尺寸 \(O(X/Q)\)，无需假设 \(O(X/(cQ))\)。对固定外层素数作倒数求和后，再加总 \(X^{o(1)}\) 个辅因子及其根分配，所有混合核心合计为 \(O(X^{1-\delta})\)。 [#628 双侧核心](https://github.com/Samsen879/a303656/pull/628/files) · [#634 单素数核心](https://github.com/Samsen879/a303656/pull/634/files)

**纯根核心。** 全部核心素数分给 \(n-s\) 时，实际命中需要 \(4m\mid n-s\)，在该窗口不可能；全分给 \(n-t\) 同理。辅因子分到哪一侧都不改变这个结论。因此每个 \(cm\) 的这部分恰为
\[
-\frac{2N_B\,2^{\omega(c)}}{cm}W_h(cm).
\]
这也给出所要求的反证：把原模数的一切混合根都留在配对池里，仍无法补偿同一模数族的纯根主项。

**原权重的定量扩展。** 对固定标签和筛支持，记 \(g(p)=2/(p-2)\)，令 \(f(n)=n g(n)\)，其中 \(g\) 平方自由乘法延拓并在禁用素数处取零。固定模 Mertens 公式给出 \(\sum_{n\le x} f(n)/n\ll\log(2x)\)。又由平方自由分解和 Chebyshev 界，
\[
\sum_{n\le x}f(n)\log n
 \le\sum_{v\le x}f(v)\sum_{p\le x/v} f(p)\log p
 \ll x\log(2x).
\]
对 \(n>\sqrt x\) 除以 \(\tfrac12\log x\)，其余项用调和和界，得到 \(\sum_{n\le x}f(n)\ll x\)。因此
\[
V_h(y)-V_h(y/u)\ll 1+\log u\qquad(y\ge1,\ u\ge1).
\]
这是把固定退款素数集合改成移动集合所需的定量输入。 [固定模 Mertens 公式](https://doi.org/10.1016/j.jnt.2006.12.015)

现在 \(d\mid m,\ u\mid c\)。按素因子是否属于 \(u\) 拆开正和 \(V_{h,d}(y)\)，得
\[
0\le V_{h,d}(y)-\prod_{\ell\mid u}(1+g(\ell))V_{h,du}(y/u)
\le V_h(y)-V_h(y/u).
\]
右界成立是因为左侧缺失项的**完整除子**都在 \((y/u,y]\)。取 \(y=Z/d\)，用 \(V_h(Z)\gg\log X\)，并在截止外继续令 \(\lambda=0\)，得到
\[
\lambda_{du}=\mu(u)\lambda_d+
 O_K\!\left(\frac{1+\log u}{\log X}\right).
\]
遍历 \([d,e]=m\) 和辅因子在左右权重中的放置方式。每个辅素数的三个主项符号相加为 \(-1-1+1=-1\)，故
\[
W_h(cm)=\mu(c)W_h(m)+
 O_K\!\left(3^{\omega(c)}\frac{1+\log c}{\log X}\right).
\]
这一步保留硬截止；它是带误差的比较式。将它代入纯根项，主项按 \(c\) 求和给出 \(\prod_{\ell\mid E_Y}(1-2/\ell)\)。误差用
\[
\sum_{c\mid E_Y}\frac{6^{\omega(c)}(1+\log c)}c
=\prod_{\ell\mid E_Y}(1+6/\ell)
 \left(1+\sum_{\ell\mid E_Y}\frac{6\log\ell}{\ell+6}\right)
\ll(1+\log Y)^4.
\]
最后使用 \(\sum_{m\in\mathcal M_X}1/m\ll1/\log X\)。核心素数均远大于 \(Y\)，所以这些扩展模数有唯一的核心和辅因子分解。

### 同窗精确复验

下面沿用 #639 的有限窗口和完整好素数权重。乘上 \(11\) 后，纯根贡献确实变正，原混合命中 \(470236\) 也恰好通过一个扩展根；这两笔必须分别记账。有限权重 \(W_h(11m)\) 与 \(-W_h(m)\) 不相等。乘上 \(23\) 后则越过 \(Z^2\)，全部权重为零。

Run `python replay.py` for the finite exact-weight countercontrols.
