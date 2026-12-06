# A true moving split-carrier band with a shared-order saving

Follows [#808](https://github.com/Samsen879/a303656/pull/808). This bounds only moving prime split carriers with the stated order condition and offsets. The original true Boolean axes and labels are used, not the rearrangement in #810. In the energy estimate one may restrict the target to the original active 2/3 mask: that mask's Fourier translations permute the old-Q-compatible carrier calculation, or the same finite old Q coordinates can be estimated separately. The full far-grid sum remains open.

**移动分裂素数载频上，可以用真实标签的乘法阶节省控制一条更远的频带。** 取 \(\ell\asymp L^{1/12}\)、\(\ell\equiv1\bmod4\)、\(\operatorname{ord}_\ell(81)\ge\ell^{1/3}\)，其中 \(L=\log X\)。围绕这些载频，原硬权 Boolean 配对在偏移 \(L^{1/8}<|j|\le L^{11/60}\) 内合计为 \(o(1)\)。这一结论使用真实排序、共享指数和两个实际窗口端点。它只支付指定频带，#553 的 \(\pi/2\) 上界未变。

## 定理与归一化

沿用 #553 的有序标签及重数。令 \(X=432Z,\ M=L^2/(\log3\log5)\)。原切换带仍是 \(X^{2/3}<p\le X^{3/4}\)，源权仍是 \(b(u/p)\log p/L\)。固定旧中心化模 \(Q\)，完整增长面板为 \(R\)。共同区间 \(I=(X/4,X/2]\) 补零至长度 \(N\)，其中 \(R\mid N\)。Fourier 变换不除以 \(N\)。[ #553 的真实标签、窗口和归一化](https://github.com/Samsen879/a303656/pull/553/files)

更一般地，固定 \(0<\sigma\le1/3\)，令 \(V=L^\sigma\)，取
\[
\mathcal P_V=\{\ell\in[V/2,V]:\ell\text{ 为素数},\
              \ell\equiv1\bmod4,\ \operatorname{ord}_\ell(81)\ge\ell^{1/3}\}.
\]
对频率集合
\[
\mathcal S=\left\{aN/\ell+j\bmod N:
 \ell\in\mathcal P_V,\ 1\le a<\ell,\
 L^{1/8}<|j|\le H\right\},
\]
存在绝对 \(\gamma>0\)，使得对 \(L^{1/8}<H\le L^{1/4}\)，有
\[
\boxed{\displaystyle
\left|\frac{L}{2ZM^2N}
  \sum_{\nu\in\mathcal S}
       \overline{\widehat b_I(\nu)}\,\widehat K_I(\nu)\right|
\ll_Q H^2 L^{-2(1-\sigma)/5-\sigma\gamma}
       +\frac{\log(2L)}{\sqrt L}.}
\tag{1}
\]
\(K_I\) 是按**原真实活跃窗**中心化后的有符号核。每个 \(\ell\le V\) 都整除 \(R\)，故 \(aN/\ell\) 是完整面板网格点，而 \(0<|j|\ll N/R\) 确保所估频率全在面板外。不同载频之差至少 \(N/R\)，这些偏移不会重复计数。

这是一族无条件存在的移动载频。若 \(\ell\in[V/2,V]\) 且阶小于 \(\ell^{1/3}\)，则 \(\ell\) 整除 \(\prod_{1\le j\le V^{1/3}}(81^j-1)\)。该乘积对数为 \(O(V^{2/3})\)，故坏素数只有 \(O(V^{2/3}/\log V)\) 枚。素数进程定理遂给出 \(|\mathcal P_V|\sim V/(4\log V)\)。

## 耦合标签如何给出节省

先按已核算的窗口压缩，将 \(K_I\) 换成各相位的真实源 \(f_r=(1-P_Q^I)A_r\) 与三角标签乘子 \(H_r\) 的卷积。大标签、同轴、等值标签对及小标签的两端位移，合计在 (1) 的归一化下付 \(O_Q(\log(2L)/\sqrt L)\)。中心化在原窗执行，因此原 \(u\le0\) 行的负权仍计入该误差。

在 \(a/\ell\) 处，固定较大标签 \(t\) 及较小标签的 \(5\) 幂指数，只让其 \(3\) 幂指数变化。模 \(16\) 同支撑条件将该指数限制在一个模 \(4\) 类，实际指数相位于是读 \(c_0+4i\)，底数确为 \(81\)。严格不等式 \(s<t\) 与普通高度截止给出一个字面的指数区间。同轴排除最多留一个孔，或者删掉整行。这个步骤保持了 \(t\bmod432\)、共享标签及原排序，没有引入素数行独立假设。

设 \(d=\operatorname{ord}_\ell(81)\)。Bourgain–Glibichuk–Konyagin 的子群指数和定理对 \(d\ge\ell^{1/3}\) 给出完整周期界 \(O(d\ell^{-\gamma})\)，对非零加性频率一致。每个不完整尾直接付 \(O(\ell)\)。固定另外三个指数后求和，得到
\[
|H_r(a/\ell)|\ll M^2\bigl(\ell^{-\gamma}+\ell/L\bigr).
\]
移到 \(a/\ell+j/N\) 再付 \(O(M^2H/L^3)\)，因为保留下来的普通标签差至多 \(X/L^3\)。缩小绝对常数 \(\gamma\) 如有需要，以上给出 \(\sup_{\nu\in\mathcal S}|H_r(\nu)|\ll M^2L^{-\sigma\gamma}\)。[Bourgain–Glibichuk–Konyagin 的原论文](https://www.cambridge.org/core/journals/journal-of-the-london-mathematical-society/article/abs/estimates-for-the-number-of-sums-and-products-and-for-exponential-sums-in-fields-of-prime-order/8241A5A73C7EBEB2B43CE669C54F75F9) [子群定理的明确表述，Kowalski 定理 1.1](https://arxiv.org/abs/2401.04756)

## 传到两条真实 Boolean 轴

使用辅助模 \(R_0=\operatorname{lcm}(Q,\prod_{\ell\in\mathcal P_V}\ell)\)。它整除 \(R\)，且 \(\log R_0=O_Q(V)\)。它不是新的投影截止，只用于同时核算这批载频。对真实 \(b_I\) 与每条 \(f_r\)，减去 \(R_0\)-周期首项。原窗口的两个前缀分别计数，商轴保留每个素数的原对数权。非单位类先精确移去强制因子，最短缩放商长仍为 \(X^{1/4-o(1)}\)。于是纤维前缀误差至多
\[
O_Q\!\left(\frac{X}{R_0\sqrt L}\,L^{-(1-\sigma)/5}\right).
\]
这里新增坐标全是分裂素数，首项在这些坐标上恒定，所以前缀界没有增长的惯性 Euler 损失。旧 \(Q\) 的有限非单位类只贡献固定常数。 [Balog–Wooley，引理 2.1 的统一进程误差](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

对每条纤维先减实际均值，将其 Fourier 变换写成前缀变换乘 \(1-e(-j/(N/R_0))\)。对偏移和载频各用一次 Plancherel，两条真实轴分别有
\[
\sum_{\nu\in\mathcal S}|\widehat g(\nu)|^2
\ll_Q \frac{X^2}{L}\,H^2 L^{-2(1-\sigma)/5}.
\]
乘上真实标签的 \(M^2L^{-\sigma\gamma}\) 界，再用双轴 Cauchy–Schwarz 和原归一化，即得 (1)。在 \(\sigma=1/12,\ H=L^{11/60}\) 处，单靠这里的进程误差只给 \(O(1)\)。实际排序标签贡献的 \(L^{-\gamma/12}\) 才给出 \(o(1)\)。

## 精确复验

下面核对真实标签排序和“固定另外三个指数”的区间读法，并核对原窗中一个实际商命中。模 \(73\) 的阶很小，作为阶门的反控；模 \(97\) 通过该门。有限复验不用于推断指数和的渐近大小。

```python
from collections import Counter
from math import isqrt

X = 442368
cut = X//8                           # 有限复验用的实际标签高度
C = [(c,3**c) for c in range(3,21,2) if 3**c<=cut]
D = [(d,5**d) for d in range(1,21,2) if 5**d<=cut]
tags = [(c,d,x+y) for c,x in C for d,y in D if x+y<=cut]

for ell in (73,97):
    d,z = 1,81%ell
    while z != 1:
        d += 1
        z = z*81%ell
    direct,interval = Counter(),Counter()
    for c,d0,t in tags:
        if t%432 != 368:
            continue
        for c1,d1,s in tags:
            if s<t and s%16==t%16 and c1!=c and d1!=d0:
                direct[((t-s)//4)%ell] += 2
        for d1,y in D:
            if d1==d0:
                continue
            for c1,x in C:
                if x+y>=t:
                    break
                if c1!=c and (x+y)%16==t%16:
                    interval[((t-x-y)//4)%ell] += 2
    assert direct == interval
    print(ell,d,len(tags),sum(direct.values()),
          sum(a*n for a,n in direct.items()))

p = 5881
assert p%4==1 and X**2<p**3 and p**4<=X**3
assert all(p%d for d in range(2,isqrt(p)+1))
hits = [(k,p*k) for k in range(1,X//(2*p)+1)
        if X//4<p*k and p*k%108==((4-368)//4)%108
        and any(isqrt(k-a*a)**2==k-a*a for a in range(isqrt(k)+1))]
print(hits)
```

```text
73 3 12 10 276
97 12 12 10 684
[(29, 170549)]
```

余下的实际带权配对仍包括其他载频和更远偏移。式 (1) 只扣除已证明节省的移动分裂素数频带，没有把这部分当成完整 Boolean 余项。
