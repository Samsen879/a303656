在 \(71/179\bmod216\) 的原始整数窗上，可以构造**任意大的条件均值放大**，并且在每个放大后的实际整数子类中，仍有统一正比例的目标达到放大均值的一半。这一结论同时给出完整局部轮廓的精确条件分布。全投影外的真实方差是否严格为正，以及局部轮廓是否几乎处处为正，仍未判定。

### 任意晚的素数可以精确放大完整轮廓

沿用原 \(U_X\)、真实权重 \(w_X(s)=((2X-s)_+-(X-s)_+)/X\) 和全部 \(3^c+5^d\) 标签重数。记局部极限为 \(m_\infty\)，其均值为 \(\mu=5K/6\)。

取任意有限素数集 \(S\)，其中每个 \(p\equiv11,19\bmod20\)。令
\[
C_S=\{n\equiv0\bmod p\ \text{对所有 }p\in S\},\qquad
H_S=\prod_{p\in S}(1+1/p).
\]
在目标 CRT 概率空间上，令 \(D_S=\mathbb E[m_\infty\mid\text{所有 }S\text{ 外坐标}]\)。则
\[
\boxed{\quad
\mathcal L(m_\infty/H_S\mid C_S)=\mathcal L(D_S).
\quad}
\tag{1}
\]
理由是两条切片的模 \(8\) 门只容许偶数 \(c\)。于是 \(3^c\) 和 \(5^d\) 在这些 \(p\) 下均为非零平方，而 \(-1\) 是非平方，所以 \(p\nmid 3^c+5^d\)。在 \(C_S\) 上，每个标签的局部因子恒为 \(1+1/p\)，包括所有 \(p\) 次幂深度。这是逐标签恒等式，保留共同指数。先在包含 \(S\) 的有限面板上取出这些常数，再用 \(L^2\) 收敛传到 \(C_S\)。对每个固定 \(S\)，限制到该正测度子类是有界算子。

