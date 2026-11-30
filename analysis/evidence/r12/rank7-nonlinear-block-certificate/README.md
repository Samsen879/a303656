**字面 \(h=85\) 的一条根类上，整块 \(100\le t\le120\) 已排除。** 证书保留圆弧的非线性曲率，把块内任何整数点压到同一个二元代数关系，再由模 \(31\) 消元排除。上一轮通过三条仿射投影和两地深度 20 的假阳性 \(t=102\) 也在此块内。同尺度真解对照恰留下一个参数。其余 \(h=85\) 参数未判，**\(C\) 仍是 UNKNOWN**。

### 可迁移的整块证书

设 \(y(j)=\sqrt{A(j)}\)，其中 \(A(j)=(n-(x_0+Mj)^2)/M\)，\(M=5^{2h}\)，\(0\le j\le W\)。选取 \(d+1\) 个连续的中央节点，令 \(s=\lfloor(W-d)/2\rfloor\)。若存在正整数 \(b\) 和整数值多项式
\[
P(j)=\sum_{i=0}^d c_i\binom{j-s}{i}
\]
使得全块的**整数参数**满足 \(|b\,y(j)-P(j)|<1\)，那么任何整数点都必须满足 \(b\,y(j)=P(j)\)。因此只需保留
\[
P(j)^2-b^2 A(j)\equiv0\pmod p
\]
的参数类，其中 \(p>d\) 为素数。若消元留下候选，再用原始平方等式验收。

误差可用纯整数和有理数严格认证。取 \(X=x_0+MW<\sqrt n\)，并令
\[
\lambda=\frac{2XM}{n-X^2},\qquad \mu=\frac{M^2}{n-X^2}.
\]
在块内任何一点展开 \(y(j+u)/y(j)\)，得到 \((1-\lambda_j u-\mu_j u^2)^{1/2}\)，其中 \(0\le\lambda_j\le\lambda,\ 0\le\mu_j\le\mu\)。逐项取绝对值即给出 \(k=d+1\) 阶导数除以 \(k!\) 的统一上界。乘以插值余项的节点乘积，再加上节点定点取整和系数取整的误差，就得到所需的严格不等式。对整数参数，节点乘积和二项式基的绝对值最大值均可用两端计算，无需逐参数检验误差。

本次用格约简发现 \(b\)，复验只用标准库。两个实例都用 **17 个定点开平方**构造 21 项整块证书。字面块在整个 \(\mathbb F_{31}\) 上没有消元根，真解对照只有局部参数 \(j=10\)，即 \(t=110\)。真解对照保持同一 \(5^{85}\)、同一根类和近似相同高度，明确改用 \(n_+=x^2+5^{170}y^2\)，并核验 \(5\nmid y\)。这是一个精确的局部剪枝实例，尚未证明能为整层以同样成本找到证书，也未建立实际运行时间优势。

```python
from fractions import Fraction as Q
from math import comb, factorial, isqrt

def bc(t, i):
    return comb(t, i) if t >= 0 else (-1)**i * comb(i-t-1, i)

def verify(n, F, r, left, W, d, b, p):
    M, scale = F*F, 2**320
    s, k = (W-d)//2, d+1
    x0 = r+M*left
    a0, rem = divmod(n-x0*x0, M)
    assert rem == 0 and x0 >= 0 and 0 <= d < W < p and b > 0
    assert all(p % q for q in range(2, isqrt(p)+1))

    def A(j):
        return a0-2*x0*j-M*j*j

    def weight(i):
        return max(abs(bc(-s, i)), bc(W-s, i))

    X = x0+M*W
    D = n-X*X
    assert D > 0
    lin, quad = Q(2*X*M, D), Q(M*M, D)
    coeff, major = Q(1), Q(0)
    for j in range(1, k+1):
        coeff *= Q(abs(3-2*j), 2*j)
        if 2*j >= k:
            major += coeff*comb(j, k-j)*lin**(2*j-k)*quad**(k-j)
    interp = Q(isqrt(n)+1, F)*major*factorial(k)*weight(k)

    samples = [isqrt(scale*scale*A(j)) for j in range(s, s+d+1)]
    P, rounding = [], Q(0)
    for i in range(d+1):
        v = samples[0]
        c = (b*v+scale//2)//scale
        P.append(c)
        rounding += Q(weight(i)*(abs(b*v-scale*c)+b*2**i), scale)
        samples = [v-u for u, v in zip(samples, samples[1:])]
    err = b*interp+rounding
    assert err < 1

    def pol(j):
        return sum(c*bc(j-s, i) for i, c in enumerate(P))

    roots = [j for j in range(p) if (pol(j)**2-b*b*A(j)) % p == 0]
    return int(10**5*(1-err)), roots, [j for j in roots if j <= W]

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*39929)
assert rem == 0 and C.bit_length() == 832
n, F = 39929*C, 5**85
M = F*F
r, m = 1, 5
assert n % 5 == 1
while m < M:
    r += m*(((n-r*r)//m)*3 % 5)
    m *= 5
assert (r*r-n) % M == 0

literal = verify(n, F, r, 100, 20, 16,
    702322807506974211885642733086022492409077335773264924591148518030996, 31)
assert literal == (7593, [], [])

x = r+110*M
y = isqrt((n-x*x)//M)
if y % 5 == 0:
    y += 1
npos = x*x+M*y*y
assert y % 5 and npos != n and abs(npos-n) <= M*(2*y+1)
positive = verify(npos, F, r, 100, 20, 16,
    168433561108769630111123147711365278477566575822782689950735304008815, 31)
assert positive == (35684, [10], [10])
print("literal", literal)
print("positive", positive, "exact depth", 85)
```