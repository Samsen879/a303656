# Polynomial-size private orders for actual inert-mask panels

**无条件把可实现的素数数目提高到 \(\Theta(\log\log X/\log\log\log X)\) 的量级。** 具体说，对每个充分大的 \(X\)，取
\[
r=\left\lfloor\frac{\log\log X}{5\log\log\log X}\right\rfloor .
\]
在 \((X,2X)\) 内存在同一个整数 \(n\)，有两条真实平方和锚点及 \(2^r\) 条测试标签。每条测试残余严格为正，在其指定的惰性素数处恰为一阶，在其余选定素数处为单位。选到的素数都不超过 \(r^2\)。这里的“充分大”来自下面的解析估计，本轮没有给出数值起点。

### 如何选出足够多的私有阶因子

对实际阶 \(o_i=\operatorname{ord}_{p_i}(3)\)，映射
\[
E\longmapsto \{i:o_i\mid E\}
\]
实现全部子集，当且仅当每个 \(o_i\) 都不整除其余阶的最小公倍数。必要性看“只漏掉 \(i\)”的子集，充分性取所选阶的最小公倍数。等价地，每个阶需要一个它独占最高幂次的素因子。两两不可整除还不够：实际惰性素数 \(31,131,139\) 的 \(3\) 阶分别是 \(30,65,138\)，但 \(30\mid\operatorname{lcm}(65,138)\)，所以中和第五轴后，无法只激活后两条。

下面给出多项式大小的素数供给。取 \(p\in(x/2,x]\)、\(p\equiv3\pmod{28}\)，并令 \(y=x^{49/100}\)、\(z=x^{13/25}\)。这组素数都有 \(7\) 为二次剩余。由素数定理，
\[
\sum_p\log(p-1)=(1+o(1))\frac{x}{24}.
\]
展开 \(\log(p-1)=\sum_{d\mid p-1}\Lambda(d)\)。对 \((d,28)=1\)，条件 \(p\equiv3\pmod{28}\)、\(p\equiv1\pmod d\) 合成模 \(28d\) 的一个既约类。例外因子 \(2\) 的总贡献是 \(O(x/\log x)\)，而 \(7\nmid p-1\)。

