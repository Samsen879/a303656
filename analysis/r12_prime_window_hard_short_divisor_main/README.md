# The actual prime-window hard short-divisor main term and its complementary remainder

**真实素数窗上的硬短除数和有一个可计算的主项，而且它高于布尔相关的候选主项。** 取 \(D=X^{6/25}\)，硬短和的归一化极限为
\[
\frac{5}{2\sqrt6}\,\alpha E,
\]
其中 \(\alpha E\) 是先前由校准除数模型得到的混合主项。因 \(5/(2\sqrt6)>1\)，若真实 \(V_X\)–\(P_X\) 混合矩确实趋于 \(\alpha E\)，长除数余项就必须提供严格负的主阶补偿。本轮算出了短和及其逐素数窗常数，尚未证明这笔长余项补偿。

### 硬短和定理

保留原来的实际目标窗、模 \(216/7\) 单元及完整 \(3/5\) 标签。记目标点数为 \(N_X\)，\(L=\log X\)。对每对异标签 \(s,t\)，按真实正区写
\[
n=s+9Aqp,\qquad m_t=Aqp+h,\qquad h=(s-t)/9.
\]
其中 \(b(A)=1\)，\(q,p\) 是原内部正区的两枚惰性素数。始终保留原指数门、真实两端点和 \(p\) 的模 \(168\) 单位地址。令 \(\mathcal D\) 为 \(11\) 以上惰性素数生成的整数集，含 \(1\)，并写
\[
S_D(m)=\sum_{\substack{d\mid m,\ d\le D\\d\in\mathcal D}}(-1)^{\Omega(d)}.
\]
将 \(V_XP_X\) 的配对和中 \(b(m_t)\) 换成 \(S_D(m_t)\)，记所得归一化量为 \(\mathcal M^{\rm short}_{X,H}\)。这里先保留 \(I(A)\le H^2\)，其中 \(I(A)\) 是商的完整惰性部分，\(H\) 固定。归一化分母仍为 \(\sqrt2 L N_X\)，分子仍用原权 \(2\log q/L\)。则
\[
\boxed{\displaystyle
\lim_{H\to\infty}\limsup_{X\to\infty}
 \left|\mathcal M^{\rm short}_{X,H}
       -\frac{5}{2\sqrt6}\alpha E\right|=0.}
\]

### 逐窗主项与模数预算

固定 \(A,q,s,t\)，写 \(C=Aq\)。设 \(\rho_\ell(j)\) 为单位类上 \(\ell^j\mid Cp+h\) 的比例，\(\rho_\ell(0)=1\)。若 \(v_\ell(C)\ne v_\ell(h)\)，赋值固定为二者最小值 \(c\)，故 \(\rho_\ell(j)=\mathbf1_{j\le c}\)。若二者同为 \(c\)，则前 \(c\) 层自动命中，其后
\[
\rho_\ell(j)=1/\varphi(\ell^{j-c})\qquad(j>c).
\]
这给出了共根、固定偶赋值和固定奇赋值的真实局部读取。固定奇赋值的真布尔项整窗为零。

可先删去 \(q\mid h\) 的配对。每个非零 \(h\) 只有 \(O(1)\) 个满足 \(q\ge X^{.001}\) 的素因子。按实际 \(q\mid m_s\) 数倍数，再用 \(|S_D(m_t)|\le\tau(m_t)\ll_\varepsilon X^\varepsilon\)，这部分归一化后趋零。余下每个 \(d\le D\) 在模 \(168d\) 上最多给 \(H^2\) 个约化地址，因为 \(I(A)\le H^2\)，且 \(q\nmid h\)。非约化地址无法命中这条窗中的素数，因为 \(p>d\)。