如果 \(S\subset(Y,\infty)\)，前一轮的能量尾给出
\[
W_2\!\left(\mathcal L(m_\infty/H_S\mid C_S),\,\mathcal L(m_\infty)\right)
\le \|D_S-m_\infty\|_2\ll_\rho Y^{-\rho/2},\qquad 0<\rho<1/5.
\tag{2}
\]
这里 \(W_2\) 是二阶 Wasserstein 距离，直接用同一个目标 CRT 地址作耦合。这个界与选了多少个晚素数无关。给定 \(H>1\)，从 \(Y\) 之后依次加素数，首次越过 \(H\) 时停止，便有 \(H\le H_S\le H(1+1/Y)\)。终止性来自模 \(20\) 这两个约化余类的素数倒数和发散。因此 \(m_\infty\) 的本质上确界无穷，且可在任意晚的坐标上得到经缩放后逼近其原分布的条件分布。[Dirichlet 原文英译](https://arxiv.org/abs/0808.1408)

### 实际整数子类中的统一正比例

存在绝对常数 \(B<\infty\)，对两条切片及每个**固定**的 \(S\)，在 \(X<n\le2X\) 的实际目标中有
\[
\mathbb E[U_X\mid C_S]\longrightarrow\mu H_S,\qquad
\limsup_{X\to\infty}\mathbb E[U_X^2\mid C_S]\le B H_S^2.
\tag{3}
\]
第一项由固定模数的真实一阶极限及逐标签常因子得到。第二项的关键是常数 \(B\) 不随 \(S\) 增长，证明如下。

令 \(Q=216\prod_{p\in S}p\)。对异值标签，将两余量同时为正的实际区间从首个有效 \(Q\)-进程点开始，用非负性延至整子类点数 \(N\sim X/Q\)。Nowak 的两条仿射式斜率均为 \(Q\)，行列式为 \(\pm Q(s-t)\)。其统一上界除以 \(N\) 后至多为
\[
\frac{C}{\log N}\prod_{p\mid Q,\ p\equiv3(4)}(1+2/p)\,\Gamma(s-t),\qquad
\Gamma(h)=\prod_{p\mid h,\ p\equiv3(4)}(1+2/p).
\]
原文定理、式 (4.6)–(4.8) 给出的 \(C\) 独立于仿射系数；\(Q\) 的局部因子至多为 \((5/3)H_S^2\)。随 \(X\) 移动的差值完整保留在 \(\Gamma\) 中。[Nowak，原文定理与证明](https://doiserbia.nb.rs/ft.aspx?id=0350-13020591071N#page=2)

以下是一条独立的统一平均界。设 \(L=\log X\)。对于非零 \(|h|\le2X\)，\(p>L\) 的因子乘积为 \(\exp(O(1/\log L))\)，因为此类素因子至多 \(\log(2X)/\log L\) 个。对 \(p\le L,\ p\ne3\) 的因子展开平方自由除子 \(a\)，权为 \(2^{\omega(a)}/a\)。在包含全部原标签的 \(O(L)\times O(L)\) 指数矩形上，固定其余三个指数后，\(a\mid s-t\) 至多允许第一个 \(c\) 落在一个模 \(\operatorname{ord}_a(3)\) 的类。矩形中该条件的比例为
\[
O\!\left(\operatorname{ord}_a(3)^{-1}+L^{-1}\right).
\]
端点项总和为 \(O(L^{-1}(\log(2L))^2)\)，由 Mertens 乘积界得到。阶项可直接求和：若 \(\operatorname{ord}_a(3)\le T\)，则 \(a\mid P_T=\prod_{1\le j\le T}(3^j-1)\)，所以这些 \(a\) 的总权至多
\(\prod_{p\mid P_T}(1+2/p)\ll(\log(2T))^2\)。这里 \(\log P_T=O(T^2)\)，对 \(p\le\log P_T\) 用 Mertens 界，较大素因子用个数界。按阶二进分组，得到 \(\sum_a 2^{\omega(a)}/(a\operatorname{ord}_a(3))<\infty\)。单独付掉 \(p=3\)，即得 \(\sum_{s\ne t}\Gamma(s-t)=O(L^4)\)，含原标签重数。恢复权重只会缩小该上界。等值标签共 \(O(L^2)\) 个有序对：固定两个正指数差后，\(3,5\) 赋值分别唯一确定较小指数。连同对角，这些对由一阶 Landau 上界贡献 \(o(1)\)，其中 \(S\) 固定。代入归一化即得 (3)。

由 Cauchy–Schwarz，从条件一阶矩扣掉阈值以下的至多 \(\mu H_S/2\)，得到
\[
\boxed{\quad
\liminf_{X\to\infty}\Pr\!\left(U_X>\tfrac12\mu H_S\mid C_S\right)
\ge \frac{\mu^2}{4B}>0 .
\quad}
\tag{4}
\]
概率取自原窗与原切片内的实际整数子类。特别地，对任意固定阈值 \(t\)，整个切片的 \(\liminf\Pr(U_X>t)\) 严格正，显式下界为 \(\mu^2/(4B\prod_{p\in S}p)\)，其中先选 \(S\) 使 \(\mu H_S/2>t\)，再令 \(X\to\infty\)。式 (4) 允许进入该比例的 \(X\) 依赖 \(S\)。

式 (1) 对零事件给出的精确结论是
\(\Pr(m_\infty=0\mid C_S)=\Pr(D_S=0)\le\Pr(m_\infty=0)\)。式 (2) 的 \(L^2\) 误差控制正阈值，零点可能是原子，因而无法据此消去零质量。式 (3) 的二阶常数也未匹配 \(\|m_\infty\|_2^2\)。

### 精确复验

这个独立脚本检查 \(11,19\) 的全指数避根、\(7\) 的原生反控，以及 \(X=(2^{22}+1)/2\) 时两条真实子类的加权 Boolean 和。打印的最后一个计数列以 \(2X\) 为分母。

Run `python3 -I -B check.py` for the actual native weighted subgrids and avoidance controls.

实跑输出

```text
11 5 5
19 9 9
71 36575 47 5249451232
179 14003 46 5125491906
240/209 45144 854 21
```
