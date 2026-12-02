# Fixed d=65, the specified reflection label on the literal common-factor-29 subfamily

This draft records local means on the actual J(r) graph, exact coprime quotient CRT, and one signed estimate for the central diagonal only. It does not bound off-center diagonals or the full Boolean window. Antecedent #2528. The included source checks literal CRT and Fourier phases and verifies that the six original controls have gcd exactly 29.

Run `sha256sum -c SHA256SUMS` then `python3 -I -B check_gcd29_graph.py`.

实际 \(J(r)\) 图像上有一个正密度的带符号局部反控。原两相位都存在两类同步移位，使反射后的两侧模 \(29\) 完成**逐频率相等**，乘积成为实平方。第三类移位的局部平均严格为负。三类都发生在原 \(J(r)\) 上，保留 \(53/77\) 扭转、物理硬 \(q\) 前缀及两个字面端点。所证范围是共享局部因子，指定标签的全模带符号界仍待估计。

### 原图像上的相关

固定保留的物理行 \(j\) 和一类原合格 \(h'\bmod 29M\)，取 \(29\nmid h'\)。记
\[
 Q_i(r)=m_i+V_i r,\qquad
 J(r)=\operatorname{round}\!\left(C_hQ_-(r)/m_-\right),
 \qquad P_h=\frac{m_-}{C_hV_-}\asymp X^{1/4}.
\]
原角频类给出 \(C_h\equiv 2\ell_+\bmod M\)、\(0<C_h<M\)。在该固定 \(h'\) 类上 \(C_h\) 不变。硬前缀只决定是否纳入物理行 \(j\)，同步移位 \(r\) 不改变物理行或端点。

对任意固定 \(a,b\)，平台计数给出
\[
 \#\{T\le r<2T:r=a\bmod A,\ J(r)=b\bmod B\}
 =
 \frac{T}{AB}
 +O\!\left(\frac{T}{P_hB}+\frac{P_h}{A}+1\right).
 \tag{1}
\]
每个完整平台长 \(P_h\)，其中指定 \(r\bmod A\) 的误差至多 \(1\)，区间两端最多截断两个平台。这是实际图像的同余分布，不能用来抽样随 \(r\) 任意变化的异常标签集。

原种子满足 \(N\bmod29^2=116\)、\(U_y\bmod29=19\)，原构造因子 \(J_{\rm seed}\equiv2\bmod29\)。因此 \(29\) 在 \(p=J_{\rm seed}N\) 中恰整除一次。同一结论适用于保留这些同余的原 Pell 子族。由小行列式，
\[
 v_{29}(V_-m_+-V_+m_-)=1,\qquad V_+\equiv -V_-\not\equiv0\bmod29 .
\]
对 \(\lambda=12,-12,1\)，方程 \(Q_+(r)-\lambda Q_-(r)\equiv0\bmod29^2\) 各给出唯一一类 \(r\bmod29^2\)。在该类上两余模都恰含一个 \(29\)，且 \((Q_+/29)/(Q_-/29)\equiv\lambda\bmod29\)。

令 \(a_i=\overline{M(Q_i/29)}\bmod29\)、\(b_i=-4h'a_i\)。实际反射对角线的模 \(29\) 因子为
\[
 K_{29}(a_+n,b_+)\overline{K_{29}(a_-(J(r)-n),b_-)} .
\]
当 \(J(r)\equiv0\bmod29\)、\(\lambda=\pm12\) 时，\(a_-^2=-a_+^2\bmod29\)，故两个完成逐 \(n\) 相等，包括 \(n=0\)。局部乘积就是 \(|K_{29}(a_+n,b_+)|^2\)。除以两侧平方根归一化后，其模 \(29\) 平均为 **\(28/29\)**。当 \(\lambda=1\) 时，在同一 \(J(r)\) 条件下，归一化局部平均为 **\(-1/29\)**。后一值可直接对 \(n\) 正交，剩下 \(29K_{29}(0,-8h'a_+)=-29\)。

由 (1)，三类各有
\[
 \frac{T}{29^3}
 +O_{29}\!\left(TX^{-1/4}+X^{1/4}\right)
\]
个真实移位。在 \(X^{3/4+\delta}\le T\le cX\) 内，各类仍有正比例的移位满足实际硬 Fourier 权的模 \(\gg 1/T\)：在每个平台的 \(r\bmod29^2\) 等差列上，\(\sin^2(\pi r|I|)\) 的平均趋于 \(1/2\)，因为 \(P_h|I|\asymp X^{9/40}\)。这个计数保留扭转相位和原端点权。

因此正类上的全对角线具有精确分解
\[
 D(J(r))=\frac{28}{29}\sum_n R_{r,h'}(n)
       +\sum_n\left(L_{29}(n)-\frac{28}{29}\right)R_{r,h'}(n),
\]
其中 \(R\) 保留其余导子、实际 Poisson 权和所有剩余相位。第一项的系数确实非零。仅靠共享局部符号正交无法删掉它。指定图像上这两个带符号和、窗外项、零频和一般大分母扣项，均继续保留。



在原移动图像上筛出了 \(\gcd(Q_+,Q_-)=29\) 的原生子族。剥去 \(29\) 后，两余模的带符号乘积恰好合成一个 Kloosterman 和。用原 Poisson 权对它再完成，可以在**指定的 \(J(r)\)** 上支付中心对角线，得到 \(X^{-3/10+\varepsilon}\) 的原归一化界。这个结果达到原预算，还没有给出额外幂节省或全宽硬块的结论。

### 互素余模的原生范围

记 \(Q_i=Q_i(r)=m_i+V_i r\)。在上一轮的三个 \(r\bmod29^2\) 类中，继续保留实际 \(J(r)\equiv0\bmod29\)。两侧的 \(29\) 次数都恰为一。其余公素因子只能来自
\[
 \alpha_-Q_+-\alpha_+Q_-=2p/D .
\]
对每个可能出现的素数 \(\ell\ne29\)，排除至多一个 \(r\bmod\ell\) 类。把这个排除代入原 \(J(r)\) 的平台计数，每个原 \(29\)-类留下
\[
 \frac{T}{29^3}\prod_{\ell\in\mathcal P}(1-1/\ell)
 +O_\varepsilon\!\left(X^\varepsilon(TX^{-1/4}+X^{1/4})\right)
\]
个移位。其中 \(\mathcal P\) 是确有共同根的素数集。在 \(X^{3/4+\delta}\le T\le cX\) 内，留下 \(\gg_\varepsilon TX^{-\varepsilon}\) 个。三类的模 \(29\) 归一化局部平均仍分别为 \(28/29,28/29,-1/29\)。

### 指定对角线的带符号完成

令 \(u=Q_+/29,\ v=Q_-/29,\ Q=uv\)，在模 \(Q\) 下置
\[
 A=\overline{29M}(v-u),\qquad B=\overline{29M}u,\qquad
 D_h=-4h'\overline{29M}(v+u).
\]
剥去共享因子后，反射频率 \(n,J(r)-n\) 上的两余模乘积，按 CRT **逐项**等于
\[
 F(n)=K_Q(An+BJ(r),D_h).
\]
这里 Kloosterman 和采用未归一化记号。\(A\) 是单位，且 \((D_h,Q)=(h',Q)\)。因此对原 Poisson 权的乘积 \(\Psi(n)\)，有精确的带符号式
\[
 \sum_n\Psi(n)F(n)=
 \sum_{\substack{t\bmod Q\\(t,Q)=1}}
 \widehat\Psi(-t)\,
 e_Q\!\left(BJ(r)\bar A\,t+D_hA\bar t\right).
 \tag{1}
\]
这一步只使用原 \(J(r)\)，没有对标签取平均。

在两原 Poisson 窗的中心交集，取原硬整数区间 \(\mathcal N\)，长度 \(O(W)\)，其中 \(W=TX^{-1/4}\)。直接展开两侧**原留数权**，\(\Psi\) 是 \(\mathbf1_{\mathcal N}(n)\) 乘一组线性指数，系数绝对和 \(O(W^{-2})\)，指数频率集中在某个中心的 \(O(W^{-1})\) 内。取 \(n_0\in\mathcal N\)，把 \(e_Q(tn_0)\) 并入式 (1) 的线性相位。对剩余 Fourier 权，几何和给出主带宽 \(Q/W\) 上的幅度和总变差均为 \(O(W^{-1})\)。在离主带 \(2^kQ/W\) 的二进带上，幅度为 \(O(2^{-k}/W)\)，总变差仍为 \(O(W^{-1})\)。

逐带对式 (1) 作带线性相位的余数完成，得到
\[
 \left|\sum_n\Psi(n)F(n)\right|
 \ll_\varepsilon X^\varepsilon\frac{\sqrt Q}{W}\sqrt{(h',Q)}
 \asymp_\varepsilon X^{1/2+\varepsilon}\sqrt{(h',Q)}.
\]
共享 \(29\) 因子的非零 Fourier 模式只平移 \(\Psi\) 的频带，同一证明适用。因此这个界支付整个中心对角线的共享因子，包括两正类和负类。

按原非零 \(h'\) 求和，gcd 成本为 \(O_\varepsilon(KX^\varepsilon)\)。乘实际硬边的 Fourier 权、\(53/77\) 扭转、原双端点乘积及 \(X^{-1}\) 角向归一化，这个指定对角线在该移位块上贡献
\[
 O_\varepsilon\!\left(X^{-3/10+\varepsilon}
             \sum_{q_j\le u\ {\rm retained}}\omega_j^2\right).
\]
物理行和任意硬 \(q\) 上边 \(u\) 都保留原值，独立端点原子仍按原归属。

