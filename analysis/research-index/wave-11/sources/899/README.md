在高轴两个 Vaughan 因子都至少为 \(X^{8/25}\) 的区域，上一轮的完整导子大筛无法给出节省。这里也不能直接删掉大导子：**对一个真实的 Type II 商点，在足够短的原物理窗口内，两种换序的大本原导子都承担了该点几乎全部的有符号质量。** 下面给出精确投影恒等式和一个 \(a=13\) 的可复验原生例子。

### 两种换序的尺度障碍

记高轴整数为 \(P=de\)，高轴布尔商为 \(m\)，低轴商为 \(a\ell r\)，并写 \(K=\ell r\)。原关系是
\[
qaK=mde+h.
\]
冻结 \(d\) 或 \(e\) 后，低轴素数积分别读模 \(md\) 或 \(me\)。排除 \(q\mid h\) 的原余量共根例外后，即使先除掉模数与 \(qa\) 的共同因子，所除部分也至多为 \(a\le X^{1/15}\)。

在 \(d,e\ge X^{8/25}\) 的区域，实际高轴窗口给 \(m\gg X^{3/10}\)，而两条低素数物理尺度 \(U,V\) 满足 \(UV\ll X/(qa)\le X^{9/10}\)。因此两种换序的约化模数都满足
\[
\frac{C}{\sqrt{UV}}
\gg X^{\,3/10+8/25-1/15-9/20}
=X^{31/300}.
\]
这个区域与原高带 \(X^{2/3}<de\le X^{7/10}\) 有正体积交集。上一轮完整导子大筛的上界中有 \(C/\sqrt{UV}\) 项，所以把它直接用于这些导子，不能得到 \(o(1)\)。这不排除利用模数分解或选中余类作进一步抵消。 [Bombieri 的乘法大筛](https://doi.org/10.1112/S0025579300005313)

### 大导子在实际商点上确有贡献

取互异素数 \(m,d\)，令 \(N=md\)，固定 \(q,a,h\) 和原低模门。把真实低素数对的有符号乘积序列记为 \(F(K)\)，符号为 \(\chi_4(\ell)\)。只取原物理窗口内一个长度小于 \(\min(m,d)\) 的乘积区间，并保持 \(\ell<r\)。素数分解唯一，且其中的乘积在模 \(m,d,N\) 下分别无重复。

令 \(S=\sum_K F(K)\)。对区间内一个真实命中 \(K_0\equiv h\overline{qa}\bmod N\)，精确的本原投影是
\[
\frac1{\varphi(N)}
 \sum_{\chi\bmod N}^{*}\overline{\chi(K_0)}
 \sum_K F(K)\chi(K)
=
F(K_0)\left(1-\frac1{m-1}-\frac1{d-1}\right)
+\frac{S}{\varphi(N)}.
\]
这是用完整字符正交减去模 \(m\) 和模 \(d\) 的诱导部分，再加回主字符。同样的计算给出本原谱能量
\[
\sum_{\chi\bmod N}^{*}\left|\sum_KF(K)\chi(K)\right|^2
=
\big(\varphi(N)-(m-1)-(d-1)\big)\sum_K|F(K)|^2+|S|^2.
\]
所以这个现象既发生在原方程选中的余类，也发生在该短区间的能量上。若改为冻结 \(e\)，两式把 \(d\) 换成 \(e\) 即可。

### 原生复验

以下数据保留原标签块、空掩码、硬带及 \(g=1\)。两个大低轴因子是真惯性素数，\(P=de\) 是 Vaughan 展开中的实际整数高轴地址。它在该分支上的第二型权为 \(\mu(d)\Lambda(e)=-\log e\)。


Run `python -I -S check.py`. The exact finite native example shows near-full primitive mass in the specified short interval for either freezing; it does not preclude cancellation across different moduli or over the original full window.
