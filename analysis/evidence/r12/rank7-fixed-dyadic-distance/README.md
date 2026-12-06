**同一个确定性分母 \(b=2^{256}\)、同一个 16 次整数值多项式，已排除字面 \(h=85\) 一条根类上的 \(0\le t<40000\)。** 多项式只用 \(t=102,\ldots,118\) 的 17 个定点开平方构造，无需格约简，也无需在相邻块重新取样。同尺度真解对照在同一窗口恰留下 \(t=110\)，并通过原平方等式。其余 \(h=85\) 参数未判，**\(C\) 仍是 UNKNOWN**。

### 可复用的误差门

记 \(y(t)=\sqrt{A(t)}\)，其中 \(A(t)=(n-(r+Mt)^2)/M\)。上一轮要求 \(|by(t)-P(t)|<1\)，这一轮利用更弱的必要条件：若 \(y(t)\) 是整数，则 \(by(t)\) 是 \(b\) 的倍数，所以
\[
\operatorname{dist}(P(t),b\mathbb Z)\le |by(t)-P(t)|.
\]
因此只要相对误差 \(|y(t)-P(t)/b|\le \eta\)，便可用模 \(b\) 的距离筛，即使绝对误差远大于 \(1\)。

精确门限如下。用固定节点 \(s,\ldots,s+d\)，定点尺度 \(S\)，以及节点值 \(\lfloor S y(s+i)\rfloor\) 的前向差分 \(v_i\)。令 \(c_i\) 为 \(bv_i/S\) 的最近整数，\(P(t)=\sum_i c_i\binom{t-s}{i}\)。对任一待覆盖闭块，取 \(w_i\) 为块内整数参数上 \(\left|\binom{t-s}{i}\right|\) 的最大值。这个最大值可由两端取得。若 \(E_0\) 是真实节点插值的余项上界，则整块可用
\[
\frac{|by(t)-P(t)|}{b}
\le E_0+\frac{\sum_i w_i}{2b}+\frac{\sum_i2^i w_i}{S}.
\]
这里 \(2^i/S\) 控制节点向下取整经过 \(i\) 阶差分后的误差。对任何指定的 \(\eta>E_0\)，可直接把余量分给后两项，再选足够大的二次幂 \(b,S\)。同一个 \(b\) 和同一组系数可在相邻块复用。每块只需重新界定余项和端点权重。求 \(E_0\) 时，导数界覆盖**原取样节点和待测块的凸包**，所以也允许在取样窗口之外使用。

字面窗口和正控都证明了相对误差小于 \(1/900000\)。字面窗口内，最接近 \(b\) 的倍数的位置是 \(t=29576\)，其相对距离仍大于 \(1/150000\)。正控只有 \(t=110\) 通过距离门。复验在同窗口用模 \(2^{256}\) 的前向差分递推，成本为 \(O(dW)\) 次固定模数加法，另有 \(d+1\) 次定点开平方和一次误差界计算。**参数遍历仍是线性的**，已验证的节省是覆盖 40,000 项时只取样 17 次，未据此推断整层复杂度或运行时间优势。

```python
from fractions import Fraction as Q
from math import comb, factorial, isqrt

def bc(t, i):
    return comb(t, i) if t >= 0 else (-1)**i * comb(i-t-1, i)

def certify(n, F, r, L, U, s=102, d=16):
    M, b, S = F*F, 1 << 256, 1 << 320
    mask = b-1
    a, rem = divmod(n-r*r, M)
    assert rem == 0 and 0 <= L <= U
    assert r+M*min(L, s) >= 0

    def A(t):
        return a-2*r*t-M*t*t

    def w(i):
        return max(abs(bc(L-s, i)), abs(bc(U-s, i)))

    # 插值余项。导数界必须覆盖取样节点与待测块的凸包。
    X = r+M*max(U, s+d)
    D = n-X*X
    assert D > 0
    lin, quad = Q(2*X*M, D), Q(M*M, D)
    k = d+1
    coeff, major = Q(1), Q(0)
    for j in range(1, k+1):
        coeff *= Q(abs(3-2*j), 2*j)
        if 2*j >= k:
            major += coeff*comb(j, k-j)*lin**(2*j-k)*quad**(k-j)
    E0 = Q(isqrt(n)+1, F)*major*factorial(k)*w(k)

    samples = [isqrt(S*S*A(t)) for t in range(s, s+d+1)]
    P = []
    for _ in range(d+1):
        P.append((b*samples[0]+S//2)//S)
        samples = [y-x for x, y in zip(samples, samples[1:])]
    eta = E0 + Q(sum(w(i) for i in range(d+1)), 2*b)
    eta += Q(sum(2**i*w(i) for i in range(d+1)), S)
    assert eta < Q(1, 900000)

    # Δ^i P(L)，随后只在模 b 下更新差分。
    diffs = [
        sum(P[j]*bc(L-s, j-i) for j in range(i, d+1)) & mask
        for i in range(d+1)
    ]
    best, survivors = (b, None), []
    for t in range(L, U+1):
        z = diffs[0]
        dist = min(z, b-z)
        if dist < best[0]:
            best = dist, t
        if 900000*dist <= b:
            survivors.append(t)
        for i in range(d):
            diffs[i] = (diffs[i]+diffs[i+1]) & mask
    return best, survivors

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*39929)
assert rem == 0 and C.bit_length() == 832
n, F = 39929*C, 5**85
M = F*F
assert n % 5 == 1
r, m = 1, 5
while m < M:
    r += m*(((n-r*r)//m)*3 % 5)
    m *= 5
assert (n-r*r) % M == 0

best, survivors = certify(n, F, r, 0, 39999)
assert best[1] == 29576 and 150000*best[0] > 1 << 256
assert survivors == []
print("literal", best[1], survivors)

# 同高度正控，刻意改变 n，保留同一个模 M 的根及深度 85。
x = r+110*M
y = isqrt((n-x*x)//M)
y += int(y % 5 == 0)
npos = x*x+M*y*y
assert npos != n and 0 < abs(npos-n) <= M*(2*y+1) and y % 5
_, survivors = certify(npos, F, r, 0, 39999)
assert survivors == [110] and npos-x*x == (F*y)**2
print("positive", survivors, "exact depth", 85)
```

实跑输出为 `literal 29576 []` 和 `positive [110] exact depth 85`。