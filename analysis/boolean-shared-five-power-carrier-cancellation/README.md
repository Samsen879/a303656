# Exact shared-index cancellation on a true 5-power composite carrier band

This extends the original Boolean residual coverage after [#808](https://github.com/Samsen879/a303656/pull/808) and [#813](https://github.com/Samsen879/a303656/pull/813). The carrier count is not a bound on the fraction of total weighted mass. The statement uses actual prime-switch weights and shared native label exponents in the stated bands only.

**覆盖扩展到了一个有 \(\asymp L^{3/4}\) 个本原复合载频的族，偏移可达 \(L^{3/8}\)。** 这里 \(L=\log X\)。在这些载频上，真实排序标签的完整指数周期有精确五项相消。把这份节省传到两条原 Boolean 轴后，指定频带的归一化总贡献为 \(O_Q(L^{-1/20}\log L)\)。证明使用同一个共享指数，未将素数子群界套到复合模上。频带之外仍有真实余项，#553 的 \(\pi/2\) 上界未变。

## 覆盖范围

沿用 #553 的有序标签及其重数、\(X=432Z\)、\(M=L^2/(\log3\log5)\)，以及真实切换带 \(X^{2/3}<p\le X^{3/4}\)。源权仍为 \(b(u/p)\log p/L\)。固定旧中心化模 \(Q\)，令 \(R\) 为完整增长素数幂面板，\(N\) 为共同目标窗补零后的长度，\(R\mid N\)。Fourier 变换不除以 \(N\)。[ #553 的真实标签、窗口和归一化](https://github.com/Samsen879/a303656/pull/553/files)

取
\[
B=\lfloor L^{1/4}\rfloor,\qquad
a=2+\lfloor\log_5 B\rfloor,\qquad
q=5^a b,\quad 1\le b\le B,\quad (b,15)=1.
\]
对每个这样的 \(q\)，覆盖**全部**本原分子 \(c\bmod q\)，以及
\[
\nu=cN/q+j\pmod N,\qquad L^{1/8}<|j|\le H,\qquad H\le L^{3/8}.
\]
记这些频率的集合为 \(\mathcal S\)。充分大的 \(X\) 下，\(q\mid R\)，不同约分载频至少相隔 \(N/R\)，所以这些频带不重叠，且其中每个频率都在完整投影之外。

精确载频数是
\[
\varphi(5^a)\sum_{\substack{b\le B\\(b,15)=1}}\varphi(b)\asymp B^3.
\]
取 \(H=\lfloor L^{3/8}\rfloor\) 时，覆盖 \(\asymp L^{9/8}\) 个不同的离散频率。这个计数衡量覆盖范围，尚未说明它占全体带权余项质量的比例。

## 复合载频的精确相消

固定较大标签 \(t\) 和较小标签的 \(5\) 幂指数。模 \(16\) 同支撑条件下，较小标签的 \(3\) 幂指数在一个模 \(4\) 类中变化，故它的相位读 \(3^{c_0}81^i\)。真实 \(s<t\) 与普通高度截止只截出一个指数区间，同轴排除至多留一个孔。

设 \(D=\operatorname{ord}_b(81)\)，\(P=\operatorname{lcm}(D,5^{a-1})\)。由 \(v_5(81-1)=1\) 及 \(D\le b\le B\)，
\[
v_5(D)\le a-2,\qquad
D\mid P/5,\qquad
81^{P/5}\equiv1+u5^{a-1}\pmod{5^a},\quad 5\nmid u.
\]
于是沿着 \(i,i+P/5,\ldots,i+4P/5\bmod P\)，模 \(b\) 的地址固定，模 \(5^a\) 的最后一位遍历五个值。任一本原 \(c\bmod q\) 下，这五项恰是一个非平凡五次单位根的完整和。故**整周期和为零**，端点只需付一个不满周期：
\[
P\le 5^{a-1}b\ll B^2.
\]
对原标签的其余三个指数求和，保留较大标签的模 \(432\) 相位 \(r\)，便有
\[
|H_r(c/q)|\ll M^2 B^2/L.
\]
从 \(c/q\) 移到 \(c/q+j/N\) 再付 \(O(M^2H/L^3)\)，因为压缩后保留的普通标签值至多 \(X/L^3\)。所以在本频带内 \(|H_r|\ll M^2L^{-1/2}\)。这个节省来自真实排序区间上的共享指数相消。

## 传到真实 Boolean 余项

用辅助模
\[
R_0=\operatorname{lcm}\bigl(Q,5^a,\operatorname{lcm}(1,\ldots,B)\bigr)\mid R
\]
同时处理全部这些载频。\(\log R_0=O_Q(B)\)。它只用来估计进程误差，完整投影仍用 \(R\)。

两条轴分别是实际目标 \(b_I\) 和保留原对数权的源 \(f_r=(1-P_Q^I)A_r\)。真实商窗的两个端点分别计数。非单位类先精确移去强制的平方或分裂素因子，最短缩放商长仍为 \(X^{1/4-o(1)}\)。因此纤维的相对前缀误差为 \(O_Q(L^{-3/20})\)。新增惯性首项的平方均值至多 \(O_Q(\log L)\)。在每条纤维里先减实际均值，再以差分表示为前缀变换；对偏移和载频各用一次 Plancherel，得到两条真实轴各自的界
\[
\sum_{\nu\in\mathcal S}|\widehat g(\nu)|^2
\ll_Q \frac{X^2}{L}\,H^2 L^{-3/10}\log(2L).
\]
这里没有逐个载频支付完整进程误差。 [Balog–Wooley，引理 2.1 的统一进程计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

现在乘上真实标签的 \(M^2L^{-1/2}\) 界，用双轴 Cauchy–Schwarz 和原因子 \(L/(2ZM^2N)\)，得到
\[
\boxed{\displaystyle
\left|\frac{L}{2ZM^2N}
  \sum_{\nu\in\mathcal S}
      \overline{\widehat b_I(\nu)}\,\widehat K_I(\nu)\right|
\ll_Q H^2L^{-4/5}\log(2L)+\frac{\log(2L)}{\sqrt L}.}
\]
最后一项是已核算的实际窗口压缩成本，包含大标签以及小标签的两端位移。原 \(u\le0\) 行的负中心化项仍包含在真实窗核中。取 \(H=L^{3/8}\) 即得所述 \(O_Q(L^{-1/20}\log L)\)。

## 精确复验

\(b=11\) 提供严格边界对照。模 \(275=25\cdot11\) 时，模 \(11\) 的阶已经占满最后一个 \(5\)-位，本原能量非零。把 \(5\) 精度提高一层至 \(1375=125\cdot11\)，完整周期立即相消。下面也检查 \(b=77\) 的共享周期，以及在真正的 \(3/5\) 标签不等式下截出的指数区间。

```python
from math import lcm

def order(x,m):
    n,z = 1,x%m
    while z != 1:
        z = z*x % m
        n += 1
    return n

def ram_prime_power(p,a,h):
    return p**a * int(h%p**a==0) - p**(a-1) * int(h%p**(a-1)==0)

for b,a in ((11,2),(11,3),(77,3)):
    q = 5**a*b
    D = order(81,b)
    P = order(81,q)
    assert P == lcm(D,5**(a-1))
    orbit = [27*pow(81,i,q)%q for i in range(P)]
    energy = sum(
        ram_prime_power(5,a,x-y) *
        ram_prime_power(11,1,x-y) *
        (ram_prime_power(7,1,x-y) if b==77 else 1)
        for x in orbit for y in orbit
    )
    # 未除以 P^2 的精确本原 Fourier 能量。
    assert (energy==0) == (D%(5**(a-1))!=0)

    K = 2*P+3
    t = 3**(3+4*K)+5**7
    actual = []
    for i in range(K+2):
        s = 3**(3+4*i)+5**3
        if s<t and s%16==t%16 and i!=K:
            actual.append(i)
    assert actual == list(range(K))
    print(q,D,P,energy,len(actual))
```

```text
275 5 5 1100 13
1375 5 25 0 53
9625 15 75 0 153
```

这项扣除覆盖整个指定 \(5\)-幂复合载频族。其他复合载频、更远偏移，以及不靠近这些载频的有符号真实配对，仍在剩余项中。
