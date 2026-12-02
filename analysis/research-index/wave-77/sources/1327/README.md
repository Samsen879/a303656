# Compress actual finite-panel prime-power depth, preserving the normalized pair moment

**接近平方根的有限面板可以统一压缩赋值深度，而且两侧同时漏判的代价有二阶节省。** 对不同惰性素数造成的漏判，真实配对代价是两个尾预算的乘积。对同一素数造成的漏判，原生标签差必须被相应素数幂整除，可以用真实乘法阶进一步削减。这控制了有限面板配对矩的一类误差。压缩后面板的主协方差仍未求出。

### 定理

固定实际目标单元 \(\mathcal C=\{n\equiv11\bmod216,\ n\equiv a\bmod7\}\)，也可再加入固定兼容同余。用上轮的两组标签
\[
s=3^{c_0+6i}+5^d,\qquad
0\le i<J=\left\lfloor\frac{\log X}{12\log3}\right\rfloor,\quad d\in\{5,23\},
\]
选 \(c_0\in\{4,6,8\}\) 使标签避开目标模 \(7\) 的余数。记 \(m_s=(n-s)/9\)。对充分大的 \(X\)，在 \(X<n\le2X\) 上 \(m_s>0\)、\(m_s\equiv5\bmod24\)，且 \(7\nmid m_s\)。所有平均都用实际目标点数作分母。

令 \(L=\log X\)，取任意 \(X^{1/100}\le Y\le2X\)。\(G_Y(m)\) 检查所有 \(p\le Y,\ p\equiv3\bmod4\) 的赋值偶性。对每个 \(11\le p\le Y\) 的惰性素数任选奇数 \(e_p\ge3\)，允许随 \(X\) 变化。放宽门 \(\widetilde G_Y\) 仍拒绝所有奇赋值 \(v_p<e_p\)，放行 \(v_p\ge e_p\)。记
\[
S=\sum_sG_Y(m_s),\qquad
\widetilde S=\sum_s\widetilde G_Y(m_s),\qquad
D=\widetilde S-S,\qquad b_p=p^{e_p},
\]
以及
\[
\tau=\sum_{p}b_p^{-1},\qquad
\Xi_X=\sum_{p}\frac1{b_p}
  \left(\frac1{\operatorname{ord}_{b_p}(3^6)}+\frac1J\right)^{1/2}.
\]
则一致地有
\[
\boxed{
\begin{aligned}
\frac{\mathbb E_{\mathcal C}(\widetilde S^2-S^2)}L
 &\ll_{\mathcal C}\tau+LX^{-1/15},\\
\frac{\mathbb E_{\mathcal C}D^2}L
 &\ll_{\mathcal C}\tau^2+\Xi_X+\frac{\tau}{\sqrt L}+LX^{-1/15}.
\end{aligned}}
\]
更具体地，若两侧漏判分别由两个**不交**素数族 \(\mathcal A,\mathcal B\) 标记，其异标签双漏判贡献除以 \(L\) 后至多
\[
O_{\mathcal C}\bigl(\tau_{\mathcal A}\tau_{\mathcal B}+LX^{-1/15}\bigr).
\]
一个漏判可能有多个标记。此处按并集作上界，保留全部原生标签重数。

例如，令 \(e_p\) 为满足 \(p^{e_p}\ge H\) 的最小奇数 \(e_p\ge3\)。放宽门只需读取模 \(p^{e_p-1}\)，特别是 \(p^3\ge H\) 时只读模 \(p^2\)。此时 \(\tau\ll H^{-2/3}\)，因为分别对 \(p\le H^{1/3}\) 用 \(1/H\)、对其余用 \(1/p^3\)。又因 \(b_p\mid 3^{6\operatorname{ord}_{b_p}(3^6)}-1\)，
\[
\Xi_X\ll\tau\bigl((\log(2H))^{-1/2}+L^{-1/2}\bigr).
\]
因此对任意 \(H(X)\to\infty\)，包括任意慢增长的 \(H\)，二阶矩误差在原归一化下趋零。这个结论直接适用于 \(Y=\sqrt X/4\) 的有限面板。

### 证明

漏判蕴含某个 \(b_p\mid m_s\)。先处理 \(b_p>X^{1/10}\) 的标记。对每个标签，在实际两端点间数倍数，得到
\[
\sum_{X^{1/10}<b_p\le2X} O(X/b_p+1)
 \ll X^{14/15}+X^{1/3}.
\]
这里按 \(p\le X^{1/30}\) 与 \(p>X^{1/30}\) 分开。即使另一标签完全不筛，这一部分在配对矩除以 \(L\) 后仍只花 \(O_{\mathcal C}(LX^{-1/15})\)。

现固定异值标签 \(s,t\)，写 \(h=(t-s)/9\ne0\)。一侧强制 \(b_p\mid m_s\)，或两侧强制 \(b_p\mid m_s,\ b_q\mid m_t\)。与固定目标单元合并后，得到空集或一条实际进程。若 \(p\ne q\)，强制模数为 \(M=b_pb_q\)；若 \(p=q\)，兼容当且仅当 \(b_p\mid h\)，此时 \(M=b_p\)。单侧时 \(M=b_p\)。实际进程点数为 \(O_{\mathcal C}(X/M+1)\)。

