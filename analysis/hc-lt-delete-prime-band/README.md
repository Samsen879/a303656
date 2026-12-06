**首尾段 \(Y<p\le2Y\) 的单素数能量一致为 \(O(1/\log Y)\)。** 这对真正的全精度前缀后验成立，甚至无需前缀质量下界。更强的是，整个首尾段可从相对方差检验中删除，连同它与后续素数的混合导子一起计账。用 3/5 的共同乘法阶，还能对一类共享低阶素数给出幂节省。 [#1085 的原生阶数框架](https://github.com/Samsen879/a303656/pull/1085)

### 首尾段及其混合导子

固定 \(10\) 或 \(14\bmod24\) 切片及 \(p\le Y\) 的真实目标前缀。设其正质量为 \(m\)，归一化共享指数后验为 \(\mu\)。记 \(C_\mu(p)=\mathbb P_{\mu\otimes\mu}(\lambda\equiv\lambda'\bmod p)\)。单素数的精确能量是
\[
E_p(\mu)=\frac{C_\mu(p)}p-\frac1{p^2}\le\frac1p.
\]
故对所有正质量前缀一致有
\[
\sum_{\substack{Y<p\le2Y\\p\equiv3(4)}}E_p(\mu)\ll\frac1{\log Y}.
\]
这已经支付了 (4) 的首尾段单素数部分，包括其中所有共享低阶行。

设 \(B\) 是该段的惯性素数，\(A\) 是任意其余尾行。令 \(G\) 为读取 \(A\cup B\) 后的相对轮廓，\(H\) 为仅读取 \(A\) 的相对轮廓，两者都除以同一个 \(m\)。定义
\[
D_B=\prod_{p\in B}(1+1/p-1/p^2)-1.
\]
对已读 \(A\) 的每个正质量目标后验，有
\[
\mathbb E_B\!\left[(G/H-1)^2\mid A\right]\le D_B,
\qquad
\|G-H\|_2^2\le D_B\|H\|_2^2 .
\tag{1}
\]
固定 \(A\) 后，用它的真实权更新同一对指数。每个 \(B\) 行的目标二点积分是 \(1+\mathbf1_{p\mid\lambda-\lambda'}/p-1/p^2\)，至多为 \(1+1/p-1/p^2\)。乘积来自目标的 CRT，标签仍然共享指数。条件均值为 \(1\)，减去其平方即得第一式，乘回 \(H^2\) 再积分即得第二式。若 \(H=0\)，非负性给出 \(G=0\) 几乎处处。对无限 \(A\)，有限投影取 \(L^2\) 极限即可。

所以所有**接触 \(B\)** 的导子能量总和至多 \(D_B(1+\operatorname{Var}H)\)，其中 \(D_B=O(1/\log Y)\)。由投影正交，证明 \(\operatorname{Var}G=o(1)\) 等价于证明删除该段后的 \(\operatorname{Var}H=o(1)\)。这个删除也适用于 \(Y<p\le Y^{1+\eta_Y}\)，只要 \(\eta_Y\to0\)。按二进段用 Chebyshev 素数计数界即可得 \(D_B=O(\eta_Y+1/\log Y)\)。

### 共同小阶的幂节省

令
\[
a_p=\operatorname{ord}_p(3),\qquad b_p=\operatorname{ord}_p(5),\qquad
h_p=\operatorname{lcm}(a_p,b_p).
\]
对 \(T\ge2\)，有初等计数
\[
\#\{Y<p\le2Y:h_p\le T\}\ll \frac{T^{3/2}}{\log Y}.
\tag{2}
\]
取 \(D=\lceil\sqrt T\rceil\)。当 \(h_p\le T\)，\((D+1)^2\) 个 \(3^i5^j\) 地址落在容量至多 \(T\) 的共同乘法子群内，故有两个不同地址相撞。约去公因子后，\(p\) 整除某个非零整数
\[
3^{u_+}5^{v_+}-3^{u_-}5^{v_-},
\qquad 0<\max(|u|,|v|)\le D.
\]
这些差全非零，因为 \(3,5\) 乘法独立。候选有 \(O(D^2)\) 个，每个差的绝对值的对数为 \(O(D)\)。所有命中素数的乘积整除这些非零差的乘积，得 (2)。

于是任意固定 \(0<\delta<2/3\) 都给出一致上界
\[
\sum_{\substack{Y<p\le2Y,\ p\equiv3(4)\\h_p\le Y^{2/3-\delta}}}
E_p(\mu)\ll \frac{Y^{-3\delta/2}}{\log Y}.
\]
特别地，若两阶均不超过 \(Y^\theta\)，且 \(\gcd(a_p,b_p)\ge Y^{2\theta-2/3+\delta}\)，该行落入上述幂节省区。这里计数针对实际的 3/5 共同子群，能量上界保留任意真实前缀权。

### 内联复验

下面用两切片的真实有限首矩权 \(\beta_8\beta_3\beta_{49}\)，取 \(Y=10\)，删去首尾段 \(B=\{11,19\}\)，保留后续行 \(31\)。代码逐目标验证 (1)，且被删除的混合预算严格为正。末行验证共同小阶的原生例 \(p=2851\)，它在 \(Y=2800,\delta=1/200\) 的幂节省区内。


Run `python3 -I -S -B replay.py` for exact conditional moments, mixed-band controls, and the native common-order prime example.
