# Isolate two negligible loss classes of the native Selberg square

Derives a uniform rough-point shape from the exact optimal coefficients. Two or more marks with product ≤ D cancel at natural scale, and no-mark overcount is negligible for log Q = o((log X)^(2/3)) in the stated open physical cells. Identifies the true single-mark joint lower-count gap; no strict improvement to π/2 or global zero rate. Five exact weight controls replayed by root; independent analytic review pending.

没有证出严格的 \(\alpha<\pi/2\)。但对上一轮的**原最优 Selberg 平方权**，可以严格排除两类扣款路线：只扣两轴都没有筛内惰性素因子的误收，或只扣至少有两个筛内标记、但标记总乘积仍低于截断的粗糙误收。两类合计都是自然主阶下的 \(o(1)\)，即使目标同余模数增长到 \(\log Q=o((\log X)^{2/3})\)。真正值得计数的是**有一个筛内标记，或标记乘积跨过硬截断**的误收。

### 原平方权在真实粗糙点上的形状

沿用原生标签对 \(s,t\)，以及 \(I=(x,x+Y]\subset[X/2,X]\)、\(Y\ge X/(\log X)^A\)。写 \(L=\log X\)。取实际单元 \(C=\{n\equiv r\bmod216,\ n\equiv a\bmod Q\}\)，其中 \(r=71,179\)，\(Q\) 只含 \(p\ge7,\ p\equiv3\bmod4\) 的素因子。两标签在 \(Q\) 上开放，即 \((a-s,Q)=(a-t,Q)=1\)。令 \(T=|I\cap C|\)，取原支撑
\[
D=\left\lfloor \sqrt T/(\log T)^5\right\rfloor.
\]
令 \(W(n)=(\sum_{d\mid(n-s)(n-t)}\lambda_d)^2\) 为原最优平方权，\(\mathcal C_{h,Q}=4/(\pi A_{h,Q})\) 为上一轮逐差值的局部常数，其中 \(A_{h,Q}\) 是 Selberg 分母级数的留数，\(h=t-s\)。

固定 \(0<\delta<1/10\)。在两轴全部惰性素因子均大于 \(X^\delta\) 的实际点上，记 \(M(n)\) 为不超过 \(D\) 的**不同**惰性素因子集合，一枚素数即使分读两轴也只记一次。定义
\[
\Psi(M)=\sum_{J\subseteq M}(-1)^{|J|}
          \left(1-\frac{\log\prod_{p\in J}p}{\log D}\right)_+ .
\tag{1}
\]
一致于这些点、原物理端点及开放标签对，
\[
W(n)=\Psi(M(n))^2+o_\delta(1).
\tag{2}
\]
而且在整个粗糙支撑上，(2) 的总绝对误差为 \(o_\delta(T\mathcal C_{h,Q}/L)\)。因此 (1) 可直接用于原加权误收的主阶审计。

