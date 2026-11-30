**HC-A 的 \(\sqrt\delta\) 量级在完整原生指数族上是尖锐的。** 我从固定原件复核了 HC-A 和 HC-LT，并算出了坏幸存者总量的首项。结果还给出一个严格的转移边界：**HC-LT 等价于真实两平方标签数在 \((\log X)^{3/2}\) 尺度上的几乎处处正下界**，允许把阈值缩小任意固定量。单纯改善 HC-A 的总量估计无法解决这个下尾。另有一个较弱门槛的条件路线，把截断移到 \(X/2\) 时，只需控制超对数尺度的下尾。

### 完整标签及量词

令 \(L=\log X\)，取真实整数窗 \(X\le n\le2X\)，并定义
\[
\mathcal H_X=\{(c,d)\in\mathbb Z_{\ge0}^2:3^c+5^d\le X/2\}.
\]
每个指数对计一次。数值相同的标签仍各计一次，真实两平方余量则只计一个布尔值。因此
\[
|\mathcal H_X|=\frac{L^2}{\log3\log5}+O(L).
\]
记 \(R_X(n)\) 为其中余量确为两平方的标签数。对 \(z=X^{1-\delta}\)，\(U_{X,\delta}(n)\) 计通过**所有** \(p\le z,\ p\equiv3\bmod4\) 的偶赋值门的标签，\(B_{X,\delta}(n)\) 计其中的非范数标签。精确地，
\[
U_{X,\delta}(n)=R_X(n)+B_{X,\delta}(n).
\]
HC-LT 要求一个与 \(\delta\) 无关的 \(\kappa>0\)，使每个固定的充分小 \(\delta>0\) 都有
\[
\#\{n:U_{X,\delta}(n)<\kappa L^{3/2}\}
\le \rho(\delta)X+o_\delta(X),\qquad \rho(\delta)\to0.
\]
极限顺序是先 \(X\to\infty\)，再 \(\delta\downarrow0\)。固定包的 ZIP SHA-256 已核对为 `51efabb8b7f6d9dad65021be11cdda4316da91f9530abb7ddef8d648b4d9fd71`。 [固定 HC-A 与 HC-LT 原件](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/authority/raw/A303656_CANONICAL_CERTIFICATE_COMPRESSION_PHASE_A.zip)

### HC-A 的精确首项

令 \(K\) 为 Landau–Ramanujan 常数。对每个固定 \(0<\delta<1/2\)，有
\[
\boxed{\displaystyle
\sum_{X\le n\le2X}B_{X,\delta}(n)
=\left(\frac{K}{\log3\log5}\operatorname{artanh}\sqrt\delta
       +o_\delta(1)\right)XL^{3/2}.}
\tag{1}
\]
所以在 HC-LT 的极限顺序下，坏幸存者总量除以 \(XL^{3/2}\sqrt\delta\) 的极限为 \(K/(\log3\log5)>0\)。

