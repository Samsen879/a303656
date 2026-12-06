# Full squarefree strong graph below the cube-root scale

在 #104 的实际 \(3,5\) 指数窗与相位内，存在充分大的绝对常数 \(C_*\)，使
\[
J=H/Q\ge C_*X^{1/3}(\log X)^{-1/3},\qquad H\le X
\]
时，每个指定同余类中都有 \(\gg J\) 个目标。对其中每个目标任删至多 \(\rho\log X\) 个指数顶点，仍有 \(\gg(\log X)^{3/2}\) 条不同的平方自由核心真边，以及 \(\gg\sqrt{\log X}\) 轮大小各为 \(\gg\log X\) 的边不交匹配。因而任意预先固定的正倍数 \(J\ge cX^{1/3}\) 也成立，充分大 \(X\) 可依赖 \(c\)。这比 #120 的端点轮数强。 [#104 的实际窗口](https://github.com/Samsen879/a303656/pull/104/files) · [#120 的较弱端点](https://github.com/Samsen879/a303656/pull/120/files)

### 1. 十次项的精确赋值

记 \(e_q(t)=e^{2\pi it/q}\)。剥去频率的公共二进因子并分离有界的 \(3\)-部分后，设有效模数为 \(2^k\)，本原频率为 \(2(u,v)\)。对大的 \(k\)，完成两个二次 Gauss 和得到
\[
S_k(2u,2v;r)
=2\sum_{\lambda\ {\rm odd}}e_{2^k}(\alpha\lambda+\gamma\lambda^{-1}),
\quad
\alpha=2^{k-2}-r,\quad \gamma=-(u^2+v^2).
\]
CRT 带入的奇单位只给 \(\gamma\) 乘一个奇平方。这里偶的 Gauss 参数无贡献，因为本原频率至少有一个奇坐标。对奇参数，完成平方后，两个 Gauss 和的共同因子为 \(G(\lambda;2^k)^2/2^k=2i^\lambda\)。 [Tolev 的圆和与 Kloosterman 分解](https://arxiv.org/pdf/1106.3474v2)

令 \(m=\lfloor k/2\rfloor\)。按模 \(2^{\lceil k/2\rceil}\) 分块，内和强制 \(\alpha\lambda^2\equiv\gamma\bmod 2^m\)。若有根，取 \(2\)-进根 \(\lambda_*\)。存活代表可写成 \(\pm\lambda_*+j2^{m-1}\)，至多八个。恒等式
\[
\alpha(\lambda_*+s)+\gamma(\lambda_*+s)^{-1}
=2\alpha\lambda_*+\frac{\alpha s^2}{\lambda_*+s}
\]
说明这些项是 \(2^{\lfloor k/2\rfloor}\) 乘上有界个数的 \(e_{2^k}(\pm2\alpha\lambda_*)\)，系数只读固定的低位。两个频率坐标都为奇时无根。

取 \(u\) 奇、\(v\ne0\) 偶，令 \(b=v_2(v)\)。在 \(u=u_0+2^s j\) 上展开根，令 \(w=2^sj/u_0\)、\(N_0=u_0^2+v^2\)。根与其初值的商为
\[
(1+w)\left[1+\frac{v^2}{N_0}\big((1+w)^{-2}-1\big)\right]^{1/2}.
\]
每个二次及以上系数的赋值至少为 \(2b-1\)。十次系数的赋值**恰为** \(2b-1\)。二项展开的第一项给出该赋值；\(b\ge2\) 时其余项赋值更高。真正需要查的是 \(b=1\)。此时只有编号为二次幂的二项项可能竞争。编号 \(a\) 的多项式因子模 \(2\) 为 \(w^{2a}(1+w)^{1-2a}\)，其次数只落在 \(0,1\bmod 2a\)。\(a=2,4\) 均排除次数 \(10\)，\(a\ge8\) 的最小次数已超过 \(10\)。

因此取 \(s=\max(3,\lceil(k-2b)/11\rceil)\) 后，高于十次的项在模 \(2^k\) 消失，首项分母恰为
\[
\mathfrak k=2^{\max(0,k-2b-10s)}.
\]
九次 Weyl 差分消去**任意实系数**的低九次多项式。最后的线性系数为 \(10!\) 乘十次首项及九个移位的乘积，分母只损失固定因子。将移位乘积按此分母分块，结合除数界，得到任意整数区间上的
\[
|S_N|\ll_\epsilon N^{1+\epsilon}
   (\mathfrak k^{-1}+N^{-1}+\mathfrak k/N^{10})^{1/512},
\]
在下述参数内对数因子可吸收。截短区间用自身长度 \(N\)，短到不能得非平凡界时走平凡估计。

### 2. 径向 Poisson，包括小模数和截短

以下是一组保守的统一参数。令 \(\omega=10^{-9}\)。对 \(q=2^j3^i\)、\(j\ge2,\ 0\le i\le3\)、\(q\le x^{2/3+\omega/2}\)，以及实际剩余类 \(r\equiv1\bmod4\)，独立得到
\[
C_{q,r}(\sqrt x)=\pi x\,\eta_r(q)/q^2+O(x^{1/3-\omega/4}).
\]
用半径 \(\Delta_r=q x^{-1/6-\omega}\) 的径向光滑核夹住闭圆盘。这里 \(\Delta_r/\sqrt x\le x^{-\omega/2}\)，零频误差为 \(O(x^{1/3-\omega})\)。在频率壳 \(H<|h|_\infty\le2H\)，Poisson 的归一振幅为 \(O(x^{1/4}H^{-3/2})\)，乘 \(S_q(h)/\sqrt q\) 与 \(\Phi(s)=\sqrt{s}J_1(s)\)，其中 \(s\asymp\sqrt xH/q\)。#107 的公共因子界和核的快速衰减处理 \(H<x^{1/6-\omega}\) 及 \(H>x^{1/6+2\omega}\)。中间壳如下。 [#107 的频率界](https://github.com/Samsen879/a303656/pull/107/files) · [Bessel 渐近式](https://dlmf.nist.gov/10.17.E3)

- **\(q\ge x^{1/100}\)。** 绝对去掉超过 \(x^{1/1000}\) 的公共二进因子，以及超过该界的固定偶坐标二进因子。这两类分别由几何级数和薄剩余类计数给出节省，偶坐标为零也在后者内。其余有效分母满足 \(x^{0.0005}\le\mathfrak k\le x^{0.062}\)。固定偶坐标，按二进步长 \(2^s\) 和有界的奇部分切片。令 \(H'\) 为剥去公共因子后的壳宽、\(F=\sqrt xH/q\)，用实长度 \(H'\max(1,F)^{-1/10}\) 的块。每个完整块在切片中的长度 \(N_0\gg x^{0.09}\)。实 Bessel 相位展开至九次，余项的**总变差**为 \(O(1)\)，故能用 Abel 求和保住 Weyl 节省。长度低于 \(N_0x^{-10^{-6}}\) 的截块直接计数；其余截块长度超过 \(x^{0.08}\)，分母界给出相对于 \(N_0\) 的一致幂节省。若 \(F\le x^{10^{-8}}\)，直接用精确 \(\Phi\) 作 Abel 求和，变差为 \(O(1+F)\)。若 \(F>x^{10^{-8}}\)，用两支 Bessel 指数，归一渐近余项为 \(O(F^{-1})\)。
- **\(q<x^{1/100}\)。** 按公共因子 \(d=(h_1,h_2,q)\) 分组，在剥去 \(d\) 后按模 \(q/d\) 切片，圆和在每条切片上恒定。绝对去掉小坐标低于壳宽 \(x^{-1/1000}\) 倍的细轴区。沿较大坐标 \(u\) 求和，此时 \(\partial_u^5\sqrt{u^2+v^2}=15v^2u(3v^2-4u^2)/(u^2+v^2)^{9/2}\) 不变号且有明确下界。切片长度标度为 \(H/q\gg x^{0.155}\)。取三次、各至多 \(x^{0.01}\) 的差分，所得二阶导数量级在 \(x^{-0.18}\) 和 \(x^{-0.09}\) 之间。二阶导数检验在每个截短交区上给出 \(O((H/q)x^{-0.045}+x^{0.09})\)。三次差分回代仍有幂节省。公共因子组的总成本由 \(\sum_{d\mid q}d^{-3/2}\) 控制。

径向核和壳内振幅在切片上均有一致变差界。最后的壳和至多 \(O(\log x)\) 项，幂节省足以吸收。这里小模数和短截块均有各自的估计，不依赖把长块估计套进短块。

### 3. 筛层级与平方尾项是两个独立约束

选 \(D=X^{\omega/100}\)、\(z=D^{1/2}\)。Round 2 的高斯方向筛每个展开项的除数范数 \(t\le D^3\)，圆盘参数 \(x\asymp X/t\)。即使 \(J=C_*X^{1/3}L^{-1/3}\)、\(L=\log X\)，模数也逐项满足
\[
q\ll X^{2/3}L^{1/3}\le (X/t)^{2/3+\omega/2}
\]
对充分大 \(X\) 成立。绝对筛余项 \(O(X^{1/3-\omega/4}D(\log D)^2)\) 小于 \(J/\sqrt L\)。半维下筛给出 \(\gg J/\sqrt L\) 个幸存高斯点。因为 \(z\) 是固定正幂，每个范数的幸存坐标数为绝对有界，故同阶下界已经是**不同核心数**。 [有限支撑半维下筛，定理 2.1](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/superscars-for-arithmetic-point-scatters-ii/3CCB969E058792C1803466AE0EF29136)

平方尾项用 \(Y=X^{1/3}L^{1/6}\) 分割。对 \(z\le p\le Y\)，逐素数计 \(J/p^2+O(1)\)，总计 \(O(J/z+Y/\log Y)\)。对 \(p>Y\)，先固定商 \(m=u/p^2\le M\ll X/Y^2\)。**\(m\) 仍是真平方和**，因为除去 \(p^2\) 保留惰性赋值奇偶。模 \(q\) 至多八个根，每个 \(m\) 给 \(O(1+J/\sqrt{Xm})\) 个候选。平方和上界筛和分段求和给出总计 \(O((M+J\sqrt{M/X})/\sqrt L)\)。所以总尾项为
\[
O(J/z+X^{1/3}L^{-5/6}+J/(Y\sqrt L)).
\]
这正是 \(C_*\) 必须足够大的地方。若把商当成任意整数计数，所声称的 \(L^{-1/3}\) 阈值在这一步不会闭合。

至此每条实际标签有 \(\gg J/\sqrt L\) 个不同的平方自由核心。#104 的双标签上筛与固定顶点差权平均仍适用，因为 \(\log J\asymp L\)。无权首矩、二阶矩及顶点能量分别为 \(\gg JL^{3/2}, O(JL^3), O(JL^2)\)，给出开头的删点与完整轮数。

我实际用有理数递推核对了 \(v_2(v)=1\) 和更深偶坐标的十次系数，并用整数分圆系数逐项核对了模 \(256\) 的圆和到 Kloosterman 和恒等式。渐近结论由以上一致估计给出，有限检查只校准代数步骤。

### Exact replay of finite controls

This standard-library check validates finite algebra, exact filters, and native controls. It does not prove the asymptotic estimate. The replay's frozen parameter option is a compatible alternative to the conservative uniform exponents used in the proof above.

```python
#!/usr/bin/env python3
"""Standard-library replay of finite algebra and native controls, not asymptotics."""
from itertools import product
from math import gcd, isqrt
from fractions import Fraction as F


def factor(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def weight(n):
    if n < 1:
        return 0
    out = 1
    for p, e in factor(n).items():
        if p % 4 == 3 and e % 2:
            return 0
        if p % 4 == 1:
            out *= e + 1
    return out


def squarefree(n):
    return n >= 1 and all(e == 1 for e in factor(n).values())


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def divides(a, b):
    """Whether the Gaussian integer b divides a, by exact integer division."""
    den = b[0]*b[0]+b[1]*b[1]
    return ((a[0]*b[0]+a[1]*b[1]) % den == 0 and
            (a[1]*b[0]-a[0]*b[1]) % den == 0)


N = 10000
orbits = [[] for _ in range(N+1)]
for x in range(1, isqrt(N)+1):
    for y in range(isqrt(N-x*x)+1):
        orbits[x*x+y*y].append((x, y))
w = [len(a) for a in orbits]
panels = 0
for p, pi in [(5, (2, 1)), (13, (3, 2)), (17, (4, 1))]:
    pi2, bar2 = mul(pi, pi), mul((pi[0], -pi[1]), (pi[0], -pi[1]))
    for u in range(1, N+1):
        A = [w[u//p**e] if u % p**e == 0 else 0 for e in (1, 2, 3)]
        oriented = sum(divides(a, pi) or divides(a, bar2) for a in orbits[u])
        squares = sum(divides(a, pi2) or divides(a, (p, 0)) or
                      divides(a, bar2) for a in orbits[u])
        assert oriented == A[0]+A[1]-A[2]
        assert squares == 3*A[1]-2*A[2]
        panels += 1

# The Holder logarithmic saving is positive, with an integer certificate.
assert 29**4 - 2*24**4 == 43729 > 0
assert squarefree(1) and not squarefree(0) and not squarefree(-1)

# An actual common target: truncating the exact norm coefficients fails.
X, n = 4395021605, 4395024973
u_bad, u_good = n-3**5-5**5, n-3**3-5**5
assert u_bad == X == 5*13**3*400093 == 3023**2+66226**2
assert u_good == 733*1181*5077 == 811**2+66290**2
assert not squarefree(u_bad) and squarefree(u_good)
h = {1: 1}
for p in (5, 13):
    h = {t*p**e: c*s for t, c in h.items()
         for e, s in [(0, 1), (1, -1), (2, -1), (3, 1)]}
full = sum(c*weight(u_bad//t) for t, c in h.items() if u_bad % t == 0)
cut = sum(c*weight(u_bad//t) for t, c in h.items()
          if t <= 5000 and u_bad % t == 0)
assert (full, cut) == (0, 2)
for c in (3, 5):
    assert 3**(8*c) >= X >= 3**(4*c)
    assert 5**15 >= X >= 5**10
    assert 2*(n-3**c-5**5) > n
assert n % 216 == 181
assert X <= n <= 2*X

# A primitive Gaussian representation can still have a squareful norm.
n2 = 10412990497
X2 = 10**10
v_bad, v_good = n2-3**3-5**5, n2-3**5-5**5
assert v_bad == 5*97**2*389*569 == 68308**2+75809**2
assert gcd(68308, 75809) == 1 and not squarefree(v_bad)
assert v_good == 44720**2+91723**2
assert factor(v_good) == {v_good: 1}  # Trial division, not probable primality.
assert v_bad % 216 == v_good % 216 == 161
assert n2 % 216 == 73
assert X2 <= n2 <= 2*X2
for c in (3, 5):
    assert 3**(8*c) >= X2 >= 3**(4*c)
    assert 5**15 >= X2 >= 5**10
    assert 2*(n2-3**c-5**5) > n2

# Squarefree weight still counts multiple Gaussian representations.
v = 5*13*17*29*400093
assert v == 4916**2+113123**2 and squarefree(v)
assert weight(v) == 32
assert weight(v)//2**3 == 4  # Orient only the small split primes <=17.
X3, n3 = v, v+3**5+5**5
assert X3 <= n3 <= 2*X3
assert 3**40 >= X3 >= 3**20 and 5**15 >= X3 >= 5**10
assert 2*(n3-3**5-5**5) > n3
assert gcd(v, 216) == 1 and v % 4 == 1

# The eight-root bound requires reduced classes.
root_panels = 0
for j, i in product(range(2, 10), range(1, 4)):
    q = 2**j * 3**i
    counts = [0]*q
    for r in range(q):
        counts[r*r % q] += 1
    assert max(counts[a] for a in range(q) if gcd(a, q) == 1) <= 8
    root_panels += 1
assert sum(r*r % 4096 == 0 for r in range(4096)) == 64

# New analytic bridge: exact leading denominator at the first safe bit length.
k, D, s = 693, 10, 66
choose = F(1)
for j in range(1, D+1):
    choose *= F(3-2*j, 2*j)
from math import factorial
lead = F(2)*choose*(1 << (s*D))*factorial(D)/(1 << k)
assert lead.denominator == 1 << 42
def diff10(a):
    for _ in range(10):
        a = [y-x for x, y in zip(a, a[1:])]
    return a[0]
assert diff10([F(t**9, 7)+F(t**3, 11) for t in range(11)]) == 0
assert diff10([F(t**10) for t in range(11)]) == factorial(10)  # Negative control.
tau, gamma = F(1, 43008), F(1, 8601600)
assert F(1, 50) < F(1, 25) < F(23, 462)
assert F(9, 64)-F(2, 15) == F(7, 960) > 0
assert F(49, 640)-F(2, 3)*(F(1, 5)-F(999, 10000)) == F(2359, 240000) > 0
assert F(999, 50000)*tau-F(3, 2000)*tau > gamma
assert F(37, 2000)*tau > gamma

print({"gaussian_panels": panels, "unit_root_panels": root_panels,
       "native_false_cutoff": [full, cut], "primitive_squareful": v_bad,
       "same_target_prime_core": v_good, "squarefree_weight_vs_one_core": 32,
       "hybrid_leading_denominator": 2**42, "hybrid_gamma": str(gamma),
       "status": "PASS; no finite test proves the asymptotic theorem"})
```
