# Power-saving cancellation of true balanced split roots

**平衡区间的两种混合根都能取得幂次消去。** 把较大的素数 \(p\) 当作模数，用 Fouvry–Michel 控制较小素数 \(q\) 的倒数。原生差值 \(h\) 只进入一个非零 Fourier 系数，因此估计对每个实际标签对一致。真实窗口的两个端点及原最优 Selberg 系数都可以保留。

## 定理

固定 \(0<c_1<c_2\)，以及
\[
 \frac12\le\gamma<\frac7{13},\qquad
 \gamma<\theta<2(1-\gamma),\qquad Z=X^\theta.
\]
取不同的原生标签 \(s=3^c+5^d,\ t=3^{c'}+5^{d'}\le2X\)，指数均为奇数，且 \(s\equiv t\bmod16\)。设 \(h=(t-s)/4\)。固定筛阈值 \(W\) 和低模数 \(432\mid J\) 和实际单元 \(B\bmod J\)，其中 \(B\equiv4\bmod216,\ B-t\equiv4\bmod16\)。在任意 \(I=(x_-,x_+]\subseteq(X,2X]\) 上，记 \(N_B=\#\{n\in I:n\equiv B\bmod J\}\)。

对素数
\[
 q<p\ll X^\gamma,\qquad c_1X<pq\le c_2X,\qquad
 p\equiv q\equiv7\bmod12,\qquad p\nmid h,\ q\nmid h,
\]
按较大的 \(p\) 枚举。每个 \(p\) 的 \(q\) 区间还可以任意裁剪一次。令 \(C_B(p,q)\) 数该单元中满足 \(p\mid n-s,\ q\mid n-t\) 的实际整数。也可以固定惯性素数 \(r>W\)、\(r\nmid Jh\)，并指定它跟 \(s\) 或跟 \(t\)。有附加 \(r\) 时令 \(a=r\)，否则令 \(a=1\)。

记 \(\Delta=(7-13\gamma)/32>0\)。对每个标签对、单元和窗口，一致有
\[
 \sum_{p,q} W_h(apq)
       \left(C_B(p,q)-\frac{N_B}{apq}\right)
 \ll X^{1-\Delta/8}.
 \tag{1}
\]
\(W_h\) 是下文的原最优 Selberg 平方系数。取 \(W_h=1\) 也成立。交换 \(s,t\) 给出另一种混合根的同一结论。特别地，在真正平衡的 \(p,q\asymp X^{1/2}\) 区间，取 \(\gamma=1/2\) 可用 \(X^{1-1/512}\)。这在自身的 \(X/(\log X)^2\) 主项尺度上也是消去。按原指数对重数求和后，误差为 \(O(X^{1-\Delta/8}M_X^2)\)，其中 \(M_X=(\log X)^2/(\log3\log5)\)。

## 证明

**把实际端点写成倒数余量上的区间。** 置 \(D=Ja/4\)，写 \(n=t+4qv\)。对固定的单位类 \(q\equiv b\bmod D\)，低模条件固定一个 \(v_0\bmod D\)。具体地，
\[
 v_0q\equiv (B-t)/4\pmod{J/4}.
\]
若 \(r\) 跟 \(s\)，再加 \(v_0q\equiv-h\bmod r\)。若 \(r\) 跟 \(t\)，再加 \(v_0\equiv0\bmod r\)。取 \(0\le v_0<D\)。代入 \(v=v_0+Dk\) 后，模 \(p\) 的条件成为
\[
 k\equiv A\bar q+B_0\pmod p,\qquad
 A=-h\bar D\not\equiv0\pmod p,\quad B_0=-v_0\bar D .
\]
以 \(y(q)\in[0,1)\) 表示该剩余类的最小代表除以 \(p\)，并令
\[
 L_\pm(q)=\frac{(x_\pm-t)/(4q)-v_0}{Dp}.
\]
逐个 \(p,q\) 的精确恒等式是
\[
 C_B(p,q)=\lfloor L_+(q)-y(q)\rfloor-\lfloor L_-(q)-y(q)\rfloor .
 \tag{2}
\]
两个端点之差为 \(|I|/(Japq)\)。空窗、负的商以及命中恰好落在窗口端点上，都由同一取整式处理。

**素数倒数分布。** 在 \(p\asymp P,\ q\asymp Q=X/P\) 的块内，Fouvry–Michel 定理 1.1 给出，对 \(U<p\) 及 \(u\ne0\bmod p\)，
\[
 \left|\sum_{\substack{q\le U\\q\ {\rm prime}}}e_p(u\bar q+wq)\right|
 \ll_\varepsilon p^{3/16+\varepsilon}U^{25/32}.
\]
系数允许随 \(p\) 变化。若 \(w=0\)，用 \(1/x\) 和非平凡加法特征 \(e_p(u\,\cdot)\)。若 \(w\ne0\)，用首一有理函数 \((x^2+u/w)/x\) 和特征 \(e_p(w\,\cdot)\)，其中 \(u/w\) 取非零整数代表。分子分母互素，函数在 \(0\) 有简单极点。\(q<p\) 确保应用始终在定理的长度范围内。 [Fouvry–Michel, 定理 1.1，原文第 94 页](https://www.numdam.org/article/ASENS_1998_4_31_1_93_0.pdf#page=3)

固定 \(q\bmod D\) 只损失一个对数。先展开其模 \(D\) 的加法特征，再把每项 \(e(jq/D)\) 在 \(0\le q<p\) 上作模 \(p\) 的有限 Fourier 展开。几何级数给出系数绝对值和 \(O(\log p)\)。\(y(q)\) 的任意固定弧段指示再付 \(O(\log p)\)，同样由几何级数得到。因此，在任意 \(q\) 子区间和固定 \(b\) 上，均匀弧长主项的误差为
\[
 O_\varepsilon\!\left(p^{3/16+\varepsilon}Q^{25/32}\log^2p+Q/p\right).
 \tag{3}
\]
\(Q/p\) 支付离散弧长与实弧长的差。素数 \(q\mid h\) 最多有 \(O(1)\) 个，因为 \(q\gg X^{1-\gamma}\) 且 \(0<|h|\ll X\)。删去它们的成本为 \(O(1)\)。零频主项直接使用实际素数个数。

**移动端点。** 把每个 \(q\) 区间分成 \(K\) 段。因 \(pq\asymp X\) 且 \(|x_\pm-t|\ll X\)，每段上两个 \(L_\pm\) 各变化 \(O(1/K)\)。取端点极值，得到式 (2) 的上下夹逼。其冻结区间在单位圆上只涉及 \(O(1)\) 个弧段，均值等于区间实长。故每个 \(p\) 的误差是
\[
 \ll Q/K+K\left(p^{3/16+\varepsilon}Q^{25/32}\log^2p+Q/p+1\right).
\]
把 \(|I|/J\) 换为实际 \(N_B\) 只增加 \(O(1)\)。由
\(P^{3/16}Q^{-7/32}\ll X^{-\Delta}\)，取足够小的固定 \(\varepsilon\)，再取 \(K=\lceil X^{\Delta/4}\rceil\)，误差为 \(O(QX^{-\Delta/4})\)。此界对任意 \(q\) 前缀成立。对每个 \(p\) 块求和，再支付 \(O(\log X)\) 个块，得到 (1) 的幂次余量。

**保留原系数。** 固定低素数界 \(W\)。设 \(V_h(y)\) 是准许的平方自由除子权重和，素因子须为 \(\ell>W,\ \ell\equiv3\bmod4,\ \ell\nmid h\)，单因子权重为 \(2/(\ell-2)\)。\(V_{h,r}\) 再删除 \(r\)。因为 \(q,p\ll X^\gamma\)、\(q^2>Z\)、\(pq>Z\)，且固定 \(r\) 时 \(pr,qr\le Z\)，原系数在本区间精确为
\[
 \lambda_q=-\frac{q}{q-2}\frac{V_h(Z/q)}{V_h(Z)},\qquad
 \lambda_{qr}=\frac{q}{q-2}\frac{r}{r-2}
                       \frac{V_{h,r}(Z/(qr))}{V_h(Z)}.
\]
第一式中 \(q\) 已因 \(Z/q<q\) 自动从分子消失，第二式同理。两式绝对值分别是 \(q\) 的有界单调函数。原最低公倍数系数为
\[
 W_h(pq)=2\lambda_p\lambda_q,\qquad
 W_h(pqr)=2(\lambda_{pr}\lambda_q+\lambda_p\lambda_{qr}+\lambda_{pr}\lambda_{qr}).
\]
固定 \(p\) 后直接对上述一致前缀界分部求和。这一步允许 \(V_h\) 保留依赖于真实 \(h\) 的全部碰撞素数，无需冻结它们，也无需平均 \(h\bmod p\)。

## 精确复验

取 \(X=2^{22}\)，\((s,t)=(3^3+5,3^9+5^7)=(32,97808)\)，\(J=432\cdot49\)，\(B=2164\)。共有 **155** 个准许的平衡素数对。两个方向在整个窗口各命中一次，分别为 \((p,q,n)=(883,619,4997812)\) 和 \((1123,523,7855492)\)。在 \(4997812\) 截开后，两段窗口里各有一个正方向及一个严格负的互补余项。固定 \(r=11\) 时，第二个命中保留在 \(r\) 跟第一余量的路由。下列程序同时复验取整式、端点夹逼及原系数加权符号。粗模 \(J=432\) 的夹逼有真正合并的组，两个方向分别给出 \([4,5]\) 包含实际 \(5\)，及 \([2,3]\) 包含实际 \(3\)。

运行 `python3 verify.py`。该复验只验证真实计数、移动端点和原权；幂次结论用正文的 Fouvry–Michel 定理。结论限于所选混合根和指数带，与 #570 的不平衡带之间仍有区间待处理，不是总体筛余项或原猜想的证明。