证明从 HC-A 的唯一分解出发。因为 \(z>\sqrt{2X}\)，每个坏幸存余量唯一写成 \(m=qa\)，其中 \(q>z\) 为 \(3\bmod4\) 素数，\(a\) 是正两平方数。固定标签 \(h=3^c+5^d\)。当 \(a\le X^\delta/2\) 时，素数窗两端为 \((X-h)/a,(2X-h)/a\)，下端已达到 \(z\)。固定模 \(4\) 的素数定理给出
\[
(1+o_\delta(1))\,\frac{X}{2a(L-\log a)}
\]
个素数，对整个原标签盒及该 \(a\) 范围一致。边界处的 \(X^\delta/2<a\le2X^\delta\) 总贡献为 \(O_\delta(X/L^{3/2})\)，由该带内范数个数与素数上界直接得到。再由 Landau 定理分部求和，
\[
\sum_{\substack{a\le X^\delta/2\\a\in\mathcal S_2}}
 \frac1{a(L-\log a)}
\sim \frac K{\sqrt L}\int_0^\delta\frac{du}{(1-u)\sqrt u}
=\frac{2K}{\sqrt L}\operatorname{artanh}\sqrt\delta.
\]
乘回 \(X/2\) 并对所有原标签求和，即得 (1)。整个计数保留实际高度窗与标签重数。 [Landau 原文](https://archive.org/details/archivdermathem37unkngoog/page/n324/mode/1up) · [Walfisz 的素数进程估计](https://doi.org/10.1007/BF01218882)

### 两条全局转移边界

**固定 \(\delta\) 的边界。** 对 \(0<\kappa'<\kappa\)，由 \(U=R+B\) 和 (1) 得
\[
\limsup_X\frac{\#\{R_X<\kappa'L^{3/2}\}}X
\le
\limsup_X\frac{\#\{U_{X,\delta}<\kappa L^{3/2}\}}X
+\frac{K\,\operatorname{artanh}\sqrt\delta}
 {(\kappa-\kappa')\log3\log5}.
\]
因此 HC-LT 蕴含任意较小固定阈值上的真实计数下尾为 \(o(X)\)。反向由 \(U\ge R\) 立即成立，且可取 \(\rho=0\)。对非零幸存者再加上“余量奇数部分 \(\equiv1\bmod4\)”也会精确得到真实计数，因为坏项有且只有一个剩余奇赋值惯性素数。这个门消掉全部坏项，同时把需要估计的对象变成了 \(R_X\)。

**移动截断的较弱条件。** 另取 \(z=X/2\)，即 \(\delta(X)=\log2/L\)。唯一分解中 \(a<4\)，故仅有 \(a=1,2\)。对固定 \(h\)，两条实际素数窗长度分别为 \(X\) 和 \((X-h)/2\)。用素数定理求和，并用几何级数得到 \(\sum_{\mathcal H_X}h=O(XL)\)，可得
\[
\sum_n B^{(X/2)}_X(n)
\sim \frac{3}{4\log3\log5}\,XL.
\]
因此，只要能证明某个 \(a_X\to\infty\) 满足
\[
\#\{n:U^{(X/2)}_X(n)<a_X L\}=o(X),
\]
真实例外数就为 \(o(X)\)。例如 \(a_X=L^\epsilon\)、\(0<\epsilon<1/2\)，给出比固定 HC-LT 更低的计数门槛，同时要求更高的移动截断。这个下尾仍待证明。

#367 给出真实**零表示**例外比例的上极限约 \(224.885\) ppm。它没有给出上述完整固定芯的正数量级下界。#1032 控制指定两读低频及乘积窗余项，尚缺把该估计应用到完整指数族下尾的全局桥接。式 (1) 排除了仅通过压低 **全部坏幸存者总量的阶** 来补这条桥的办法，仍容许专门估计低尾目标上的坏幸存者。 [#367 的固定切片转移](https://github.com/Samsen879/a303656/pull/367/files) · [#1032 的局部低频范围](https://github.com/Samsen879/a303656/pull/1032)

### 内联复验

同一 \(X=4096\)、同一完整指数族、同一整数门槛 \(4\)。在固定 \(\delta=1/4\) 下，\(4189\) 已有四个真标签，\(4429\) 只有三个真标签，却有八个截断幸存标签。后者的五个坏标签全部由独立的 \(qa\) 分解验证。脚本也核对移动截断，且三种检查分别使用平方坐标、直接赋值和大素数分解。

```python
from math import isqrt

X = 4096
N = 2 * X

def powers(base):
    p = 1
    while p <= X // 2:
        yield p
        p *= base

core = [(c, d, a + b)
        for c, a in enumerate(powers(3))
        for d, b in enumerate(powers(5)) if a + b <= X // 2]
primes = [p for p in range(2, N + 1)
          if all(p % j for j in range(2, isqrt(p) + 1))]
norms = {a*a + b*b for a in range(isqrt(N) + 1)
         for b in range(isqrt(N - a*a) + 1)}
assert [(c, d) for c, d, h in core if h == 28] == [(1, 2), (3, 0)]
print(len(core), len({h for _, _, h in core}))

odd = [[] for _ in range(N + 1)]
for p in primes:
    if p % 4 != 3:
        continue
    for m in range(p, N + 1, p):
        a, parity = m, 0
        while a % p == 0:
            a //= p
            parity ^= 1
        if parity:
            odd[m].append(p)

for z in (512, X // 2):
    assert z*z > N
    if z == 512:
        assert z**4 == X**3
    bad = {}
    for q in primes:
        if q > z and q % 4 == 3:
            for a in range(1, N // q + 1):
                if a in norms:
                    assert q*a not in bad
                    bad[q*a] = q, a
    if z == X // 2:
        assert {a for _, a in bad.values()} == {1, 2}
    for m in range(1, N + 1):
        assert (not odd[m]) == (m in norms)
        survive = all(q > z for q in odd[m])
        assert survive == (m in norms or m in bad)
        if survive:
            assert ((m // (m & -m)) % 4 == 1) == (m in norms)
    data = {}
    for n in range(X, N + 1):
        r = sum(n-h in norms for _, _, h in core)
        b = sum(n-h in bad for _, _, h in core)
        data[n] = (r, r+b, b)
    print(z, *(sum(col) for col in zip(*data.values())))
    for n in (4189, 4429):
        print(n, *data[n])
    print([(c, d, *bad[4429-h]) for c, d, h in core if 4429-h in bad])
```

每个截断块的计数依次为 \(R,U,B\)，末行记录 \((c,d,q,a)\)。

```text
35 34
512 38041 58369 20328
4189 4 6 2
4429 3 8 5
[(0, 1, 4423, 1), (0, 4, 3803, 1), (2, 1, 883, 5), (2, 3, 859, 5), (6, 1, 739, 5)]
2048 38041 50359 12318
4189 4 4 0
4429 3 5 2
[(0, 1, 4423, 1), (0, 4, 3803, 1)]
```