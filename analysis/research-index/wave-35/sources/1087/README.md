**真实共享指数后验可以支付停时账。** 从精度截止 \(Y\) 开始，在当前质量仍至少为 \(\varepsilon\) 的步骤中，遇到一个可能使质量跌去一半的行，其概率为 \(O(\varepsilon^{-2}Y^{-5/2})\)。从质量至少 \(2\varepsilon\) 开始，多步累积跌破 \(\varepsilon\) 的概率为 \(O(\varepsilon^{-2}Y^{-3/2})\)。两项都是对真实局部目标分布的平均界。尚缺的是证明足够多的目标能以所需质量进入这段尾链。 [#1084 的混合轮廓](https://github.com/Samsen879/a303656/pull/1084) · [#1085 的标记阶数界](https://github.com/Samsen879/a303656/pull/1085)

### 删行碰撞矩

固定 \(r=10\) 或 \(14\bmod24\)。初始质量 \(M_0=F_Y\) 已读取所有惯性素数的模 \(p\) 坐标，并在 \(p\le Y\) 读取完整赋值。随后按确定次序对 \(p>Y\) 逐行揭露高位，记揭露前后的质量为 \(M_-,M_+\)。

在读 \(p\) 前，把该行暂移除。记剩余权的总质量为 \(H_p\)，其中命中 \(\lambda\equiv N_p\bmod p\) 的绝对质量为 \(A_p\)。令 \(a_p=A_p/H_p\)，并记单位部分的贡献为 \(U_p=(1+1/p)(H_p-A_p)\)。则
\[
M_-=U_p+A_p/p,\qquad M_+=U_p+D_p,\qquad
\mathbb E_-(D_p)=A_p/p,\quad
\operatorname{Var}_-(D_p)\le A_p^2/p.
\tag{1}
\]
这里 \(\mathbb E_-\) 保留完整的已读历史。方差界来自 \(0\le D_p\le(1+1/p)A_p\)。尤其是，单步向下的最大损失为 \(A_p/p\)。

令 \(t_p=\operatorname{ord}_p(3)\)。有一致的真实后验碰撞界
\[
\mathbb E A_p^2\ll \frac{\log(2t_p)}{p\,t_p}.
\tag{2}
\]
证明先截成有限面板。删掉 \(p\) 行后，其余权与**目标** \(N_p\) 独立。复制两对指数并平均 \(N_p\bmod p\)，得到 \(p^{-1}\mathbf1_{p\mid\lambda-\lambda'}\)。其他行的二点因子至多 \(1+q^{-1}\mathbf1_{q\mid\lambda-\lambda'}\)，无论该行读模 \(q\) 还是完整赋值。展开这些因子，指定 \(p\) 的碰撞预算为 \(O(\log(2t_p)/t_p)\)。这一步固定其余三个指数后用真实 \(\operatorname{ord}_{pd}(3)\)，所以保留了共享周期。有限面板的界一致，可用 \(L^2\) 极限定义删行质量和命中质量。停止门可能依赖 \(N_p\)，因此先对未截断的 \(A_p^2\) 证明 (2)，再用非负性支付带门的量。

对 \(s=0,1,2\)，按 \(p\) 的二进区间求和给出
\[
\sum_{p>Y}p^{-s}\mathbb E A_p^2\ll Y^{-s-1/2}.
\tag{3}
\]
其中每个 \(P<p\le2P\) 上，\(\sum \log(2t_p)/t_p\ll\sqrt P\)。小阶部分用阶至多 \(D\) 的这些素数的乘积整除 \(\prod_{j\le D}(3^j-1)\)，在 \(D=\sqrt P\) 分段，大阶部分用 Chebyshev 素数计数界。

### 三种停时预算

对 \(0<\delta\le1/2\)，在 \(M_-\ge\varepsilon\) 时若 \(a_p\ge1-\delta\)，则
\[
A_p\ge\frac{(1-\delta)\varepsilon}{\delta+1/p}.
\]
这是因为 \(M_-/H_p=1-a_p+1/p\)。于是由 (3)
\[
\mathbb P\bigl(\exists p>Y:\ M_-\ge\varepsilon,\ a_p\ge1-\delta\bigr)
\ll \varepsilon^{-2}\bigl(\delta^2Y^{-1/2}+Y^{-5/2}\bigr).
\tag{4}
\]

更直接的检测门是 \(U_p<M_-/2\)。如果此门触发且 \(M_-\ge\varepsilon\)，则 \(A_p>p\varepsilon/2\)。因此
\[
\mathbb P\bigl(\exists p>Y:\ M_-\ge\varepsilon,\ U_p<M_-/2\bigr)
\ll\varepsilon^{-2}Y^{-5/2}.
\tag{5}
\]
未触发时，无论高位是什么，都有 \(M_+\ge M_-/2\)。

多步下降则由 (1) 的停时平方变差支付。以 \(F_Y\ge2\varepsilon\) 为起始门，在首次跌破 \(\varepsilon\) 后停止。由鞅平方增量正交性和 (3)，
\[
\mathbb P\bigl(F_Y\ge2\varepsilon,\ \inf_{j\ge0}M_j<\varepsilon\bigr)
\ll\varepsilon^{-2}Y^{-3/2}.
\tag{6}
\]
证明先停在有限步。命中时从起始质量至少下降 \(\varepsilon\)，而停止后的平方增量总期望至多 \(\sum_{p>Y}\mathbb E A_p^2/p\)。然后令步数趋于无穷。

倒数也能在同一链中迭代。若 \(M_-\ge\varepsilon\) 且 \(U_p\ge M_-/2\)，由 (1) 及倒数的精确二阶余项，
\[
\mathbb E_-\!\left(\frac1{M_+}\right)-\frac1{M_-}
\le \frac{2A_p^2}{pM_-^3}.
\]
因此从 \(F_Y\ge2\varepsilon\) 启动，在危险行**之前**或低质量命中**之后**停止，停止倒数的期望至多为初始倒数期望加 \(O(\varepsilon^{-3}Y^{-3/2})\)。这个停法保留低质量命中本身，且其安全步的落点总质量至少 \(\varepsilon/2\)。

### 还差的检测引理

取 \(\varepsilon=Y^{-1/4}\)。已进入 \(F_Y\ge2Y^{-1/4}\) 的目标中，按原目标概率计，尾链跌破 \(Y^{-1/4}\) 的质量为 \(O(Y^{-1})\)，可能发生单步折半的危险行质量为 \(O(Y^{-2})\)。所以仍差一个**进入门**，例如证明
\[
\mathbb P_r(F_Y<2Y^{-1/4})\longrightarrow0.
\]
也可以用较弱的逐目标检测。由 (6) 在 \(Y=2^j\) 求和，任意固定 \(0<\beta<3/4\) 都满足
\[
F_{\rm full}=0
\quad\Longrightarrow\quad
2^{j\beta} F_{2^j}\longrightarrow0
\qquad\text{几乎处处}.
\]
这里对任意正有理倍数的 \(2^{-j\beta}\) 应用 Borel–Cantelli。故只要证明几乎每个真实目标在无限多个二进截止上达到某个目标相关的正倍数 \(2^{-j\beta}\)，就能排除全轮廓为零。#1084 的固定低核心正性尚未提供这条检测引理。

### 原生共享周期复验

复验在保留 \(c\) 奇、\(d\) 依切片取奇偶的原生支上，先读 \(q\bmod q\) 的目标，再将 \(7\) 提升到 \(49\)。共同的二进、三进权已约去。\(q=11\) 的指数周期在固定奇偶后与模 \(49\) 读数分离，给出真正的独立控制。\(q=19\) 共享三因子，两切片的原生碰撞矩都严格高于把同样边际独立化所得的值。


`python3 -I -S -B replay.py` independently checks conditional moments on native and separated shared-period panels.