证明从精确最优权公式开始。设 \(g(p)=(2-\mathbf1_{p\mid h})/p\)，\(G_d\) 表示 Selberg 分母和加上与 \(d\) 互素的条件，则
\[
\lambda_d=\mu(d)\prod_{p\mid d}(1-g(p))^{-1}\frac{G_d(D/d)}{G_1(D)}.
\]
随 \(h,Q\) 变化的 Euler 修正，在 \(v=u/\log D\) 与 \(0\) 之间的对数差为
\[
O_u\!\left(\frac1L\sum_{p\mid hQ}\frac{\log p}{p}\right)
=O_u(\log L/L),
\]
其中在 \(L^2\) 截开，且 \(\log|hQ|=O(L)\)。因此前一轮非负 Dirichlet 级数的截断论证给出 \(G_1(D^w)/G_1(D)\to w\)。先在固定有限网格上应用，再用单调性插值，得到对 \(0\le w\le1\) 的一致式。对本支撑上的 \(d\)，其素因子均大于 \(X^\delta\)、个数有界，故去掉与 \(d\) 不互素的项只花 \(O_\delta(X^{-\delta}G_1(D/d))\)。这就得到 (2)，包括 \(d\) 贴近 \(D\) 的情形。粗糙点总数用支撑 \(\min(D,\lfloor X^\delta\rfloor)\) 的同一上筛控制，为 \(O_\delta(T\mathcal C_{h,Q}/L)\)，所以点态误差能够求和。原筛的端点误差仍为 \(O(D^2(\log D)^6)\)。[原生上筛比较，#553](https://github.com/Samsen879/a303656/pull/553/files)

### 两类可以排除的扣款方案

- **至少两个标记，且 \(\prod_{p\in M}p\le D\)。** (1) 中每个子集都落在线性支路。至少二阶的混合差分将它精确消掉，故 \(\Psi=0\)。整个真实粗糙子区的原平方权总质量为 \(o_\delta(T\mathcal C_{h,Q}/L)\)。这里允许标记是固定正幂尺度的素数。
- **没有筛内标记，但确实误收。** 这里 \(W=1\)，需要另数实际整数。令 \(B=1+\log Q+\log L\)。在 \(\log Q=o(L^{2/3})\) 下，\(D=X^{1/2-o(1)}\)。误收的一轴必须是 \(mpq\)，其中 \(D<p\le q\) 为惰性素数，允许 \(p=q\)。因为余量为 \(1\bmod4\)，惰性因子总次数为偶数，而 \(D^3>X\)。商 \(m\le X/D^2\) 只含分裂素因子。固定 \(m,p\) 后，实际窗给 \(q\) 一个长度 \(Y/(mp)\) 的区间和模 \(216Q\) 的一个单位类。Brun–Titchmarsh 给出 \(O(Y/(mp\,\phi(216Q)L))\)。再用
  \[
  \sum_{D<p\le\sqrt X}p^{-1}\ll B/L,\qquad
  \sum_{\substack{m\le X/D^2\\p\mid m\Rightarrow p\equiv1(4)}}m^{-1}
  \ll \sqrt B,
  \]
  得两轴合计 \(O(T(Q/\phi Q)B^{3/2}/L^2)\)。由于 \(\mathcal C_{h,Q}\gg Q/\phi Q\)，这占原自然预算的 \(O(B^{3/2}/L)=o(1)\)。[Montgomery–Vaughan，短区间 Brun–Titchmarsh](https://doi.org/10.1112/S0025579300004708)

两类结论都是逐物理单元的，因此对原指数对平均仍成立，无需相位独立。第二类的范围只限制目标模数的大小，对所读素数的阶没有额外条件。

**可检验的严格节省门槛。** 例如固定 \(0<\delta<\beta_-<\beta_+<1/2\)，在原单元内，若能证明有至少 \(cT\mathcal C_{h,Q}/L\) 个真实点满足
\[
 n-s=mpP,\qquad
 \kappa(m)=\kappa(n-t)=1,\qquad
 p\in[X^{\beta_-},X^{\beta_+}],\quad P>D,
\]
其中 \(p,P\) 为惰性素数，那么这是**单标记**误收，\(\Psi=\log p/\log D\ge2\beta_-+o(1)\)。从原平方权扣除这一族会给出严格乘子 \(\pi/2-4c\beta_-^2\)。同样的门槛可以对真实标签对的加权平均提出。现有这一分支的缺口是带实际两端点、指定原生进程和真 \(\kappa(n-t)\) 的联合下计数。累计的“素数加仿射两平方”定理没有直接给出这些量词。低 \(K\) 本身也无法判定误收在哪个分支，下面的五点都具有同一个 \(K=5\)。[累计仿射结果的明确量词，Troupe，Theorem 5.1](https://arxiv.org/pdf/1902.11171#page=11)

### 精确复验

同一对 \(s=3^8+5^8,\ t=3^{16}+5^8\)，同一实际窗 \((6\cdot10^9,8\cdot10^9]\)，同一单元 \(n\equiv287\bmod1512\)。取有限控制截断 \(D=10000\)，以下复算的是**原最优有理权**。无标记真点、跨截断双标记、单标记、低乘积双标记、无标记误收的 \(\lfloor10^6W\rfloor\) 依次为 \(1000000,22760,181525,10932,1000000\)。低乘积双标记的有限权仍可为正，消去结论属于上面的主阶极限。

Run `python3 -I -B check.py` from this directory.
