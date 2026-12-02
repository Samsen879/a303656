# Q4 fixed d=65: a signed second moment across the actual reflection labels

The proof concerns the whole set of central labels at each physical row and synchronous shift. It is not a bound on the prescribed moving label and not a proof of the full Boolean window. The previous absolute-mass argument is not needed for this signed inequality. Point-source scripts are pinned to the exact prior native controls in #2523.

Run `sha256sum -c SHA256SUMS` and `python3 -I -B check_reflection_moment.py` from this directory.

同一反射对角线上的实际 Kloosterman 项可以先带符号合并，再对对角线标签取二阶矩。关键是**只完成一侧导子**。在 \(T>X^{3/4}\) 的中段，这给出幂节省和异常标签计数。指定的原移动标签 \(J(r)\) 是否落在异常集里，仍待证明。

### 带符号二阶矩

固定原物理行 \(j\)、同步移位 \(r\asymp T\)、共同的原 \(h'\) 和合法角频对。设
\[
 q_i^*=m_{i,j}+V_i r\asymp X^{1/4}T,\qquad
 W_i=q_i^*/\sqrt X\asymp W=TX^{-1/4}.
\]
在两侧原 Poisson 中心的 \(O(W_i)\) 窗内，记实际带复相位的项为 \(A_i(n)=P_i(n)K_i(n)\)，其中 \(P_i\) 是原留数权的 Poisson 系数，\(K_i\) 是未归一化完成和。定义
\[
 D(J)=\sum_n A_+(n)\overline{A_-(J-n)}.
\]
先做这个带符号卷积。再将标签 \(J\) 放进模 \(q_-^*\) 的循环群。两窗总宽小于 \(q_-^*\)，因此中心标签区的循环卷积与原卷积逐项相同。

单侧 Kloosterman 序列的未归一化 DFT 在单位频率上模恰为 \(q_-^*\)，其余为零。另一方面，\(P_-\) 是对原留数的指数和。限制在原中心窗后，每个线性指数的归一化 Fourier \(\ell^1\) 为 \(O(\log q_-^*)\)，所以
\[
 \|\widehat{A_-}\|_\infty\ll_\varepsilon X^\varepsilon q_-^*/W_-.
\]
这一步允许原全宽硬留数区间、固定 \(M\) 类和原单位筛，权中的实相位都保留。Parseval 与另一侧的 Weil 界给出
\[
 \sum_{J\ \mathrm{in\ the\ central\ range}} |D(J)|^2
 \ll_\varepsilon X^\varepsilon
 \frac{(q_-^*)^2 q_+^*}{W_-^2 W_+}\,(h',q_+^*).
 \tag{1}
\]
这里没有平方自由假设，也不要求两移位余模互素。完整的一侧滞后协方差本身就是带符号正交：对于单位 \(a\)，
\[
 \sum_{n\bmod q} K_q(a(n+d),b)\overline{K_q(an,b)}=q\,c_q(ad).
\]

按原非零 \(h'\) 求和，\(\sum_{h'}(h',q_+^*)\ll_\varepsilon KX^\varepsilon\)。于是每个 \(r\) 的二阶矩总额为 \(O_\varepsilon(KX^{3/2+\varepsilon})\)。若把 \(\sqrt X\,X^{-\eta}\) 设为单标签阈值，在 \(O(KW)\) 个候选 \((h',J)\) 中，超过阈值的比例至多
\[
 O_\varepsilon\!\left(X^{3/4+2\eta+\varepsilon}/T\right).
\]
对整段中心标签再用 Cauchy，带符号合并后的 \(\sum_{h',J}|D(J)|\) 至多 \(O_\varepsilon(KX^{5/8+\varepsilon}\sqrt T)\)，比逐项 Weil 预算省 \(X^{3/8}/\sqrt T\)。原 \(53/77\) 扭转、硬边 Fourier 权及两个字面端点乘积继续留在外层。

这个界支付的是中心标签集合的一次二阶相关。它还不能给指定的 \(J(r)=\operatorname{round}(C_hq_-^*/m_-)\) 同样的节省。若要关闭全硬块，还需控制实际标签、窗外项和大分母投影的精确扣项。对素数–素数子块，扣项只有两侧零频，各侧总模 \(O(1/\log X)\)。

### 固定 CRT 类与上一轮量词

可以让两侧使用**同一个**完整共享类。先取物理正侧的 \(B,C\bmod gL\)。两侧都用
\[
 E_i\equiv ((4+BC)/g)\,\overline{a_i/g}\pmod L .
\]
在 \(27\cdot65\) 上，\(a_-/g\equiv-a_+/g\)，故 \(E_-^2\equiv E_+^2\)。在 \(2\) 部分，两单位 \(a_i/g\) 都是奇数，\(E_i/4\bmod2\) 相同，且 \(a_i^2\bmod8\) 相同。因此四整除、模 \(216\) 的相位和 \(65\mid z(z+24)\) 同时通过。

再用 CRT 在 \(77^2\) 上固定 \(B=-4h'\)、\(C=-4/B\)，得到共同类模 \(M=gL77^2\)。这选中了两侧原平方素数完成的同一正根支，给出实际 \(53/77\) 扭转。将 \(h'\) 限于一个固定合格类模 \(M\)，整段 \(h'\) 可共用这一类。余模的单位 \(x\) 仍独立，且两侧的整数代表可以同时取 \(x\equiv1\bmod M\)。

