# Delete the largest-inert sector of the actual long-divisor remainder

**剩余长项中，目标余量含惰性素因子 \(\ell>m/K_X\) 的整块可以删去。** 这里 \(K_X=\sqrt X(\log X)^B/9\) 是上一轮留下的互补除子上限。若 \(\ell\ge K_X\)，该行严格为零。夹在两条门之间的 \(\ell\) 虽然可以有非零贡献，但在真实素数窗上取绝对值后仍为 \(o(1)\)。

### 定理

保留原模 \(216/7\) 目标单元、完整原生标签、真商 \(b(A)=1\) 和内部正区的原指数门。写 \(L=\log X\)，在一条配对上令
\[
n=s+9Aqp,\qquad m=(n-t)/9=Aqp+h,\qquad h=(s-t)/9,
\]
并记剩余互补长和
\[
R_K(m)=
\sum_{\substack{e\mid m,\ e<K_X\\m/e\in\mathcal D}}\chi_4(e).
\]
这里 \(K_X<m/X^{6/25}\) 对充分大的 \(X\) 一致成立，所以原长项的另一道门自动满足。对每个固定 \(B>0\)，在原配对和中，有
\[
\boxed{\displaystyle
\frac{1}{\sqrt2\,L N_X}
\sum_{\rm 原配对}\frac{2\log q}{L}
  |R_K(m)|\,
  \mathbf1_{\{\exists\,\ell\equiv3(4)\ {\rm prime}:\ \ell\mid m,\ \ell>m/K_X\}}
\ll_B \frac{(\log L)^4}{\sqrt L}+o(1).}
\]
这是对原加权配对的绝对界。它不需要再把真商的惯性平方部分固定在有限范围。

### 配对与实际素数窗

先删除 \(\ell>m/K_X\)、\(\ell^2\mid m\) 的行。因为 \(m\asymp X\)，有 \(\ell\gg_B\sqrt X/L^B\)。每条目标标签上，这些平方倍数合计 \(O_B(\sqrt X L^B)\) 个。用 \(|R_K(m)|\le\tau(m)\ll_\varepsilon X^\varepsilon\)，即使保留全部标签重数，归一化后也为 \(o(1)\)。

在其余行上选最大的合格惰性素数 \(\ell\)，写 \(m=\ell m'\)，则 \(\ell\nmid m'\) 且 \(m'<K_X\)。不含 \(\ell\) 的互补除子已经全部进入窗内，其和为零，因为 \(m\equiv1\bmod4\)、\(\ell\equiv3\bmod4\)，所以 \(m'\) 的惰性素因子赋值总和为奇数。含 \(\ell\) 的互补除子写成 \(e=\ell c\)，得到精确式
\[
\boxed{\displaystyle
R_K(m)=-
\sum_{\substack{c\mid m',\ c<K_X/\ell\\ m'/c\in\mathcal D}}\chi_4(c).
}
\]
\(\ell\ge K_X\) 时右侧为空。其余只有 \(\sqrt X/L^B\ll_B \ell<K_X\) 和 \(c\ll_B L^{2B}\)。

对这个窄带取绝对值，固定真实 \(A,q,\ell,c\)。令 \(g=(A,c)\)。因 \(q\) 为正幂尺度、\(c\) 为对数尺度，\(q\nmid c\)。又因 \(Aq\ll X^{.499}\)，充分大的 \(X\) 下 \(\ell\nmid Aq\)。条件 \(\ell c\mid Aqp+h\) 因而给出空集或模 \(\ell c/g\) 的一个地址。若地址非约化，窗中没有素数，因为 \(p>\ell c/g\)。原素数窗的尺度为 \(X/(Aq)\gg X^{.501}\)，而 \(\ell c/g\le K_X\)，所以 Brun–Titchmarsh 的分母对数统一 \(\gg L\)。实际窗内的上界为
\[
\ll \frac{X}{Aq\,L\,\varphi(\ell c/g)}.
\]
这里仅为取上界才放宽商 \(m'/c\in\mathcal D\) 的条件。[Montgomery–Vaughan，Brun–Titchmarsh 区间界](https://doi.org/10.1112/S0025579300004708)

最后，\(\varphi(\ell c/g)^{-1}\ll g/(\ell\varphi(c))\)。对真范数商使用
\[
\sum_{\substack{A\le2X\\d\mid A}}\frac{b(A)}A
\ll\frac{\sqrt L}{d}.
\]
证明是把 \(d\) 的惰性奇赋值向上补成偶数，再除去这个强制因子。因此展开 \((A,c)=\sum_{d\mid(A,c)}\varphi(d)\) 后，商平均至多 \(O(\sqrt L\,\tau(c))\)。小 \(c\) 的预算为 \(\sum_{c\ll_B L^{2B}}\tau(c)/\varphi(c)\ll_B(\log L)^3\)，而窄带 \(\ell\) 的倒数素数和为 \(O_B(\log L/L)\)。带原对数权的 \(q\) 调和和有界。合并，再按实际目标数和标签归一化，即得定理。

因此可以把还需处理的余项严格限制在
\[
P^+_{\rm inert}(m)\le m/K_X,
\qquad
\text{\(m\) 的分裂素数部分}<K_X .
\]
第二道条件来自每个允许的 \(e\) 都必须含有整个分裂素数部分。这给出了剩余算术支持，尚未判定其带符号平均或布尔混合矩。

### 同一原生进程复验

以下取 \(X=2^{48}\)、有限截断 \(K=2^{26}\)，直接核对窄带非零与大素因子整行归零。两行的正区标签、商、伴随素数及模 \(168\) 地址一致。

Replay with `python3 -I -B verify.py`.

输出为 `480592990800659 10585139 -1` 和 `480626862598955 223203437 0`。全程只读。
