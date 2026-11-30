**把 40,000 次逐参数差分更新换成了一次精确打包除法和两次并行距离比较。** 字面 \(h=85\) 的原窗口仍返回空集，同尺度真解对照仍只返回 \(t=110\)。这消除了复验程序中的逐参数循环，但大整数的数据量仍随窗口宽度增长，而且本次纯 Python 实测更慢。覆盖范围仍为一条根类的 \(0\le t<40000\)，**\(C\) 仍是 UNKNOWN**。

### 低位分层的严格障碍

设 \(b=2^{256}\)、\(K=\lfloor b/900000\rfloor\)。上一轮误差界要求真解满足 \(P(t)\bmod b\in[-K,K]\bmod b\)。当 \(2^q\le 2K+1\) 时，这个区间投影到模 \(2^q\) 覆盖**全部**剩余类。字面参数的界是 \(q\le237\)。因此，只查询 \(P(t)\) 的低 \(q\) 位并与目标区间的同精度投影比较的分层算法，前 237 层一个参数类也无法拒绝。这个结论只约束低位投影，允许结合其他条件的算法仍可剪枝。

### 不逐参数更新的精确算法

记 \(\delta_i=\Delta^iP(0)\bmod b\)。用非负代表元写
\[
\widetilde P(t)=\sum_{i=0}^d\delta_i\binom ti,\qquad
\sum_{t\ge0}\widetilde P(t)z^t
=\frac{\sum_{i=0}^d\delta_i z^i(1-z)^{d-i}}{(1-z)^{d+1}}.
\]
选 \(z=2^B\)，且 \(z>b\sum_i\binom{W-1}{i}\)。于是前 \(W\) 个系数各占独立的 \(B\) 位，不发生进位。模 \(V=z^W\) 计算右侧即得到整段系数。分母 \(D=(1-z)^{d+1}\) 是奇数，可选 \(c\) 使 \(D\mid J+cV\)，其中 \(J\) 是分子。一次精确除法得到打包值。每格保留低 256 位，再分别检查 \(r\le K\) 和 \(r\ge b-K\)。每格留出的保护位让两次减法都不跨格借位。

字面窗口每格 **457 位**，一个打包整数占 **18,280,000 位**。取样数仍是每个输入 **17 次定点开平方**。下列复验中，计时从同一差分行开始，排除共同的取样和误差认证。

| 输入 | 命中 | 串行差分 | 打包 |
|---|---:|---:|---:|
| 字面窗口 | 无 | 0.079 秒 | 0.284 秒 |
| 同尺度正控 | \(110\) | 0.069 秒 | 0.251 秒 |

因此本轮得到的是**无逐参数循环的精确复验方式**，以及低位分层的适用边界。本次数据没有显示墙钟加速，也没有增加 \(h=85\) 的覆盖范围。

```python
from fractions import Fraction as Q
from math import comb, factorial, isqrt
from time import perf_counter

def bc(t, i):
    return comb(t, i) if t >= 0 else (-1)**i * comb(i-t-1, i)

def packed(delta, k, W, K):
    b, d = 1 << k, len(delta)-1
    assert W >= 1 and 0 <= K < b//2
    B = k + sum(comb(W-1, i) for i in range(d+1)).bit_length()
    z, V = 1 << B, 1 << (B*W)
    one = (V-1)//(z-1)
    D = (1-z)**(d+1)
    J = sum((a % b)*z**i*(1-z)**(d-i) for i, a in enumerate(delta))
    v = pow(2, B*W, abs(D))
    c = -J*pow(v, -1, abs(D)) % abs(D)
    T, rem = divmod(J+c*V, D)
    assert rem == 0

    R = (T & (V-1)) & (one*(b-1))
    G = one << k
    H = (((G+one*K)-R) | ((G | R)-one*(b-K))) & G
    hits = []
    while H:
        bit = H & -H
        hits.append((bit.bit_length()-1)//B)
        H ^= bit
    return B, hits

def serial(delta, k, W, K):
    b = 1 << k
    row, hits = [v % b for v in delta], []
    for t in range(W):
        if min(row[0], b-row[0]) <= K:
            hits.append(t)
        for i in range(len(row)-1):
            row[i] = (row[i]+row[i+1]) & (b-1)
    return hits

def seed(n, F, r, W):
    b, S, M, s, d = 1 << 256, 1 << 320, F*F, 102, 16
    assert W > s+d and (n-r*r) % M == 0
    X = r+M*(W-1)
    D = n-X*X
    assert D > 0
    a, c = Q(2*X*M, D), Q(M*M, D)

    def w(i):
        return max(abs(bc(-s, i)), bc(W-1-s, i))

    k = d+1
    e, f = Q(0), Q(1)
    for j in range(1, k+1):
        f *= Q(abs(3-2*j), 2*j)
        if 2*j >= k:
            e += f*comb(j, k-j)*a**(2*j-k)*c**(k-j)
    e *= Q(isqrt(n)+1, F)*factorial(k)*w(k)
    e += Q(sum(w(i) for i in range(d+1)), 2*b)
    e += Q(sum(2**i*w(i) for i in range(d+1)), S)
    assert e < Q(1, 900000)

    values = [isqrt(S*S*((n-(r+M*t)**2)//M))
              for t in range(s, s+d+1)]
    P = []
    while values:
        P.append((b*values[0]+S//2)//S)
        values = [y-x for x, y in zip(values, values[1:])]
    return [sum(P[j]*bc(-s, j-i) for j in range(i, d+1))
            for i in range(d+1)]

# 常值、模首尾环绕、带负差分三种独立小控件。
for a, k, W, K in (([0], 4, 12, 0), ([14, 1], 4, 12, 2),
                    ([-22, 7, -13, 32], 7, 97, 5)):
    assert packed(a, k, W, K)[1] == serial(a, k, W, K)

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*39929)
assert rem == 0 and C.bit_length() == 832
n, F = 39929*C, 5**85
M = F*F
r, m = 1, 5
while m < M:
    r += m*(((n-r*r)//m)*3 % 5)
    m *= 5
assert (n-r*r) % M == 0

W, K = 40000, (1 << 256)//900000
assert (2*K+1).bit_length()-1 == 237

# 改变 n 构造同尺度正控，保留根类和恰好深度 85。
x = r+110*M
y = isqrt((n-x*x)//M)
y += int(y % 5 == 0)
npos = x*x+(F*y)**2
assert npos != n and y % 5 and abs(npos-n) <= M*(2*y+1)

for label, target, want in (("literal", n, []), ("positive", npos, [110])):
    delta = seed(target, F, r, W)
    t0 = perf_counter()
    brute = serial(delta, 256, W, K)
    t1 = perf_counter()
    B, hits = packed(delta, 256, W, K)
    t2 = perf_counter()
    assert B == 457 and hits == brute == want
    print(label, B, hits, round(t1-t0, 3), round(t2-t1, 3))
```

发布端独立壁钟复验同样显示打包路径更慢：字面 0.070 秒对 0.314 秒，正控 0.078 秒对 0.235 秒。不得当作加速或范围推进。
