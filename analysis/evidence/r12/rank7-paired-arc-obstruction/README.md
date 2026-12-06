**对原 rank‑7 的 \(C\)，排除了整个联合因子域：若原分子 \(N\) 有一个坐标被 \(5^{90}\) 整除的两平方表示，则 \(C\) 不能含任何 \(h=90\) 零权重分裂素因子。** 这个结论没有假设先找到该因子，也没有加宽比例带。它仍允许 \(C\) 含零权重因子但没有高 \(5\)-赋值表示，以及高 \(5\)-赋值表示完全由非零权重因子组成。**\(C\) 仍是 UNKNOWN。**

### 零权重因子强制两条圆弧同时命中

令 \(F=5^{90}\)、\(D=F^2\)、\(S=39929\)，保留原式 \(N=441SC\)。任何两平方表示的两个坐标都含公因子 \(21\)，所以高 \(5\)-赋值事件可在范数 \(SC\) 上检验。

假设该事件成立，且 \(p\mid C\) 是零权重分裂素因子。从高斯表示中取出 \(p\) 上实际出现的一个高斯素因子。零权重意味着其一条轴向或对角坐标被 \(F\) 整除。乘高斯单位，或在对角情形乘 \(1\pm i\)，可把它和补因子同时写成
\[
\alpha=u+iFt,\qquad \beta=x+iFv,\qquad
N(\alpha)=\kappa p,\quad N(\beta)=\kappa SC/p,
\]
其中轴向 \(\kappa=1\)，对角 \(\kappa=2\)。理由是总高斯数及变换后的 \(\alpha\) 在模 \(F\) 下都是实数，且 \(\alpha\) 是单位。对角情形把两个因子的乘积放大了 \(2\)。两因子的虚坐标都非零，因为 \(\kappa p\) 和 \(\kappa SC/p\) 都不是平方，后者含赋值一的 \(S\)。

取 \(w=|ux|\)、\(j=|tv|\)。两个取向 \(\alpha\beta\) 和 \(\bar\alpha\beta\) **都**必须给高 \(5\)-赋值表示。因此
\[
\begin{aligned}
w^2&\equiv\kappa^2 SC\pmod D,\\
1\le j&\le \left\lfloor\sqrt{\kappa^2 SC}/D\right\rfloor,\\
Q_\pm&=\frac{\kappa^2SC-w^2-D^2j^2}{D}\ \pm 2wj
\end{aligned}
\]
中的 \(Q_+,Q_-\) 必须**同时是整数平方**，它们分别是 \((tx+vu)^2,(tx-vu)^2\)，符号次序可以交换。对角情形 \(w,j\) 都是奇数。

这给出与此前比例带互补的因子域约束：字面 \(C\) 上，轴向 \(|tv|\le48\)，对角 \(|tv|\le97\)。它来自**素因子和补因子的联合范数**，与单个坐标的比例界不同。

### 字面检查

先用模 \(5^{180}\) 的两个根生成 \(w\) 进程，再依次检查非负性、两个平方的 \(3^{111}\) 和 \(5^{18}\) 条件。两方向都只产生 97 个 \(w\)。

| 方向 | \((w,j)\) 对 | 非负 | 同过 \(3^{111}\) | 同过 \(5^{18}\) | 至少一个真平方 |
|---|---:|---:|---:|---:|---:|
| 轴向 | 4,656 | 2,304 | 400 | 73 | **0** |
| 对角 | 4,753 | 2,352 | 420 | 80 | **0** |

因此没有一对可用于联合因子域。这不要求分解 \(C\)，也没有枚举 \(p\) 或任意加宽 \(u/t\)。

### 内联复验

轴向和对角正控分别恢复真正的两平方坐标。反控含同一个零权重素因子 \(15629\)，但另有 \(v_{11}=1\)，所以确为非范数。

```python
from math import gcd, isqrt

S = 39929

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

def roots5(n, D):
    r = next(i for i in range(1, 5) if (i*i-n) % 5 == 0)
    m, inv = 5, pow(2*r, -1, 5)
    while m < D:
        r += m*((n-r*r)//m*inv % 5)
        m *= 5
    assert m == D and (r*r-n) % D == 0
    return r, D-r

def local_square(a, p, e):
    a %= p**e
    if not a:
        return True
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v % 2 == 0 and pow(a % p, (p-1)//2, p) == 1

def paired(C, h, kappa):
    D = 5**(2*h)
    n = kappa*kappa*S*C
    R = isqrt(n)
    counts = [0]*5
    hits = []
    for r in roots5(n, D):
        for w in range(r, R+1, D):
            if kappa == 2 and w % 2 == 0:
                continue
            for j in range(1, R//D+1, kappa):
                counts[0] += 1
                T, rem = divmod(n-w*w-(D*j)**2, D)
                assert rem == 0
                if T < 2*w*j:
                    continue
                counts[1] += 1
                a, b = T+2*w*j, T-2*w*j
                if not all(local_square(v, 3, 111) for v in (a,b)):
                    continue
                counts[2] += 1
                if not all(local_square(v, 5, 18) for v in (a,b)):
                    continue
                counts[3] += 1
                x, y = isqrt(a), isqrt(b)
                counts[4] += x*x == a or y*y == b
                if x*x == a and y*y == b:
                    hits.append((w,j,x,y))
    return counts, hits

assert prime(S) and S == 100**2 + 173**2

# Axis: (2 + 125i)(1116 + 5125i).
Cp = 15629*689
assert prime(15629) and 15629 == 2**2+125**2
assert Cp == 950**2+3141**2
assert 638393**2+149750**2 == S*Cp and 149750%125 == 0
assert paired(Cp,3,1)[1] == [(2232,41,1198,1034)]

# Diagonal: (-3 - 125i)(-7171 - 1625i)/2.
Cp = 7817*677
assert prime(7817) and 7817 == 61**2+64**2 and 61+64 == 125
assert Cp == 1725**2+1522**2
assert 90806**2+450625**2 == S*Cp and 450625%125 == 0
assert paired(Cp,3,2)[1] == [(21513,13,7210,7132)]

Cn = 15629*11
assert Cn % 11 == 0 and Cn % 121 != 0 and prime(11) and 11%4 == 3
assert paired(Cn,3,1)[1] == []

N = 3**540 + 5**270 - 3**113 - 5**200 + 7986363
C, rem = divmod(N,441*S)
assert rem == 0 and C.bit_length() == 832
assert gcd(C,210*S) == 1
assert 2100**2+3633**2 == 441*S

for kappa, expected in (
    (1,[4656,2304,400,73,0]),
    (2,[4753,2352,420,80,0]),
):
    counts,hits = paired(C,90,kappa)
    assert counts == expected and hits == []
    print(kappa,counts)

print("literal C UNKNOWN")
```

本轮没有发现字面 \(C\) 的真因子或完整坐标。