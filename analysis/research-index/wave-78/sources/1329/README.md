# Exact signed-divisor pair energy and its genuine Boolean mixed moment

在原生 \(3/5\) 标签和实际整数窗上，我算出了一个带符号除数多项式的完整二阶主项，截断可到 \(D=\sqrt X\)。它与真布尔计数的固定 CRT 首矩轮廓有**相同的极限能量**，而且与真计数的混合矩也收敛到该能量。因此，有限面板的主阶问题可以化成一个明确的实际窗均方误差。这个误差是否趋零仍未解决。

### 定理

保留目标单元 \(\mathcal C=\{n\equiv11\bmod216,\ n\equiv a\bmod7\}\) 和 \(X<n\le2X\) 的实际均匀平均。沿用两组标签 \(s=3^{c_0+6i}+5^d\)，其中 \(d=5,23\)、\(0\le i<J=\lfloor\log X/(12\log3)\rfloor\)，\(c_0\) 选到使所有标签避开目标模 \(7\) 余数。写 \(m_s=(n-s)/9\)、\(L=\log X\)。于是 \(m_s\equiv5\bmod24\) 且 \(7\nmid m_s\)。

令 \(\mathcal D\) 是由 \(p\equiv3\bmod4,\ p\ge11\) 生成的整数集，含 \(1\)，在其上令 \(\lambda(d)=(-1)^{\Omega(d)}\)。定义
\[
w_D(m)=\sum_{\substack{d\mid m\\d\in\mathcal D,\ d\le D}}
          \lambda(d)\frac{\log(D/d)}{\log D},
\qquad
Z_X=\frac{\sqrt{\log D/L}}{\sqrt L}\sum_s w_D(m_s).
\]
对任意固定 \(\theta_0>0\)，以下结论对 \(X^{\theta_0}\le D\le\sqrt X\) 一致。设 \(V_X=L^{-1/2}\sum_s b(m_s)\) 为真两平方布尔计数，\(F_\infty\) 为该目标单元上已经建立的固定 CRT 首矩轮廓的 \(L^2\) 极限。则
\[
\boxed{\quad
\mathbb E_{\mathcal C} Z_X^2\longrightarrow\|F_\infty\|_2^2,\qquad
\mathbb E_{\mathcal C}(V_XZ_X)\longrightarrow\|F_\infty\|_2^2.
\quad}
\]
特别地，
\[
\boxed{\quad
\mathbb E_{\mathcal C}(V_X-Z_X)^2
=\mathbb E_{\mathcal C} V_X^2-\|F_\infty\|_2^2+o(1).
\quad}
\]
同一式子适用于已经通过实际窗 \(L^2\) 转移的近平方根布尔面板，再用上一轮深度压缩即可换成压缩面板。多项式与布尔面板的同标签项都为 \(o(1)\)，所以这里比较的是异标签主量。

### 为什么二阶矩可以算完

对 \(h=(t-s)/9\) 定义
\[
a_h(g)=\sum_{\substack{k\mid g\\k\mid h}}k\,\mu(g/k),
\qquad
B_D(g)=\sum_{\substack{u\le D/g\\u\in\mathcal D}}
             \frac{\lambda(u)}u\frac{\log(D/(gu))}{\log D}.
\]
CRT 的配对密度为 \(\gcd(d,e)\mathbf1_{\gcd(d,e)\mid h}/(de)\)。对此作 Möbius 反演，再写 \(d=gu,e=gv\)，得到
\[
\mathbb E_{\mathcal C}\bigl[w_D(m_s)w_D(m_t)\bigr]
=\sum_{\substack{g\le D\\g\in\mathcal D}}
     \frac{a_h(g)}{g^2} B_D(g)^2
+O_{\mathcal C}\!\left(\frac{D^2}{X(\log D)^2}\right).
\]
每个兼容 CRT 类的实际点数误差至多 \(1\)。关键是端点误差乘上的是对数斜坡的绝对权重，\(\sum_{d\le D}\log(D/d)\ll D\)。所以即使 \(D=\sqrt X\)，所有配对合并到 \(Z_X^2\) 后也只损失 \(O_{\mathcal C}(1/L)\)。

令 \(K\) 为 Landau–Ramanujan 常数，\(C_0=32K/21\)。Selberg–Delange 给出
\[
A(x)=\sum_{\substack{d\le x\\d\in\mathcal D}}\lambda(d)/d
=\frac{C_0}{\sqrt{\log x}}+O((\log x)^{-3/2})\qquad(x\ge3).
\]
具体地，\(\prod_{p\in\mathcal D\ {\rm prime}}(1+p^{-s})^{-1}\) 具有 \(\zeta(s)^{-1/2}\) 型零点，正规因子在 \(1\) 的值为 \(\sqrt\pi C_0\)。先对 \(\sum_{d\le x}\lambda(d)\) 用指数 \(-1/2\) 的公式，再分部求和，并用该级数在 \(s=1\) 的极限为零，即得上式。系数 \(32/21\) 来自删去 \(3,7\) 的两个欧拉因子。故
\[
B_D(g)=\frac1{\log D}\int_1^{D/g}A(x)\,\frac{dx}{x},
\qquad
\sqrt{\log D}\,B_D(g)\to2C_0
\]
对固定 \(g\) 成立，且左侧对全部 \(g\le D\) 一致有界。[de la Bretèche–Tenenbaum，Selberg–Delange 方法](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/200/4/114347/remarks-on-the-selberg-delange-method)

