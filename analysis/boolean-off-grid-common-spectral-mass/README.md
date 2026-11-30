# Previously covered grid bands contain a vanishing share of two-axis common mass

Follows [#808](https://github.com/Samsen879/a303656/pull/808), [#813](https://github.com/Samsen879/a303656/pull/813), and [#815](https://github.com/Samsen879/a303656/pull/815). This is genuine original-weight common absolute spectral mass **before** the label multiplier, not a lower bound on the fully coupled or signed residual. The identity is exact for padded-space centering and uses a negligible correction for the original zero-padded centered axis.

**已控制的载频族在两条真实轴的共同 Fourier 质量中只占 \(O_Q(L^{-1/60}\log L)\)。** 这个界甚至适用于完整面板网格两侧、宽度 \(L^{3/8}\) 的全部频带，因而包含此前的移动分裂素数族和 \(5\)-幂复合族。证明使用原布尔值与原 \(\log p/L\) 权，没有重排整数地址。这是对覆盖程度的定量限制。乘上真实标签指数和之后的质量以及最终有符号余项仍待估计，#553 的 \(\pi/2\) 上界未变。

## 两条真实轴的共同质量

沿用 \(X=432Z,\ L=\log X,\ M=L^2/(\log3\log5)\)，固定旧中心化模 \(Q\)，完整素数幂面板取 \(R=\operatorname{lcm}(Q,\operatorname{lcm}(1,\ldots,\lfloor L^{1/3}\rfloor)^2)\)。在共同窗 \(I=(X/4,X/2]\) 补零至 \(N=R\lceil |I|/R\rceil\)，令 \(T=N/R\)。\(B_I\) 是目标两平方布尔值在活跃类 \(w\equiv1\bmod4,\ w\equiv2\bmod3\) 上的限制。对一个固定活跃相位 \(r\)，\(A_r\) 是原 \(X^{2/3}<p\le X^{3/4}\) 带的源，逐项权为 \(b(u/p)\log p/L\)，令 \(f_r=(1-P_Q^I)A_r\)。原真实窗口到共同窗的边界误差仍按上一轮单独记账。 [#553 的活跃进程、原窗和归一化](https://github.com/Samsen879/a303656/pull/553/files)

定义原权共同谱质量
\[
W_r(S)=\frac1N\sum_{\nu\in S}
       \big|\overline{\widehat B_I(\nu)}\,\widehat f_r(\nu)\big|,
\qquad
\mathcal G_R=\{kT:0\le k<R\}.
\]
取 \(\mathcal S_H=\{kT+j:0\le k<R,\ 0<|j|\le H\}\)。则
\[
\boxed{\begin{aligned}
W_r(\mathcal G_R^c)&\asymp_Q X/\sqrt L,\\
\frac{W_r(\mathcal S_H)}{W_r(\mathcal G_R^c)}
&\ll_Q H^2 L^{-23/30}\log(2L),\qquad 1\le H<T/2.
\end{aligned}}
\tag{1}
\]
特别地，取 \(H=L^{3/8}\) 给出 \(O_Q(L^{-1/60}\log L)\)。若围绕完整网格的频带要覆盖固定正比例的这项共同质量，宽度至少须达到 \(L^{23/60}/\sqrt{\log L}\) 的量级。这是必要条件。

**下界来自原生权。** 在补齐空间上令 \(P_R\) 为完整实际余类投影，令 \(f_r^*=(1-P_Q)A_r\) 在补齐后中心化。与先中心化再补零的 \(f_r\) 相比，仅差补位和纤维分母修正，二范数为 \(O_Q(\sqrt R)\)。在以下频谱尺度上用 Cauchy–Schwarz 支付该差。\(Q\mid R\)，且 \(A_r\) 的每个正权都落在 \(B_I=1\) 的位置，因为分裂素数 \(p\) 保留两平方性。因此
\[
\begin{aligned}
\frac1N\sum_{\nu\notin\mathcal G_R}
  \overline{\widehat B_I(\nu)}\,\widehat f_r^*(\nu)
&=\langle B_I,(1-P_R)A_r\rangle\\
&=\sum_{u\in I} A_r(u)\bigl(1-P_RB_I(u)\bigr).
\end{aligned}
\tag{2}
\]
这里利用的是两条真实数组在同一坐标上的支撑关系。式 (2) 不向标签对和加入 \(h=0\) 项。

均匀进程上界给出 \(\sup_{\operatorname{supp} A_r} P_R B_I\ll_Q \log(2L)/\sqrt L=o(1)\)。固定模的原商计数给出 \(\sum A_r\sim K_{\rm LR}JX/(162\sqrt L)\)，其中 \(J=1/\sqrt3-1/2\)。于是 (2) 为 \(\asymp X/\sqrt L\)。上界由 \(\|B_I\|_2^2,\|A_r\|_2^2\ll X/\sqrt L\) 给出。另一方面，先前完整网格的双轴前缀能量界给出 \(W_r(\mathcal S_H)\ll_Q (X/L)H^2L^{-4/15}\log(2L)\)。这与 (2) 合并，得到 (1)。[Balog–Wooley，引理 2.1 的统一进程计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

## 对真实耦合余项的意义

令 \(\mathcal U\) 是已证明可支付的分裂素数和 \(5\)-幂复合载频频带的并集，并令
\[
F=\{\nu:\operatorname{dist}(\nu,\mathcal G_R)>L^{1/8}\}\setminus\mathcal U.
\]
这些已处理频带都在 \(\mathcal S_{\lfloor L^{3/8}\rfloor}\) 中，所以
\[
W_r(F)=\bigl(1-O_Q(L^{-1/60}\log L)\bigr)W_r(\mathcal G_R^c).
\]
这给出实际数据上的范围检验：继续只在同样宽度的网格带内增加载频，无法覆盖这项双轴共同质量的固定正比例。

在 \(F\) 上令 \(\pi_r\) 为由 \(|\overline{\widehat B_I}\widehat f_r|\) 归一化得到的真实概率权，\(\omega_r(\nu)\) 为该复数的单位相位。原归一化下，相位 \(r\) 的剩余配对就是
\[
\frac{L\,W_r(F)}{2Z}\,
\mathbb E_{\pi_r}\!\left[\omega_r(\nu)\frac{H_r(\nu)}{M^2}\right]
\]
再加此前的窗口压缩误差。前置因子为 \(\asymp\sqrt L\)。所以一个足够的下一步是把这个**有符号**期望控制为 \(o(L^{-1/2})\)。式 (1) 不判断 \(H_r\) 在 \(\pi_r\) 下的分布，也不给出乘上 \(H_r\) 后的质量下界。它确定的是需要在哪里证明耦合，而非以频率数量估计已解决的比例。

## 精确原生复验

取 \(X=442368,\ (s,t)=(32,368),\ R=432\)，在字面共同窗上逐素数检查 (2)。所有素数仍配原 \(\log p/L\) 权。输出末两项是 \(p=5881\) 的实际目标纤维命中数和空位数，因此该项对 (2) 的贡献精确为 \((106/256)\log(5881)/L\)。

```python
from math import isqrt

X, R = 442368, 432
lo, hi = X//4, X//2
T = (hi-lo)//R
assert T*R == hi-lo
s, t, a = 32, 368, 4
assert (a-s)%16 == (a-t)%16 == 4
r = ((a-t)//4)%108

b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

counts = [0]*R
for w in range(lo+1,hi+1):
    if w%4==1 and w%3==2 and b[w]:
        counts[w%R] += 1

rows = {}
for p in range(5,hi+1,4):
    if not (X**2 < p**3 and p**4 <= X**3):
        continue
    if any(p%d==0 for d in range(2,isqrt(p)+1)):
        continue
    us = [p*k for k in range(lo//p+1,hi//p+1)
          if b[k] and p*k%108==r]
    if us:
        assert all(b[u] and u%4==1 and u%3==2 for u in us)
        rows[p] = [(u,counts[u%R],T-counts[u%R]) for u in us]

print(T,len(rows),sum(map(len,rows.values())),rows[5881])
```

```text
256 62 62 [(170549, 150, 106)]
```
