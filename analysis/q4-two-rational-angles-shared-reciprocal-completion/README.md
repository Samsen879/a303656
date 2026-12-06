# Original Q4: incomplete reciprocal completion at the 1/2 and 2/3 angular bands

**可以去掉额外的 \((t,L)=1\) 门槛。** 对 \(t=nb-ma\)，互反后保留 \(t\) 与 \(L\) 共享的完整素数幂，再对 \(t\) 汇总，成本只增加 \(X^\epsilon\)。这既恢复了 \(1/2\) 角带原先删掉的纤维，也支付了 **\(2/3\) 的实际低 gcd 驻相内区**。后者在旧单位门槛下是空的，因为在原相位和 \((a,L)=1\) 下 \(b\) 必为偶数，故 \(3b-2a\) 恒为偶数。

取上一轮的 \(T_d=C_0X^{9/20}\min\{1,(X^{1/250}/d)^{3/2}\}\)。对 \(m/n=1/2,2/3\)，原行截取 \(|nb-ma|\le T_d\)、\((a,L)=1\) 在原低 gcd 驻相内区的贡献仍为 \(O_\epsilon(HX^{-13/4000+\epsilon})\)。逐实起点、逐硬 \(q\) 截断、两原相位分别成立。两个字面端点和完整原 Brun 权均保留。

### 不完整分块与共享模数

在模 \(M=|t|\) 上，支撑长度为 \(B\le M\) 的光滑块经零填充后，归一化 Fourier 的 \(\ell^2\) 界是 \(O(A_w\sqrt{B/M})\)。去掉最近的线性 Fourier 模后，差分的 \(\ell^2\) 界再乘 \(O(B^{-1}+\lambda B)\)。用频率尺度 \(M(B^{-1}+\lambda B)\) 加权 Cauchy，得到 \(\ell^1\ll A_w\sqrt{1+\lambda B^2}\)。这里的 \(\sqrt{B/M}\) 正好抵消额外采样的频率数。真实硬掩码只添对数。对支撑长度 \(N\asymp X^{9/20}/L\) 取 \(B=\min(N,M)\) 并分块，恢复上一轮的 \(O(A_w(\sqrt{KR}+N/M)\log X)\) 界。两个端点合成后的高度积分保留在这个振幅里。 [原双端点核](https://github.com/Samsen879/a303656/pull/2426)

在互反式的 \(e_{LM}(4n\,\operatorname{sgn}(t)\,h'\bar a)\) 中写 \(M=M_sM_o\)，其中 \(M_s\) 含 \(M\) 在 \(L\) 上的全部素数幂。沿 \(a=a_0+nLj\) 完成时，模 \(LM_s\) 的字符由 \(j\bmod M_s\) 决定。共享处始终用完整模数 \(p^{v_p(L)+v_p(t)}\)。在 \(M_o\) 上，步长 \(nL\) 为单位，因为 \((a,n)=1\) 且 \(t\equiv-ma\bmod n\)。CRT 的共享因子用界 \(M_s\)，互素因子用 Weil–Estermann 界。原 \(h'\) 平均后，所需的两项满足
\[
\sum_{M_sM_o\le T_d}M_s\sqrt{M_o}\ll_\epsilon T_d^{3/2}X^\epsilon,
\qquad
\sum_{M_sM_o\le T_d}\frac{M_s\sqrt{M_o}}{M_sM_o}
\ll_\epsilon T_d^{1/2}X^\epsilon.
\]
两式均只多出 \(\sum_{\operatorname{supp} M_s\mid L}M_s^{-1/2}\ll_\epsilon X^\epsilon\)。因此原 \(d\)-自适应预算及临界 gcd 剥离保持。硬 \(q\) 边仍在原行上切，字面窗口原子单列为上端 \(+\tfrac12\)、下端 \(-\tfrac12\)。 [原 CRT 完成](https://github.com/Samsen879/a303656/pull/2430) · [Estermann 界](https://doi.org/10.1112/S0025579300002187) · [原端点规则](https://github.com/Samsen879/a303656/pull/2431)

### 原门槛与覆盖

对每个 split \(p\mid d\)、每个单位 \(a\) 和**所有** \(b\bmod p\)，原门槛有二至四个 \(c\) 根。证明是取 \(i^2=-1\)：\(a+ib\) 与 \(a-ib\) 至少一个非零。对这个非极点，原 \(m\) 与 \(m+24\) 的两条符号线各给一个根，且 \(24\not\equiv0\bmod p\) 使它们不同。至多四根来自两个二次式，二次项消失时线性项非零。旧 \(1/2\) 角带的 \((t,L)=1\) 会在每个 split \(p\) 删一个 \(b\) 类，损失比例至多 \(2/p\)。模 \(27\) 的旧单位门槛至少保留一半纤维，模 \(32\) 则全保留。

去掉门槛后，对固定 \((a,L)=1,d,\alpha,Z\)，任一长 \(\asymp S=X^{9/20}\) 的原活动 \(b\) 区间 \(I\)，以 \(J_d=\{|nb-ma|\le T_d\}\) 记角带，原相位纤维的保留比例为
\[
\frac{|I\cap J_d|}{|I|}+O_\epsilon(LX^\epsilon/|I|).
\]
这是对每个 \(b\bmod L\) 作原始性 Möbius 展开所得。若 \(I\subseteq J_d\)，每条原上行的模纤维都保留。固定一条斜率在每个起点仍只遇到 \(O(S)\) 个 \(a\)，所以这一扩展只支付对准的角窗。


## Audit scope and replay

The original positive smooth wide layer, half-open endpoint atoms, both 216 phases and every hard q upper cut stay in force. The low-gcd estimate is restricted to aligned rows with (a,L)=1, and does not assert control for (a,L)>1 or unaligned rows. It removes the additional unit condition on t, not the original condition on a. For t sharing L, the full CRT modulus at each shared prime is kept, even at literal long-period controls. The two angular bands can be bounded separately and combined; neither supplies all angular support.

Run `python3 -I -B verify.py`. Root confirmed both literal long-period angles in both phases, the full shared factor 50 for angle 2/3 where the old unit filter was empty, split gate counts, zero-padded window arithmetic, original depths and explicit failure of lowering modulus 125 to 25. These finite checks verify the exact arithmetic interfaces, not the asymptotic proof alone.
