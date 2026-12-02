# Power saving for a growing small mixed-conductor band in Type II

Uses #958/#961, the stated interior exponent box, nonzero q-frequency, the genuine prime Vaughan factor branch, and the explicit small-g removal. Larger composite conductors and the full signed average remain open.

**#961 的复合模数可以分出一段有幂节省的混合导子。** 在 #958 的独立 Vaughan 素数分支上，保留非零 \(q\) 频率，并把另一因子的实际导子限制在 \(d\le X^{.050}\)，这一整段贡献为
\[
O\!\left(VJ^2X^{-.005}\right)
\]
每个真实低模类成立。这里 \(V\) 是提升后的肩部长度，\(J=E/c\)。证明使用第二侧真实 Vaughan 素数上的逆元振荡。没有取得适用于大 \(d\) 的 \(q\) 或 \(e_1\) 平均。 [#961 的复合模数](https://github.com/Samsen879/a303656/pull/961/files) [#958 的独立 Vaughan 分支](https://github.com/Samsen879/a303656/pull/958/files)

### 按实际导子拆分

沿用 #961 的记号，将 \(m_1=L_0 e_1\)、\(\mu=(\rho e_1+w)/c\) 约去 \(g_*=(m_1,\mu)\)。记 \(m=m_1/g_*\)，余因子 \(k'\) 仍取原移动端点 \(I(p)\)。它读取
\[
k'\equiv\kappa_m:=\frac{\mu}{g_*}\bar p\pmod m,
\qquad
k'\equiv\kappa_q(e_2):=\frac{w}{c g_*p}(1-e_1\bar e_2)\pmod q.
\]
第二式中的除法在素数模 \(q\) 上取逆。对每个 \(d\mid m\)，其精确导子投影与非零 \(q\) 频率的联合项为
\[
\frac1{mq}
\sum_{\alpha\bmod d}^{*}\sum_{\beta=1}^{q-1}
\mathrm e_d(-\alpha\kappa_m)
\mathrm e_q(-\beta\kappa_q(e_2))
\sum_{k'\in I(p)}\mathrm e_{dq}\bigl((\alpha q+\beta d)k'\bigr).
\tag{1}
\]
\(d=1\) 的单位和按单个零频理解。原端点只依赖第一侧，故最后一个和与 \(e_2\) 无关。频率 \(\alpha q+\beta d\bmod dq\) 互异且非零。硬区间的几何和因此给出归一化系数总量
\[
\ll (d/m)\log(dq).
\tag{2}
\]
这条界对原移动端点一致，也容许区间跨过完整周期。

### 支付小 \(d\)，保留真实权

对固定 \(p,q,e_1,\beta\ne0\)，(1) 的 \(e_2\) 相位是常相位乘以
\[
\mathrm e_q\!\left(\frac{\beta w e_1}{c g_*p}\bar e_2\right).
\]
系数为单位。按原低模类固定伴随素数表后，打开真实分支 \(e_2=h_2v\)，其中 \(h_2\) 是 \(X^{.020}<h_2<X^{.030}\) 的真 Vaughan 素数，且 \((h_2,C)=1\)。每个 \(h_2\) 的 \(v\) 读一条实际进程，步长与 \(q\) 互素。素数模完成及 Weil 界给出
\[
\left|\sum_{e_2}\text{原第二侧权}\ \mathrm e_q(\lambda\bar e_2)\right|
\ll X^{.030}\sqrt q\,(\log X)^C .
\]
这里保留 \(\log h_2\)、实际伴随素数倒数权和两侧符号。第一侧 Vaughan 分支与 \(h_2\) 的范围独立且不交。剔除 \(e_2=e_1\) 只移去一个地址。 [Weil 的原始界](https://doi.org/10.1073/pnas.34.5.204)

可以先从实际根和中扣除 \(g_*>X^{.012}\)。因为 \(g_*\mid L_0(e_1,w)\)，且原生分支有 \((w,c)\le X^{.003}\)，枚举 \(w\) 的除子并在实际 \(c\)-进程中计数，给出至多 \(X^{o(1)}(JX^{-.009}+1)\) 个这样的 \(e_1\)。对每个非零仿射值只有 \(O(1)\) 枚原尺度读素因子，故这部分实际根和的代价为 \(VJ^2X^{-.009+o(1)}\)。零值沿用 #948 的单列预算。 [#948 的实际根计数](https://github.com/Samsen879/a303656/pull/948/files)

其余 \(m\gg X^{.3748-.012}\)。将 (2) 和真实 \(e_2\) 完成相乘，再对 \(p,q,e_1,d\) 求和。在 #945 的小指数盒，归一化后的最坏指数为
\[
.8564+.2141+.030+.050
-\bigl(.5256+.2706+.3748-.012\bigr)
=-.0085.
\]
吸收对数和除子预算即得 \(X^{-.005}\)。这支付了 \(d=1\) 及一段增长的混合导子。**非零 \(q\) 频率中 \(d>X^{.050}\) 的部分仍未结清。** [#945 的小指数盒](https://github.com/Samsen879/a303656/pull/945/files)

### 内联精确对照

用 #961 的真实肩部地址检查 \(d=173\mid m\)。两枚第二侧候选都通过原窗与低模门，分别为正号和负号。正号通过完整 \(q\) 根，负号失配。最后两列是实际逆元相位的常数项与 \(\bar e_2\) 系数，取 \(\beta=1\)。

