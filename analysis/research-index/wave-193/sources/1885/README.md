# Recover every frozen H91 dyadic depth from the squarefree kernel

Exact Jacobi first-negative reading identifies the complete 2-adic valuation of the literal Pell exponent for every frozen W, without assuming it is two-square. Combined with 7680 odd classes, gives pair kernel-collision limsup at most 440115/8992539241 and at least 7680L distinct kernels in every stated interval. Does not produce a tenth positive. Root exact fixtures passed, independent proof queued.

冻结 H91 轨道上的 **\(W\) 的平方自由核能识别 Pell 指数的完整二进赋值**。这个跨相位限制适用于所有冻结参数 \(t\ge0\)，无须分解 \(W\) 或扩大素数面板。与已核验的四个奇相位标签合用，两个独立均匀选取的冻结参数产生相同平方自由核的概率，其上极限至多
\[
\boxed{\frac{440115}{8992539241}\approx 0.0048942\%.}
\]
这是所有冻结参数上的**核碰撞上界**。第十个受保护整数正项仍未知。复验保留了九个整数正项、47 个负门和 \(e=73\) 的原否决。

### 二进相位分离

设 \(\gamma=39480499+2496966\sqrt{250}\)，\(\gamma^n=X_n+Z_n\sqrt{250}\)。取下方固定的 \(E,S\)，令
\[
n(t)=E+St,\qquad W(z)=100z^4+36z^2+5,\qquad
W(Z_{n(t)})=h_t b_t^2
\]
其中 \(h_t\) 为正平方自由整数。写 \(k=v_2(n(t))\)。因为 \(v_2(E)=v_2(S)=6\)，所以 \(k\ge6\)。

对每个 \(i\ge6\)，取实际整数分母 \(D_i=X_{2^i}\)。倍角递推给出 \(D_{i+1}=2D_i^2-1\)。直接计算 \(D_6\equiv14041\pmod{15180}\)，而 \(14041\) 是递推在该模下的不动点。因而每个 \(D_i\equiv1\pmod4\)，且由二次互反律有
\[
\left(\frac5{D_i}\right)=1,\qquad
\left(\frac{3036}{D_i}\right)
=\left(\frac{D_i}{3}\right)\left(\frac{D_i}{11}\right)
 \left(\frac{D_i}{23}\right)=-1.
\]

在模 \(D_i\) 的 Pell 环中，\(\gamma^{2^i}\) 实部为零，平方为 \(-1\)。若 \(i<k\)，则 \(Z_{n(t)}=0\bmod D_i\)，所以 \(W(Z_{n(t)})=5\bmod D_i\)。若 \(i=k\)，则 \(X_{n(t)}=0\bmod D_i\)，所以由
\[
625W(Z_n)=(X_n^2+44)^2+1100
\]
得到 \(625W(Z_{n(t)})=3036\bmod D_i\)。这两种读数均为单位，故平方因子可以从 Jacobi 符号中消去。结论是
\[
\left(\frac{h_t}{D_i}\right)=1\quad(6\le i<k),
\qquad
\left(\frac{h_t}{D_k}\right)=-1.
\]

因此，**同一个核只能出现在一个二进深度**。给定任意候选奇平方自由 \(h\)，由 \((h/D_i)=(D_i/h)\)，只需迭代 \(x\mapsto 2x^2-1\bmod h\)。首次读到 \(-1\) 给出唯一可能深度，首次读到 \(0\) 或在全 \(+1\) 时进入循环则排除该核在整条冻结轨道上出现。最多访问 \(h\) 个状态。出现 \(-1\) 只给出必要条件。

### 实际轨道上的计数推论

对 \(q\in Q=\{7,19,23,31\}\)，设 \(s_q=(E/q+(S/q)t)\bmod q\)，\(c_q=\min(s_q,q-s_q)\)。下方复验从 38 个实际整数分母计算 Jacobi 表。分母为 \(U_j(X_m)\pm U_{j-1}(X_m)\)，其中 \(j=(q-1)/2\)，而 \(m\) 取表中整数。复验检查 \(m\mid E,S\)、\(\gamma^{qm}\equiv\pm1\) 以及每列 Jacobi 符号非零。由于 \(W\) 为偶函数，符号只依赖 \(c_q\)。每组的列彼此可分，故相等的 \(h_t\) 必须有相同的四元标签。全部 **7,680** 个标签都由 CRT 达到。

令 \(r=k-6\)。由 CRT，地址 \((r,(c_q))\) 的自然密度恰为
\[
2^{-r-1}\prod_{q\in Q}\frac{m_q(c_q)}q,\qquad
m_q(0)=1,\quad m_q(c)=2\ (c>0).
\]
所以任意固定核的上自然密度至多 \(8/94829\)。对 \(m\ge2\) 个独立均匀选自 \([0,H)\) 的参数，令 \(H\to\infty\)，**所有核相同**的概率上极限至多
\[
\frac1{2^m-1}\prod_{q\in Q}\frac{1+(q-1)2^{m-1}}{q^m}.
\]
这是同地址概率的上界。证明可先在 \(r\le R\) 求地址密度的 \(m\) 次幂之和。余项要求所有参数均满足 \(r>R\)，其概率至多 \((2^{-R-1}+1/H)^m\)。再令 \(R\to\infty\)。

另一个有限结论是，对每个整数 \(L\ge1\)，任取连续 \(94829\cdot2^L\) 个非负参数，其中至少出现 \(7680L\) 个不同的实际平方自由核。该窗口包含 \(r=0,\ldots,L-1\) 的全部地址，每两种地址的核必不同。

三个直接原式对照取 \(t=18000,112829,681803\)。它们四个奇标签都相同，二进深度分别为 \(6,7,8\)。用完整整数 \(D_i\) 读取 \(W\)，依次得到 \(D_6\) 的 `[-1,1,1]`、\(D_7\) 后两项的 `[-1,1]`、\(D_8\) 最后一项的 `[-1]`。\(h=41\) 给出全 \(+1\) 循环反控，\(h=53\) 的唯一允许深度为 \(7\)。

### 离线复验

以下 Python 3 仅使用标准库。奇相位表的 SHA-256 为 `5354ec4694f1758659221c4685c13aec201fc864f53310be42b870a5b527d563`。九个正项的有理恒等式通分后分子次数至多 16，故代码中的 17 个有理点足以验证恒等式。代入 \(y=X_{n/2},w=Z_{n/2}\) 即得整数坐标，其中含 `/25` 的坐标由 \(X_{n/2}\equiv1\bmod25\) 保证整性。47 个负门的冻结性由模 \(p^2\) 的周期或目标在 \(64\) 及指定 \(p^4\) 下为零保证。

Run `python3 -I -B check.py` in this directory.

这个证书给出了核必须满足的跨相位约束。能否有某个实际 \(h_t\) 的全部素因子满足两平方判据，仍须独立判定。