素数窗尺度 \(P\asymp X/(Aq)\gg X^{.501}\)。原两端点均在 \(O(P)\) 内，因此最大端点版 Bombieri–Vinogradov 可统一支付
\[
168D=168X^{.24}\ll P^{1/2}(\log P)^{-B}
\]
中的全部短模数。每个固定窗的总误差为 \(O_{H,B}(P/L^B)\)，无须对标签差假定均匀。外层 \(\sum_{A,q}X/(Aq)\ll X\sqrt L\)，所以此误差在原配对归一化下可忽略。[Bombieri，On the large sieve](https://doi.org/10.1112/S0025579300005313)

短和的逐窗首项等于该模 \(168\) 素数窗的 \(\operatorname{li}\) 主项乘以
\[
\frac{C_*\,\Xi(C,h)}{\sqrt{\log D}},\qquad
C_*=\frac{32K}{21}
\prod_{\ell\ge11,\ \ell\equiv3(4)}
  \left(1-\frac1{\ell(\ell-1)}\right).
\]
这里 \(\Xi\) 是实际局部因子 \(\sum_{j\ge0}(-1)^j\rho_\ell(j)\) 与通用因子 \(1-\ell/(\ell^2-1)\) 之比的乘积。允许 \(\Xi=0\)，误差按绝对量控制。通用 Dirichlet 局部因子为
\[
\frac{1-\ell^{-z}/[\ell(\ell-1)]}{1+\ell^{-1-z}}.
\]
因此已知的带符号惯性调和和经过一个绝对收敛卷积，即给上述 \(C_*\)。固定 \(H\) 时，共因子的移位修正只在有界素数幂上。其余移动修正只会把某个通用因子换成 \(1\)，逆因子的系数非负。若 \(T\) 是这些移动素数的乘积，则 \(\log T=O(L)\)，其卷积质量为 \(O((\log L)^C)\)，归一化对数矩为 \(O(\log L)\)。在卷积变量 \(e>D^{1/2}\) 处，用 \(e^{1/4}\) 作 Rankin 界，绝对质量为 \(D^{-1/8}\exp(O(L^{1/4}))\)。因此硬短和的误差在各真实窗上为 \(O_H(P(\log L)^C/L^{5/2})\)。[Selberg–Delange 方法](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/200/4/114347/remarks-on-the-selberg-delange-method)

同一个逐窗首项若改用斜坡 \(\log(D/d)/\log D\)，分部求和使系数乘 \(2\)。再乘先前模型的校准系数 \(\sqrt{\log D/L}\)，逐窗主项就变为 \(2\sqrt{6/25}\) 倍硬短和。该校准模型在实际 \(L^2\) 中与平方根模型有同一 CRT 极限，因此与完整 \(P_X\) 的混合矩趋于 \(\alpha E\)。先把 \(I(A)\le H^2\) 保留在模型上，再送 \(H\to\infty\) 也得到同一极限。做法是先用固定 CRT 投影逼近校准模型，再用 \(\|P_X[I(A)>H^2]\|_2\le\|P_X\|_2=O(1)\) 支付正交误差，其固定纤维贡献由实际一行计数的 \(O(1/H)\) 首矩尾控制。这给出了定理的两重极限。

### 真实剩余项与有限反控

因为 \(m_t\equiv1\bmod4\)，长项可精确换到互补除子：
\[
b(m_t)-S_D(m_t)
 =\sum_{\substack{e\mid m_t\\e<m_t/D}}
     \chi_4(e)\,\mathbf1_{\{m_t/e\in\mathcal D\}}.
\]
剩下的充分且必要条件是，此式按相同标签、素数窗和权重求和后，归一化极限为
\[
-\left(\frac5{2\sqrt6}-1\right)\alpha E.
\]
换元后的 \(e\) 可到 \(X^{.76}\)，还要保留移动商 \(m_t/e\) 只有惰性素因子的条件。短模素数分布本身只计算了 \(S_D\) 和相同短读取的线性组合。

这一读取限制在**同一个原生素数进程**上已有严格反控。在 \(X=2^{48}\)、\(A=557,\ q=1087,\ s=3206,\ t=62174\) 下，两枚实际素数以下均为 \(127\bmod168\)，且都通过原指数门。两条仿射余量对**所有** \(1<d\le D=2936\)、\(d\in\mathcal D\) 的整除读数都为零，真布尔值却不同。

Replay with `python3 -I -S -B verify.py`.

输出为 `480744040711979 53416004516645 True` 和 `480592990800659 53399221193165 False`。这证明短整除读取无法逐点恢复真布尔门。短和的主阶超额已有独立的实际窗证明，长项是否恰好支付它仍未解决。全程只读。

This exact hard-cut result is a double-limit statement for bounded inert cofactor depth and is not a proof of the full affine-norm main term. The required signed complementary limit has not been paid.
