# Construct the real Boolean conditional-mean L² martingale

对原生两族 \(d=5,23\)，可以构造一个真正的 \(L^2\) 鞅。它的每一步都是**实际两平方 Boolean 计数在固定同余纤维上的条件均值极限**。其终值有精确的二阶核，而且每个极限均值非零的固定细分都会留下可证的正方差。实际计数是否由这个终值逼近，仍取决于一个独立的二阶矩等式。

### 条件首矩鞅与精确核

固定 \(n\equiv11\bmod216,\ n\equiv a\bmod7\)。取 \(c=c_0+6i\)，其中 \(c_0\in\{4,6,8\}\) 选到两族标签均不读 \(a\bmod7\)，取 \(0\le i<J=\lfloor\log X/(12\log3)\rfloor\)。记真实两平方计数为 \(T_X\)，归一化为 \(U_X=T_X/\sqrt{\log X}\)。若 \(K\) 为 Landau–Ramanujan 常数，则初始均值为
\[
\mu=\lim_X\mathbb E U_X=\frac{32K}{63\log3}.
\]
因为 \(m=(n-s)/9\equiv5\bmod24\) 且 \(7\nmid m\)，每条标签在固定目标单元的首项为 \((64K/21)/\sqrt{\log X}\)。这里用固定模的单位类首项。精化到非单位类时，先剥出模数支撑上的素因子部分，再应用同一单位类首项，倒数尾可求和。标签高度 \(s=O(\sqrt X)\) 保证实际两个商窗端点上的渐近一致。 [两平方 Boolean 指示的扭曲 Euler 积](https://arxiv.org/pdf/2111.12662#page=5)

令 \(\mathcal P=\{p\ge11:p\equiv3\bmod4\}\)。目标 \(N_p\) 在各 \(\mathbb Z_p\) 上取独立 Haar 分布。标签 \(s=3^{c_0}(3^6)^i+5^d\) 使用**同一个** Haar 指数 \(i\in\widehat{\mathbb Z}\) 和均匀 \(d\in\{5,23\}\)。定义
\[
\beta_p(z)=(1+1/p)\mathbf1_{\{v_p(z)\ {\rm 偶}\}},\qquad
\beta_{p,e}=\mathbb E(\beta_p\mid z\bmod p^e).
\]
每个 \(\beta_p\) 的平均为 \(1\)。对 \(Q_j=1512\prod_{p\in\mathcal P,\,p\le j}p^j\)，实际 \(U_X\) 的固定模条件均值逐格趋于
\[
F_j(N)=\mu\,\mathbb E_s
        \prod_{\substack{p\in\mathcal P\\p\le j}}\beta_{p,j}(N_p-s).
\]
这就是鞅。增加新素数时，局部因子的条件平均为 \(1\)；提高已有素数精度时，使用局部条件期望的塔式法则。两步都不拆开标签指数。

对任意差 \(h\in\mathbb Z_p\)，单素数核为
\[
K_p(h)=\mathbb E_z[\beta_p(z)\beta_p(z+h)]
=(1-p^{-2})\sum_{r=0}^{v_p(h)}p^{-r}.
\tag{1}
\]
若 \(h\) 是单位，两条奇赋值禁集互不相交，给出 \(1-p^{-2}\)。若 \(p\mid h\)，按 \(p\nmid z\) 与 \(p\mid z\) 分组，在后一组除以 \(p\) 并翻转两条奇偶条件，得到递推 \(K_p(h)=1-p^{-2}+p^{-1}K_p(h/p)\)。深度 \(e\) 的精确核是
\[
K_{p,e}(h)=(1-p^{-2})\sum_{r=0}^{e}p^{-r}\mathbf1_{p^r\mid h}
             +p^{-e-2}\mathbf1_{p^e\mid h}.
\tag{2}
\]
它等于把 (1) 在 \(h\bmod p^e\) 的 Haar 纤维上取平均。

### \(L^2\) 收敛与终值

设 \(s'\) 为独立复制的**完整标签**。对平方自由或非平方自由的 \(b\)，只要它支撑在 \(\mathcal P\)，固定另一标签和 \(d\) 后，
\[
\mathbb P(b\mid s-s')\le\operatorname{ord}_b(3^6)^{-1}.
\]
因此所需的绝对收敛由
\[
\sum_{\substack{b\ge1\\p\mid b\Rightarrow p\in\mathcal P}}
 \frac1{b\,\operatorname{ord}_b(3^6)}<\infty
\]
给出。具体地，阶至多 \(2^u\) 的 \(b\) 都整除 \(\prod_{1\le r\le2^u}(3^{6r}-1)\)。该积对数为 \(O(4^u)\)，其惯性素因子上的 Euler 倒数积为 \(O(\sqrt{u+1})\)。再按阶分二进段求和。这个论证支付了**全部素数幂**。 [算术级数中的 Mertens 乘积](https://doi.org/10.1016/j.jnt.2006.12.015)

所以 \(F_j\) 几乎处处及在 \(L^2\) 中收敛，终值满足
\[
\boxed{\displaystyle
\mathbb E F_\infty^2
=\mu^2\prod_{p\in\mathcal P}(1-p^{-2})
  \sum_{\substack{b\ge1\\p\mid b\Rightarrow p\in\mathcal P}}
  \frac{\mathbb P(b\mid s-s')}{b}.}
\tag{3}
\]
式 (3) 的概率使用联合阶。若只揭示 \(p\le Y\) 的完整 \(p\)-进坐标，遗漏平方能量至多 \(O(\sqrt{\log\log Y}/\log Y)\)，因为含某个 \(p>Y\) 的除子，其阶至少为常数乘 \(\log Y\)，可用同一二进尾和。将已揭示坐标再截到深度 \(e\)，额外平方误差至多 \(O(\sqrt{\log Y}\sum_{p\le Y,\,p\in\mathcal P}p^{-e})\)。每个局部投影只在零余类上有误差，乘积能量可逐素数相减后用 Jensen 上界。

### 实际窗口的固定模方差障碍

对任何固定精化类 \(\mathcal C\)，记其极限均值为 \(\mu_\mathcal C\)。若遗漏的惯性素数 \(p\) 满足 \(p\equiv11,19\bmod20\)，则 \(5\) 是平方模 \(p\)。两项 \(3^c,5^d\) 都是非零平方，故所有原生标签 \(s\not\equiv0\bmod p\)。于是新增条件 \(n\equiv0\bmod p\) 把真实首矩乘以 \(1+1/p\)，任意旧标签权重均适用。

在该细分内，函数 \(p\mathbf1_{\{n\equiv0\bmod p\}}-1\) 的极限平方范数为 \(p-1\)，与归一化计数的极限内积为 \(\mu_\mathcal C/p\)。对不同遗漏素数，这些函数在真实固定 CRT 窗的极限中正交。因此
\[
\boxed{\displaystyle
\liminf_X\operatorname{Var}_{\mathcal C}(U_X)
\ge \mu_\mathcal C^2
\sum_{\substack{p\ {\rm 遗漏}\\p\equiv11,19\ (20)}}
\frac1{p^2(p-1)}.}
\]
可先对任一有限素数集作实际窗投影，再取上确界。这也证明 \(F_\infty\) 非退化。进一步固定这些素数的目标全为零，条件均值乘以 \(\prod_p(1+1/p)\)，可超过任意常数，故 \(F_\infty\) 的本质上界无穷。

尚缺的实际计数接口可以精确写出：
\[
\lim_{j\to\infty}\limsup_X
\mathbb E\bigl|U_X-\mathbb E(U_X\mid n\bmod Q_j)\bigr|^2
=\limsup_X\mathbb E U_X^2-\mathbb E F_\infty^2.
\]
这是实际窗口上的正交投影恒等式和固定模极限。本文计算了右侧第二项，第一项仍需真实双标签相关。鞅收敛没有给出这个差为零。

### 共享阶复验

在 \(a=2,c_0=4\) 上，模 \(19,127\) 的 \(c\) 轴读阶为 \(3,21\)，共享坐标。深度一的联合核期望为 \(1737415747/1711835286\)，比两个单行核期望的乘积大 \(1/168021\)。

Replay: `python3 -I -S -B verify.py`.

实跑得到 `1737415747/1711835286 1/168021`。该差直接核对了 (3) 为什么需要真实标签差，不能将各素数的标签碰撞概率分别相乘。
