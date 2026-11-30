# Prove weighted bad-fiber summability for the actual retained Haar process

对真实随机目标，可以证明**低质量纤维的加权概率可求和**。在原目标律下，归一化旧质量过一个明确门槛时，甚至可以证明“实际新目标撞上高原子纤维”的概率可求和。两条结论都保留原生共享指数。门槛以下的历史仍需单独控制。

### 真实后验的平均纤维界

沿用种子 `566731091`、相位 \((0,5)\) 和父纤维 \(u=315i,\ v=5j\)。固定任一有正活质量的有限目标前缀，记其活质量为 \(s_0\)。用 \(\mathbb P\) 表示其后各目标余数独立均匀的原目标律。指数仍是一对共享 Haar 指数。

在新行 \(p\) 揭示前，令
\[
\Delta_p=\prod_{\text{固定前缀之后、}p\text{之前的行 }q}(1-1/q),
\qquad
F_{p-}=\frac{\text{全部旧行的活质量}}{s_0\Delta_p}.
\]
把新读盒 \((i\bmod A_p,j\bmod B_p)\) 与其余 CRT 坐标分开。令 \(m_p(z)\) 是补坐标 \(z\) 的纤维内、通过**全部旧行**的比例。令 \(B_p(\tau)\) 为真实旧后验落在 \(0<m_p(z)\le\tau\) 的概率，旧活质量为零时定义为零。则有精确恒等式
\[
\boxed{\displaystyle
\mathbb E_{\mathbb P}\!\left[F_{p-}B_p(\tau)\right]
=\frac{1}{s_0\Delta_p}\,
  \mathbb E_{\mathbb P}\!\int m_p(z)\mathbf1_{\{0<m_p(z)\le\tau\}}\,dz
\le\frac{\tau}{s_0\Delta_p}.}
\tag{1}
\]
证明只需注意，后验在补坐标 \(z\) 的密度为 \(m_p(z)/\int m_p\)。乘回 \(F_{p-}\) 恰好消掉全局后验分母。式中仍是 literal 旧活集，未把各行的指数命中事件拆成独立事件。

也可把左侧读成另一种概率律。先从固定前缀的活集选一对指数，再为每个新行从避开这对指数读数的余数中均匀取目标。这个律在旧目标历史上的似然比恰为 \(F_{p-}\)，条件于该历史时，所选指数正是实际旧后验。因此 (1) 控制该律下同一对指数落入坏纤维的概率。**似然比可能趋零，故该结论本身不能消掉原目标律的零极限事件。**

### 求和规模与原目标律下的结论

取 \(D_p=\max(\operatorname{ord}_p3^{630},\operatorname{ord}_p5^{90})\)。对固定 \(0<\gamma<1\)，取 \(\tau_p=D_p^{-\gamma}\)。实际激活点至多为 \(p^2\)，故由 Chebyshev 界及分部求和，\(\Delta_p^{-1}\ll(\log p)^C\) 对某个绝对常数 \(C\) 成立。上一轮的实际阶计数给出
\[
\sum_{X<p\le2X}D_p^{-\gamma}
\ll_\gamma X^{1-\gamma/2}/\log X.
\]
于是，对任意 \(0\le\beta<\gamma/2\)，(1) 蕴含
\[
\boxed{\displaystyle
\sum_p \frac1p\,\mathbb E_{\mathbb P}
 \left[\mathbf1_{\{F_{p-}\ge p^{-\beta}\}}\,
       B_p(D_p^{-\gamma})\right]<\infty .}
\tag{2}
\]
每个二进段的贡献为 \(O(X^{\beta-\gamma/2}(\log X)^{C-1})\)。和覆盖完整行族，次序仍取实际释放次序。

(2) 还给出一个**不带 \(1/p\) 权的实际事件概率和**。在每步按旧后验抽取补坐标，抽样在给定旧历史后独立于新目标。给定纤维，只有至多 \(1/\theta\) 个目标能命中其中至少 \(\theta\) 的活质量。对大 \(p\)，若 \(m_p(z)>D_p^{-\gamma}\)，实际较长轴的单射性使最大命中率至多 \(D_p^{-(1-\gamma)}<\theta\)。因此对每个固定 \(\theta>0\)，在 \(F_{p-}\ge p^{-\beta}\) 的步上，**实际共同目标命中所抽纤维至少 \(\theta\) 活质量的事件只发生有限次**，几乎处处成立于原目标律。

同一个阶预算还能直接控制全后验。对每个 \(0\le\beta<1/2\)，在 \(F_{p-}\ge p^{-\beta}\) 时，
\[
\max_t w_p(t)\le \frac{p^\beta}{s_0\Delta_p D_p}.
\]
将实际相对增量 \((1-w_p(N_p))/(1-1/p)-1\) 乘以这个门的指示函数。它是均值为零的鞅差，条件二阶矩至多常数乘 \(\max_t w_p(t)/p\)。上述阶计数使其期望二阶矩可求和，故截取后的增量和与平方和分别收敛。若门最终一直开启，取对数便得 \(F_\infty>0\)。等价地，**在原目标律的零极限事件上，对每个固定 \(\beta<1/2\)，必有无穷多个实际释放步满足 \(F_{p-}<p^{-\beta}\)**。这并未排除这些低质量路径。

### 原生复验

取 \(199\) 释放前完整面板，固定所有不读模 \(11\) 的旧行于保留锚点的目标，仅让 \(23,67\) 随机。模 \(11\) 盒的 \(1541\) 个旧目标对中，恰有一个留下少于 \(105\) 格，实际留下 \(100\) 格。故坏纤维在原目标律下的概率为 \(1/1541\)，在按活质量加权的目标律下为 \(100/175692=25/43923\)。后一分母正好为 \(121\cdot22\cdot66\)。



Replay: `python3 -I -S -B verify.py`. The actual random target measure and the tilted one are explicitly separated; no unconditional positivity claim.