这里可以对**整个** \(g\) 和取极限。冻结一个指数和两条 \(5\)-标签，\(k\mid h\) 在另一指数上的比例至多 \(1/\operatorname{ord}_k(3^6)+1/J\)。因此 \(|a_h(g)|/g^2\) 的平均可用 \(g=kv\) 后的
\[
\frac1{kv^2}\left(\frac1{\operatorname{ord}_k(3^6)}+\frac1J\right)
\]
控制。阶项绝对可和。按阶在 \([2^j,2^{j+1})\) 分组，所有可用素数整除 \(\prod_{i\le2^{j+1}}(3^{6i}-1)\)，其对数为 \(O(4^j)\)。在 \(4^j\) 处分开小、大素数，Mertens 界和该对数预算给出该组的调和权 \(O((1+j)^{O(1)})\)，再乘 \(2^{-j}\) 即可求和。端点项总计 \(O(\sqrt{\log D}/J)\)，因为 \(\sum_{k\le D,\ k\in\mathcal D}1/k\ll\sqrt{\log D}\)。对角 \(h=0\) 用 \(a_0(g)=\varphi(g)\)，同样在原归一化下为 \(O(L^{-1/2})\)。

最后，逐素数幂求和得到
\[
\sum_{j\ge0}\frac{a_h(p^j)}{p^{2j}}
=(1-p^{-2})\sum_{j=0}^{v_p(h)}p^{-j}.
\]
这恰好是布尔首矩轮廓的同目标 Gram 核。标签平均使用同一 Haar 指数在各素数处的读数，计算中没有拆散共享指数。常数也相符。标签数渐近为 \(L/(6\log3)\)，两边的基准首矩均为 \(2C_0/(6\log3)\)。

### 混合矩与真正剩余项

令 \(P_q\) 为实际点数加权的固定模 \(q\) 条件期望，\(q\) 由有限惰性素数幂组成。对模 \(p^e\) 的一个余量地址，若赋值已确定为 \(k<e\)，多项式的局部有符号因子是 \(\sum_{j=0}^k(-1)^j\)。若地址为零，\(j\le e\) 的除数密度是 \(1\)，\(j>e\) 的密度是 \(p^{e-j}\)。把这两个有符号和除以无条件因子 \(p/(p+1)\)，恰得真布尔首矩的局部因子。固定 \(q\) 下可先去掉这些素数再用同一个 \(A(x)\) 渐近。未确定赋值的剩余幂权有几何尾。于是
\[
P_q Z_X\longrightarrow F_q,\qquad P_q V_X\longrightarrow F_q
\]
分别在实际纤维平均下成立。结合已算出的 \(\mathbb E Z_X^2\)，得到
\(\lim_q\limsup_X\|(1-P_q)Z_X\|_2=0\)。真布尔 \(V_X\) 的 \(L^2\) 范数一致有界，可用 \(v_p=1\) 的双根上界筛和上面的真实阶平均。故对混合矩先投影到固定 \(q\)，再用 Cauchy–Schwarz 去掉多项式的正交部分，所得极限就是 \(\|F_\infty\|_2^2\)。[Balog–Wooley，固定模两平方计数](https://doi.org/10.4153/CJM-2000-029-6) · [Nowak，素数幂上界筛](https://ftp.gwdg.de/pub/EMIS/journals/PIMB/091/n091p071.pdf)

因此，**完整的短除数配对主项及其与真布尔的混合项都可以支付**。还需要的是证明布尔面板与这个多项式在实际窗上的归一化均方距离为 \(o(1)\)，或给出其正下界。仅比较固定首矩和这两个已经闭合的矩，无法判定该距离。

### 原生的逐点差异

在 \(X=2^{40}\)、\(n=1123822238555\)、\(D=\sqrt X=2^{20}\) 上，两条实际标签 \(3206,62174\) 的余量分别是 \(11^3\cdot93816031\) 和 \(19^3\cdot18205151\)。两条布尔门均拒绝，但多项式分别给出 \(2\log11/\log D\) 和 \(2\log19/\log D\)，均严格为正。这个控制验证有符号模型的逐点差异，其本身不给均方下界。

Replay: `python3 -I -S -B verify.py`.

输出分别为 `3206 124869137261 11 93816031 0 2` 和 `62174 124869130709 19 18205151 0 2`。全程只读。

This construction fixes the finite-cell normalization and compares actual integer averages. It shows that the new model and mixed moment have the conditional-mean energy; the remaining mean square of the true residual is exactly the unresolved excess actual covariance, not assumed small. Dependencies: #1315, #1323 and #1327.