- \(d\le y\) 的贡献为 \((0.49+o(1))x/24\)。这里用 Bombieri–Vinogradov 的既约类最大误差版，两端点 \(x/2,x\) 均可用，且 \(28y\le\sqrt{x}/(\log x)^B\) 对任意固定 \(B\) 最终成立。权 \(\Lambda(d)\le\log x\) 可由对数误差裕量吸收，主项用 \(\sum_{d\le y}\Lambda(d)/\varphi(d)\sim\log y\)。[Bombieri 的原论文](https://doi.org/10.1112/S0025579300005313)
- \(y<d\le z\) 的贡献至多 \((0.25+o(1))x/24\)。对模 \(28d<x\) 用 Brun–Titchmarsh 的全区间上界 \(2x/(\varphi(28d)\log(x/(28d)))\)，相对系数为 \(4(0.52-0.49)/(1-0.52)=0.25\)。[Montgomery–Vaughan 的原论文](https://doi.org/10.1112/S0025579300004708)
- \(d>z\) 的高次素数幂贡献是 \(o(x)\)。用 \(x/d+1\) 计数，再用 \(\sum_{q,\ k\ge2}\log q/q^k<\infty\) 的尾和，高次幂的加一项也是 \(o(x)\)。

因此 \(\gg x/\log x\) 个 \(p\) 有素因子 \(q>z\) 整除 \(p-1\)。如果这个 \(q\) 没进入 \(\operatorname{ord}_p(3)\)，该阶至多为 \(x^{12/25}\)。这类 \(p\) 全部整除 \(\prod_{j\le x^{12/25}}(3^j-1)\)，故只有 \(O(x^{24/25}/\log x)\) 个。剩余的每个 \(q\) 至多对应 \(O(x^{12/25})\) 个 \(p\)，所以可以选出 \(\gg x^{13/25}/\log x\) 个互异的 \(q\)，每个保留一个 \(p\)。

由于 \(q>\sqrt{x}\)，任何一个 \(p-1\) 至多含一个这样的因子。又因为 \(q\le x/2<p_i\)，别的阶提升到模 \(p_i^2\) 时也不会引入这个 \(q\)。取 \(x=r^2\)，最终足够选出 \(r\) 个私有因子。这项选择无需知道 \((3^\ell+1)/4\) 的小因子。

### 同一个真目标为何只需模 \(p^2\)

取 \(t>0\) 为两底数在所有选定 \(p_i\) 上的共同周期的倍数。令
\[
A=3^{t+3}+5^t,\quad B=3^{t+1}+5^{t+2},\quad C=3^{t+3}+5^{t+1}.
\]
设 \(K=1+(B-A)/2\)、\(v=K-u\)、\(f(u)=A+u^2+v^2\)。恒有
\[
f(u)-B=(u-1)^2+(v-1)^2.
\]
模每个 \(p_i\)，有 \(K=1\)、\(C-A=4\)，所以 \(f(u)=C\) 的判别式条件是 \((2u-1)^2=7\)。根是单根，可提升到 \(f(u)\equiv C+p_i\pmod{p_i^2}\)。CRT 只用来选择**同一个坐标参数 \(u\)**。两个锚点残余在这些素数处都是单位。

对每个子集 \(J\)，令
\[
E_J=\operatorname{lcm}_{i\in J}\operatorname{ord}_{p_i^2}(3),\qquad
S_J=3^{t+3+E_J}+5^{t+1+j_J},
\]
空集取 \(E_\varnothing=1\)，并取互异正 \(j_J\)，均为 \(5\) 在模 \(\prod p_i^2\) 下的阶的倍数。入选位置有 \(S_J\equiv C\pmod{p_i^2}\)，所以 \(v_{p_i}(f(u)-S_J)=1\)，包括底数 \(3\) 提升异常的情形。未入选位置的私有因子保证 \(S_J\not\equiv C\pmod{p_i}\)。

令 \(M=\prod p_i^2\)，取 \(H\) 至少为全部偏移、基指数周期和 \(\lceil\log_5(16M)\rceil\) 的最大值，可做到 \(H=O(2^rM)\)。对 \(X\ge5^{4H}\)，在 \(\frac14\log_5 X\) 以下取最大的合法 \(t\)。所有标签小于 \(2\sqrt X\)，且 \(K\le 1+12X^{1/4}\)，故 \(f\) 的最小值小于 \(X\)。从上升支的实根 \(f(u_0)=X\) 往后，长度 \(\sqrt X/8\) 的区间内有 \(X<f(u)<2X\)，且足以容纳一个完整的 \(u\bmod M\) 周期。于是平方坐标和全部测试标签在实际高度上同时成立。由 \(p_i\le r^2\)，可用阈值满足 \(\log\log X_0\le4r\log r+O(r)\)，给出开头的取值。

在这一轴中和模型内，该增长阶也是上限：全部掩码迫使 \(r\) 个互异的私有素因子进入全集行的正偏移。其乘积至少为 \((r+1)!\)，所以实际高度必须满足 \(\log\log n\ge r\log r-O(r)\)。

### 实际整数复验

取 \(p=19,31\)，其阶为 \(18,30\)，模平方的阶为 \(342,930\)。下面用复验所得的坐标类 \(u\equiv332734\pmod{(19\cdot31)^2}\) 构造实际 \(n\)，输出 `246603`。


Run `python3 -B verify.py` for the actual two-square anchors, all finite residue masks, the Hensel calculation for the common integer parameter and the private-order obstruction. The proof's prime-selection threshold is not numerically explicit here because no explicit Bombieri–Vinogradov constants are furnished; the family is unconditional and its \(r\) scaling is a sufficiently large height statement.

To spell out the discarded prime powers in the order selection, their divisor interval \(d>z\) contributes at most \(x\sum_{q^a>z,a\ge2}(\log q)/q^a+O(\sqrt x(\log x)^2)=o(x)\) using the trivial \(x/d+1\) divisor count. The first sum is a tail of a convergent positive series. The remaining contribution comes from primes \(q>z>\sqrt x\), at most one per \(p-1\). If omitted from the exact order, \(\operatorname{ord}_p(3)\le (p-1)/q<x^{12/25}\), and the logarithm of the common product over all possible small orders is \(O(x^{24/25})\). Division by \(\log(x/2)\) gives the exceptional prime count. Each retained \(q\) corresponds to at most \(x/q+1\) original primes, so even after deduplicating \(q\) the count eventually exceeds \(r\) at \(x=r^2\).

For the actual lifted coordinate, \(p\equiv3\bmod28\) makes \((7/p)=1\) by quadratic reciprocity, because \((p/7)=(3/7)=-1\) and both primes are \(3\bmod4\). The displayed quadratic equation has two simple roots, the root choice is made on \(u\) and not on independent label targets, and both anchor differences are \(4\bmod p\) there. The upper-order-of-growth restriction concerns only the axis-neutralization model, where each full mask uses a single positive exponent offset divisible by the selected orders.
