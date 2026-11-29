# Full second-axis capture envelope and a fixed-factor obstruction

**多因子换元的覆盖包络是 \(1\)，但任何固定的因子数上限都留下正比例缺口。** 更精确地说，对任意 \(\varepsilon>0\)，存在一张与 \(X,h\) 无关的有限窗口表，使其去重后的捕获比例满足
\[
 \liminf_{X\to\infty}\inf_{1\le h\le2X}
 \frac{\#\{\text{窗口表捕获的 }X<n\le2X,\ b(n+h)=1\}}
      {B_h(X)}
 \ge 1-\varepsilon,
 \qquad B_h(X)=\sum_{X<n\le2X}b(n+h).
\tag{1}
\]
每个窗口仍只使用**一枚动态分裂素数**，其余素数冻结，并要求实际存在第一轴分裂素数 \(d\mid n\)。这里只允许窗口表随目标 \(\varepsilon\) 改变。

## 有序指数几何

将 \(n+h\) 的素因子按重数降序排列，记指数为 \(x_i=\log p_i/\log X\)。对前 \(r\) 枚记
\[
 s_r=\sum_{i\le r}x_i,\qquad t_r=1-s_r .
\]
若 \(0<t_r<x_r\) 有固定余量，余商至多 \(4X^{t_r}\)，因此小于最后一枚所选素数。这给出唯一的规范分解。选择最大素数 \(p_1\) 为动态素数，冻结 \(p_2,\ldots,p_r\)。若第一轴的指数窗口满足
\[
 t_r<c_0<c_1<\min(x_r,x_1/4),
\tag{2}
\]
则一阶和二阶模数都在允许范围内。可用的第一轴对数宽度为
\[
 \frac12\log\frac{\min(x_r,x_1/4)}{t_r}.
\]

**排除所有更短换元的充分条件**是
\[
 s_{r-1}+x_1/2\le1.
\tag{3}
\]
确实，在至多 \(r-1\) 枚素因子中，不论哪一枚作为动态素数 \(e\)，都有 \(P\sqrt e\le X\)，其中 \(P\) 是所选因子之积。于是 \(X/P<d<\sqrt e\) 为空。这个论证允许从**任意素因子**中选择，并允许按重数选取。若限制为分裂素数，改用分裂因子的降序序列即可得到该受限类的同一大小检验。大小区间非空只说明指数条件通过，实际 \(d\mid n\) 另由阶乘矩控制。

每个 \(r\) 都有同时严格满足 (2) 和 (3) 的正体积区域。例如取
\[
 t=\frac1{64r},\qquad
 x_i=\frac{1-t}{r}+\frac{r+1-2i}{100r^2}\quad(1\le i\le r),
 \qquad (c_0,c_1)=\left(\frac1{32r},\frac1{8r}\right).
\]
这里 \(x_r>x_1/2\)，所以 \(s_{r-1}+x_1/2<1\)。取足够小的固定箱后，换元定理给出正密度，并排除该区域内所有更短的任意素因子换元。

实际换元仍要求所乘的素因子为分裂素数，从而 \(b(Pk)=b(k)\)。对真两平方数，两种排序在任意固定正指数尺度上只差一个零密度集合：惯性素数 \(p>X^\lambda\) 若整除该数，则 \(p^2\) 整除它，故异常数目为 \(O(X^{1-\lambda})\)。同一估计控制有重数的大素因子。这是对真实第二轴的陈述。

## 整数箱测度与覆盖包络

在按 \(x_1>\cdots>x_r>0\) 排序、且 \(0<t_r<x_r\) 的固定紧箱上，前轮换元公式给出真实第二轴的归一化质量
\[
 d\nu_r(\boldsymbol x)
 =2^{-r}\frac{d x_1\cdots d x_r}
               {x_1\cdots x_r\sqrt{1-\sum_i x_i}} .
\tag{4}
\]
这里可用 \((x_2,\ldots,x_r,s_r)\) 的半开箱，坐标变换的 Jacobian 为 \(1\)。有 (2) 的第一轴窗口时，两个阶乘矩相对于同一质量分别为 \(\mu,\mu^2/2\)，其中 \(\mu=\tfrac12\log(c_1/c_0)\)。因此 Cauchy–Schwarz 给出的去重条件捕获率至少为 \(\mu/(1+\mu)\)。

(4) 的整数证明保留了商端点 \((X+h)/P<k\le(2X+h)/P\)。只对动态分裂素数使用 Bombieri–Vinogradov，冻结素数总误差按其倒数积求和。Landau 渐近在固定箱内一致适用，给出余商因子 \((1-s_r)^{-1/2}\)。这一结论和两个矩都一致于 \(1\le h\le2X\)。 [Bombieri，On the large sieve](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0025579300005313) [Landau 渐近及误差](https://arxiv.org/abs/2111.12662)

**为何这些箱的并可以逼近全质量。** 取强度 \(\frac12 e^{-z}\,dz/z\) 的 Poisson 点过程，记降序点为 \(J_r\)，总和为 \(T\)，归一化点为 \(Y_r=J_r/T\)。其 Laplace 变换为 \(\mathbb E e^{-uT}=(1+u)^{-1/2}\)。在 Poisson 插入公式中指定 \(r\) 个点，剩余总和仍有 Gamma\((1/2,1)\) 分布。用总和及 \(r\) 个归一化坐标换元，积分掉总和，得到恰好 (4) 的密度。在 \(1-\sum_{i\le r}Y_i<Y_r\) 的区域，指定点必为最大的 \(r\) 个，因此该密度直接是概率质量。这里只需这些规范箱的匹配。 [Kingman，The Poisson–Dirichlet distribution](https://academic.oup.com/book/52839/chapter-abstract/421888328)

这些点几乎必然满足
\[
 \liminf_{r\to\infty}\frac{\sum_{i>r}Y_i}{Y_r}=0.
\tag{5}
\]
为证此式，在小跳跃上取坐标 \(u=-\log J\)。其强度为 \(\tfrac12 e^{-e^{-u}}du\)，由强度 \(1/2\) 的齐次 Poisson 过程稀释得到。删除点的期望总数有限，所以最终只差有限个点。齐次过程中令到达间隔 \(E_i\) 为独立 \(\operatorname{Exp}(1/2)\)。相对尾和为
\[
 F_r=\sum_{j\ge1}\exp(-E_{r+1}-\cdots-E_{r+j})
     =e^{-E_{r+1}}(1+F_{r+1}).
\]
对任意 \(\zeta>0\)，\(\Pr(F_r<\zeta)>0\)，因为第一间隔可任意长，且独立的后续尾和有有限均值。事件 \(F_r<\zeta\) 无穷次发生有正概率，并且是尾事件，故概率为 \(1\)。再取 \(\zeta\downarrow0\)，得到 (5)。

固定任意 \(M>0\)。由 (5)，几乎每条归一化序列都有某个 \(r\) 满足
\[
 e^{2M}\!\left(1-\sum_{i\le r}Y_i\right)<\min(Y_r,Y_1/4).
\]
按**首次**满足条件的 \(r\) 分割。较早截断的等号边界由 (4) 知道是零测集，因此这些不交区域可由有限个内接箱捕获任意接近 \(1\) 的概率质量。每个箱可选固定 \(c_0,c_1\) 使 (2) 成立且 \(\mu>M\)。有限箱的去重整数计数于是至少取得该总质量的 \(M/(1+M)\)。先选择 \(M\)，再选择有限箱表，最后才令 \(X\to\infty\)，即得 (1)。

## 固定因子数的正缺口

即使允许任意素因子，限制至多 \(R\) 枚且仍要求 \(X/P<d<\sqrt e\)，也会漏掉正比例的真实第二轴点。一个明示下界为
\[
 \kappa_R=
 \frac34\,e^{-\Lambda([1/4,\infty))}
 \frac{\Lambda([1,2])^{R+2}}{(R+2)!}>0,\qquad
 \Lambda(dz)=\frac{e^{-z}}{2z}\,dz .
\]
在上述 Poisson 过程中，要求 \([1,2]\) 恰有 \(R+2\) 个点，\([1/4,\infty)\setminus[1,2]\) 没有点，且低于 \(1/4\) 的点的总和小于 \(1/2\)。最后一项由 Markov 下界为 \(3/4\)，并独立于前两项。这个事件在第 \(R+2\) 个点后有规范截断，但只取前 \(R\) 个时，剩余至少两枚大小不小于 \(1\) 的跳跃，动态跳跃至多 \(2\)。因此 \(s_R+x_1/2<1\) 严格成立。用 (4) 的内接箱转回实际整数，遗漏比例的统一下极限至少为 \(\kappa_R\)。


The order is essential: choose tolerance, then a finite table of strict exponent boxes, and only then let X grow. No shrinking tolerance is claimed. The omitted error scale required by the unrestricted pair problem is smaller. Run `python replay.py` for the independently checked finite transitions, genuine native controls, and strict exponent constructions.
