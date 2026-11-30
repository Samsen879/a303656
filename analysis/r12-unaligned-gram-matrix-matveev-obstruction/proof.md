**把 #685 的高度障碍扩到了非对齐判别域。** 写 \(-\det F=Dd^2>0\)，其中 \(D>1\) 平方自由。对 \(\det C\ne0,\ \|C\|_F\le100,\ D\ne10\)，以下范围在原冻结轨道上均无整数命中：

- **任意 \(D\)**，只要 \(q=79^h<10^8\)，即 \(h\le4\)。
- **任意深度**，只要 \(D\) 模 79 为非零平方，或 \(79\mid D\)。

证明使用两个二次域的固定范数方程和对数线性形式，给出有效界 \(R+Mk<10^{93}\)。原冻结参数已有 \(R>10^{110}\)。[原对齐判别域证书 #685](https://github.com/Samsen879/a303656/pull/685/files)

### 两个二次域的有效比较

记 \(m=R+Mk\)、\(\lambda=(39480499+2496966\sqrt{250})^4\)、\(x=\lambda^m\)。原 Pell 轨道给出精确式
\[
300A=x+x^{-1}+298.
\]
令 \(\Delta=-\det F=Dd^2,\ T=\operatorname{tr}F\)。由秩二方程，若有整数命中，\(V=q^2|\det(z,Fz)|\) 满足
\[
V^2=\Delta A^2-4Tq^2A-16q^4.
\]
因此
\[
Z=\Delta A-2Tq^2,\qquad
\Theta=Z+V\sqrt{\Delta},\qquad
N_{\,\mathbb Q(\sqrt D)/\mathbb Q}(\Theta)=4q^4(T^2+4\Delta)=:N.
\]

取 \(\mathbb Z[\sqrt D]\) 中一个大于 1 的范数一 Pell 单位 \(\epsilon\)，写 \(\Theta=\rho\epsilon^n\)，其中 \(1\le\rho<\epsilon\)。在要排除的大指数范围内，\(\Theta>1\)、\(n\ge0\)，且 \(\bar\rho=N/\rho\)。于是
\[
\Gamma=\frac{150\rho}{\Delta}\epsilon^n\lambda^{-m}-1 .
\]
它非零：否则 \(\lambda^m\) 会属于 \(\mathbb Q(\sqrt D)\cap\mathbb Q(\sqrt{10})=\mathbb Q\)，而它的共轭是不同的 \(\lambda^{-m}\)。另一方面，由 \(\Theta=2Z-N/\Theta\) 得
\[
|\Gamma|\le\frac{299+600|T|q^2+150N}{x}.
\]

在所述 \(q,C\) 范围内，\(\|F\|_F<5\cdot10^{10}\)、\(\Delta<2\cdot10^{21}\)、\(N<10^{55}\)。用 \(\sqrt D\) 的连分数标准状态计数，可以取 \(\log\epsilon<10^{35}\)。三个对数项的高度参数可分别放宽到 \(10^3,10^{36},10^{36}\)，指数上界为 \(200m\)。Matveev 的实数版下界与上式合用，在 \(m\ge10^{93}\) 时会要求
\[
m/2<10^{89}(1+\log(200m)),
\]
该不等式在此范围恒不成立。[Matveev 原论文](https://doi.org/10.1070/IM2000v064n06ABEH000314) · [所用实数版，Theorem 2.1](https://real.mtak.hu/104757/)

跨深度的入口是 \(\Delta+(\det C)^2\equiv0\bmod q\)。若 \(D\) 模 79 为非零平方，两平方型在 79 处各向异性，迫使 \(q\mid(\det C)^2\)。若 \(79\mid D\)，两项的 79 进赋值一奇一偶，同样推出该整除。因此两类都自动满足 \(q\le\|C\|_F^4/4<10^8\)。

### 非对齐原生对照

在原冻结 \(k=47,\ q=79\)，取
\[
C=\begin{pmatrix}-7&5\\6&7\end{pmatrix},
\qquad F=\begin{pmatrix}875&3088\\3088&-400\end{pmatrix}.
\]
这里 \(-\det F=11(12\cdot79)^2\)，而 \(11\equiv13^2\bmod79\)。实际联立方程在 3、31、79 的非奇异初值分别为 \((0,1),(14,24),(7,65)\)。三处均可提升，但上面的有效指数界排除了该矩阵在原轨道上的整数命中。

The continued-fraction state of √D has at most (⌊√D⌋+1)D possible positive pairs (m,d), with m≤√D and d≤D; the convergent for a norm-one unit uses at most twice this period, with coefficients ≤2√D. This gives the stated loose log ε bound. Since 1≤ρ<ε and its conjugate is N/ρ, the height of 150ρ/Δ is bounded by the displayed height budget. Run `python replay.py` for the independent arithmetic identities, the three literal nonsingular local controls, and the explicit terminal numerical comparison.
