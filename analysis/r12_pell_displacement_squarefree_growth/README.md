# Prove quantitative square-free displacement growth for simultaneous Pell norms

**固定平方自由类的位移 \(E\) 必须随 Pell 指数近指数增长。** 在原受保护进程上，写 \(E=\kappa u^2\)，其中 \(\kappa\) 平方自由。若 \(t+4,t+9\) 在同一指数 \(m\) 上都有整数坐标，则：

- 对每个固定 \(\kappa\)，在有效可算的阈值之后，\(E\ge \exp(c_\kappa m/\log m)\)，其中 \(c_\kappa>0\) 可计算。这里允许 \(u\) 任意增长。
- 对任意固定 \(A>0\)，若 \(E\le m^A\)，则必有 \(\kappa\gg_A m/(\log m)^3\)，隐含常数依赖原 Pell 单位且可计算。特别地，给定 \(A,\varepsilon>0\)，条件 \(E\le m^A,\ \kappa\le m^{1-\varepsilon}\) 只允许有限个可判的指数。

这排除了整族小平方自由核的位移。它仍允许大平方自由核，也没有产出新的受保护整数坐标。

### 两个二次域给出的增长约束

沿用共同判别式
\[
k^2=E(t+4)-((1-5E)/2)^2,\qquad t=500Z^4+180Z^2.
\]
令 \(L=50Z^2+9\)、\(C_E=125E^2+194E+5\)。由于 \(L^2=5t+81\)，有精确恒等式
\[
20k^2=4EL^2-C_E.
\]
取 \(k\ge0\)，在 \(F=\mathbb Q(\sqrt{5\kappa})\) 中定义
\[
\alpha=2\kappa u L+2k\sqrt{5\kappa}.
\]
则 \(N_{F/\mathbb Q}(\alpha)=\kappa C_E>0\)，两个实共轭都为正。

原保护要求 \(E\equiv1\bmod12\)。这排除 \(\kappa=5\)，因为 \(5u^2\) 模 3 只能为 0 或 2。因此 \(F\) 是实二次域。它与原 Pell 域 \(\mathbb Q(\sqrt D)\) 不同，因为 \(5\kappa\) 为奇数而 \(v_2(D)=3\)。

写 \(Q=\gamma^{4m}\)、\(c=25/(2D)\)，其中 \(\gamma\) 是原单位。Pell 表达式给出
\[
L=cQ+9-2c+c/Q,\qquad \alpha=4\kappa u L-\bar\alpha.
\]
若 \(E>Q\)，已经有更强的指数下界。若 \(E\le Q\)，用 \(\alpha\ge2\kappa u cQ\) 和 \(C_E\le324E^2\) 得
\[
0<\left|\frac{\alpha}{4\kappa u cQ}-1\right|
\le \left(\frac9c+\frac{41}{c^2}\right)Q^{-1}.
\]
严格非零来自两个域的交仅为 \(\mathbb Q\)。若差为零，就会有 \(Q\in F\)，但 \(Q>1\) 且其 Pell 共轭为 \(Q^{-1}\)，故 \(Q\notin\mathbb Q\)。

取 \(F\) 的最小正范数一单位 \(\eta>1\)，选 \(j\ge0\) 使 \(\beta=\alpha\eta^{-j}\) 落在 \([\sqrt{\kappa C_E},\eta\sqrt{\kappa C_E})\)。这样，变量 \(u\) 只进入一个低高度的代数数：
\[
h\!\left(\frac{\beta}{4\kappa uc}\right)
\le \log\eta+\log(900D\kappa^{3/2})+\tfrac32\log E.
\]
指数也受控。由 \(L\le9Q\)、\(u\le Q^{1/2}\)、\(\eta>2\)，有
\[
j\le \frac{\log(36\kappa)+6m\log\gamma}{\log2}.
\]

现在对 \((\beta/(4\kappa uc))\,\eta^j\gamma^{-4m}-1\) 使用次数 4 的实域对数线性型下界。与上面的 \(Q^{-1}\) 上界比较，得到
\[
m\ll
\log\eta\,\bigl(1+\log\eta+\log E\bigr)
\bigl(1+\log(m+\log(36\kappa))\bigr),
\]
常数仅依赖固定的 \(D,\gamma\)，可直接用命题 3.12 计算。固定 \(\kappa\) 时，这给出第一条。对变化的 \(\kappa\)，实二次域类数与调节子界给出 \(\log\eta\le2\sqrt{20\kappa}\log(20\kappa)\)。代入 \(E\le m^A\) 得 \(m\ll_A\kappa(\log m)^3\)。[显式线性型界与调节子界，命题 3.12、引理 3.1](https://arxiv.org/pdf/2310.09704) · [Matveev 原论文](https://www.mathnet.ru/eng/im314)

### 精确算术复验

正控在 \(D=8\) 的 Pell 点 \((y,w)=(3,1)\) 上，有 \(Z=6\)。它复验范数恒等式和 Pell 主项。原受保护进程仍用 \(D=2396217167350200\)。



Replay: `python3 -I -S -B verify.py`.
