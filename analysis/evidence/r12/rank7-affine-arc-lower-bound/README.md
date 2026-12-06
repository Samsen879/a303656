**得到一个可迁移的剪枝下界。** 在原 \(N\) 的下一层 \(h=85\)，如果算法只用任意深度的 3／5 局部平方条件，再给每个连续参数块加至多两条自适应仿射投影区间，那么即使这一层没有解，完整排除也至少需要 **21,058,927 个终止块**。把局部模数加深到一个明确的 51 位界内，仍不能绕过这个下界。另有一个字面 \(h=85\) 参数可同时通过两地深度 20 和三条投影，却严格不是整数平方。没有重跑 \(h\ge86\)，也没有判定 \(h=85\) 或 \(C\)。**\(C\) 仍是 UNKNOWN。**

### 3／5 局部筛的极限

令
\[
N=3^{540}+5^{270}+7986363-3^{113}-5^{200},
\qquad n=N/441=39929C.
\]
在任一 \(h\ge1\) 的根类写 \(F=5^h,\ M=F^2,\ x=r+Mt\)，其中 \(r^2\equiv n\bmod M\)。待判的平方是
\[
A(t)=\frac{n-x^2}{M}.
\]
字面 \(n\equiv1\bmod 3,5\)。以下结论对满足这两个同余的任意 \(n\) 同样成立。

- **在 5 处**，\(A(t)-A(u)=-(t-u)(2r+M(t+u))\)，括号是单位。因此 \(A\) 在每个 \(\mathbb Z/5^b\mathbb Z\) 上都是置换。全深度平方条件的局部比例为 \(\sum_{j\ge0}2/5^{2j+1}=5/12\)。
- **在 3 处**，\(x\) 是参数的可逆仿射函数，且 \(M\) 是单位平方。\(x\equiv0\bmod3\) 的整支自动通过，占 \(1/3\)。在另外两支，\(n-x^2\) 的两个简单根各给出精确赋值 \(d\ge1\) 的邻域。要求单位部分为平方后，两支合计占 \(2/3^{d+1}\)。累加偶数 \(d\ge2\)，总比例为 \(1/3+1/12=5/12\)。

有限深度由 CRT 精确合并，故两地局部比例的极限为 **\(25/144\)**。一个更便于短区间计数的子集是
\[
x\equiv0\pmod3,\qquad A(t)\equiv1\ \text{或}\ 4\pmod5.
\]
它在每条根类上恰占模 \(15\) 的两个参数类，并且其中每个参数都在两地具有单位平方根，任意加深都无法筛掉。字面 \(h=85\) 的两条根类各有 **63,176,779** 个这样的参数。

### 仿射区间为何不能整块跳过

设实际实曲线 \(y(t)=\sqrt{A(t)}\)，令 \(R=\lfloor\sqrt n\rfloor\)、\(K=F^3/(R+1)\)。在圆弧内部，
\[
y''(t)=-\frac{n}{y(t)^3}\le -K.
\]
由连续性，以下区间结论也适用于闭块的圆弧端点。

考虑一个连续整数参数块 \([L,U]\)。算法可以自适应选择 \(s\) 个仿射函数 \(\ell_i(t)\)，并要求候选整数 \(z\) 落在各个 \(y(t)-\ell_i(t)\) 的区间包络内，即 \(z-\ell_i(t)\) 在相应包络中。也可以联合要求 \(z^2\equiv A(t)\bmod m\)，其中 \(m=3^a5^b\le K/2\)。

对每个 \(f_i=y-\ell_i\)，设 \(t_i^*\) 为块上的最大点。强凹性给出
\[
f_i(t)-\min f_i\ge \frac K2(t-L)(U-t),\qquad
\max f_i-f_i(t)\ge \frac K2(t-t_i^*)^2.
\]
去掉两个端点，再去掉每个最大点距离严格小于 \(1\) 的整数，每个最大点至多去掉两个。若块中原有超过 \(2s+2\) 个上述模 \(15\) 的参数，就至少剩下一个。该参数有共同的模 \(m\) 平方根，且所有投影同时容许 \([y(t)-m,y(t)+m]\) 内的候选。这个区间必含该根类中的整数。因此这类测试**不能拒绝整块**。

这证明了按根类连续分块、靠上述测试拒绝终止块的覆盖下界。字面 \(h=85\) 可取
\[
\left\lfloor K/2\right\rfloor
=272773157196726275141532280220992922098050717909624.
\]
即使允许八条投影，也至少需要 \(7,019,643\) 个终止块。若改用更大的 \(3^a5^b\) 模数并显式展开局部参数表，表中至少有 \(2m/15\) 个通过类（\(a,b\ge1\)）。这个结论的适用范围是**连续分块加仿射包络**。保留两坐标的非线性依赖、或隐式处理大模数的算法，仍有可能跨过此界。

### 内联复验

下面只数两个模 \(15\) 类的长度，并复验一个 61 项的字面区间。字面反控 \(t=102\) 同时通过 \(3^{20},5^{20}\) 和三条投影，但 \(A(102)\) 不是整数平方。正控检查 \(126^2+2500^2\) 的真实深度 \(4\) 坐标。

```python
from math import isqrt

def lift(n, p, k, r):
    assert (n-r*r) % p == 0 and r % p
    m, inv = p, pow(2*r, -1, p)
    for _ in range(1, k):
        r += m * (((n-r*r)//m)*inv % p)
        m *= p
    assert (n-r*r) % m == 0
    return r

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*39929)
assert rem == 0 and C.bit_length() == 832
n = 39929*C
assert (n % 3, n % 5) == (1, 1)
F = 5**85
M, R = F*F, isqrt(n)
r = lift(n, 5, 170, 1)

counts = []
for z in (r, M-r):
    a, rem = divmod(n-z*z, M)
    assert rem == 0
    hi = (R-z)//M
    residues = [t for t in range(15)
                if (z+M*t) % 3 == 0 and (a-2*z*t) % 5 in (1, 4)]
    assert len(residues) == 2
    count = sum((hi-t)//15+1 for t in residues)
    counts.append(count)
    print(hi+1, residues, count)
assert counts == [63176779, 63176779]
for s in (2, 8):
    d = 2*s+2
    print("leaf bound", s, (sum(counts)+d-1)//d)

q3, q5 = 3**20, 5**20
m = q3*q5
limit = F**3//(2*(R+1))
assert m <= limit
print("curvature bound", limit)

def A(t):
    a, rem = divmod(n-(r+M*t)**2, M)
    assert rem == 0
    return a

ys = {t: isqrt(A(t)) for t in range(100, 161)}
slopes = (0, ys[130]-ys[129], ys[151]-ys[150])
ranges = [
    (min(y+(y*y != A(t))-s*t for t, y in ys.items()),
     max(y-s*t for t, y in ys.items()))
    for s in slopes
]
t = 102
a = A(t)
assert (r+M*t) % 3 == 0 and a % 5 in (1, 4)
z3 = lift(a, 3, 20, 1)
z5 = lift(a, 5, 20, 1 if a % 5 == 1 else 2)
z0 = z3 + q3*((z5-z3)*pow(q3, -1, q5) % q5)
lo = max(lo+s*t for s, (lo, hi) in zip(slopes, ranges))
hi = min(hi+s*t for s, (lo, hi) in zip(slopes, ranges))
z = lo+(z0-lo) % m
assert 0 <= z <= hi and (z*z-a) % m == 0 and ys[t]**2 != a
print("literal false positive", t)

nn = 126**2 + 2500**2
assert lift(nn, 5, 8, 1) == 126
assert (nn-126**2)//5**8 == 4**2
print("integer positive control passed")
```