两种门都拒绝 \(v_\ell=1\)。在该进程指标上，删除整除固定步长、\(Mh\) 的筛素数，其余惰性素数 \(\ell\le z=X^{1/100}\) 恰有 \(2(\ell-1)\) 个坏类模 \(\ell^2\)。两根模 \(\ell\) 不同，所以这些坏类互斥。用 Nowak 的素数幂 Selberg 筛引理 1，每个强制进程上的双存活数至多
\[
\ll_{\mathcal C}\frac{X}{ML}W(h)+z^2+1,
\qquad
W(h)=\prod_{\ell\mid h,\ \ell\equiv3(4)}(1+C/\ell).
\]
一行版本为 \(O_{\mathcal C}(X/(M\sqrt L)+z^2+1)\)。为核对分母，未删素数的局部增量是 \(g_\ell/(1-g_\ell)\)，其中 \(g_\ell=2(\ell-1)/\ell^2\)，其项在筛分母中占 \(\ell^2\)。先取 \(\ell\le z^\eta\) 的全部欧拉积。按其非负系数归一化，\(\log d\) 的期望为 \(O(\eta\log z)\)，故固定足够小的 \(\eta>0\) 后，至少半数质量满足 \(d<z\)。模 \(4\) 的 Mertens 公式给分母 \(\gg L\)。恢复被删除的因子至多花 \(O_{\mathcal C}(W(h))\)，其中强制标记最多两个，代价统一有界。一行同理给 \(\sqrt L\)。所有端点只经过进程点数及筛余项，没有把实际窗换成完整周期。[Nowak，Lemma 1](https://ftp.gwdg.de/pub/EMIS/journals/PIMB/091/n091p071.pdf)

对真实标签矩形，\(\mathbb E_{s\ne t}W(h)^2\ll1\)。简证如下。大于 \(L^2\) 的素因子因 \(\log|h|=O(L)\) 可统一吸收。展开其余欧拉积；对平方自由 \(d\) 的整除条件，冻结一个指数和两条 \(5\)-标签，另一指数的允许比例至多 \(1/\operatorname{ord}_d(3^6)+1/J\)。素数 \(3\) 单独吸收。端点项的欧拉积为 \(O((\log L)^{O(1)}/J)\)。按阶落在 \([2^j,2^{j+1})\) 分组，该组所有可用素数整除 \(\prod_{i\le 2^{j+1}}(3^{6i}-1)\)，其对数为 \(O(4^j)\)。以 \(4^j\) 分割素数，Mertens 界和对数预算给该组总欧拉权 \(O((1+j)^{O(1)})\)。再乘 \(2^{-j}\) 可求和。

因此异素数双标记平均支付 \(1/(b_pb_q)\)。同一素数双标记则由同一个真实指数计数和 Cauchy–Schwarz 给出
\[
\mathbb E_{s\ne t}\bigl[W(h)\mathbf1_{b_p\mid h}\bigr]
\ll
\left(\operatorname{ord}_{b_p}(3^6)^{-1}+J^{-1}\right)^{1/2}.
\]
这正是 \(\Xi_X\) 的来源。相同标签的 \(D\) 项用一行筛，归一化后为 \(O(\tau/\sqrt L)\)。小强制幂每侧最多 \(X^{1/30}\) 个，所有筛余项合并后小于上述大幂误差。最后，用 \(\widetilde S^2-S^2\le2D\widetilde S\)，只需单侧标记，便得第一式。

### 原生复验

同一对标签 \(s=3206,\ t=62174\) 在两个实际窗里给出单侧漏判和双侧漏判。第二窗的双侧漏判分别来自 \(11^3\) 与 \(19^3\)，而标签差 \(h=6552\) 排除了这两个素数上的同素数双标记。

Replay the actual-window controls with `python3 -I -S -B verify.py`.

输出为 `Y=128` 时真门和放宽门分别命中 `1,2` 条，`Y=92681` 时分别命中 `0,2` 条。这里的真门指该深度的**精确有限面板**。剩下的数论输入是压缩门之间的带符号配对平均，尤其是保留的 \(v_p=1\) 条件跨许多素数的联合贡献。上式无需依赖大素数根统计来检测 [#1321 的小 CRT 低命中单元](https://github.com/Samsen879/a303656/pull/1321)，也没有给出协方差相等或新的整数例外率。

One can also avoid the sharp cited endpoint remainder: for the squarefree Selberg support d<z choose the usual normalized quadratic weights of modulus d², with |λ_d|≤1 by the multiplicative lower bound on its diagonal denominator. Each pair of weights has endpoint error O([d,e]²) and there are at most z² pairs, giving O(z^6)=O(X^0.06) per forced progression. After both small-mark sums this is still negligible against the claimed normalized error. The unmarked main pair covariance is unresolved.
