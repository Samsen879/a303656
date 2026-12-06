**字面 rank‑7 \(C\) 的高深度分支可统一排除到 \(h=86\)。** 对原式 \(N=441\cdot39929\cdot C\)，不存在任一坐标被 \(5^{86}\) 整除的整数表示 \(N=X^2+Y^2\)。因此，上一轮 \(h=90\) 的双圆弧同现对**所有**低深度 \(1\le e<90\) 同时失败，包括 \(e=88\) 及对角型。所有坐标的 \(5\)-赋值都小于 \(86\) 的表示仍待判定，故 **\(C\) 仍是 UNKNOWN**。

### 先固定高深度坐标，再检验配对

若 \(N=X^2+Y^2\)，则 \(3,7\) 的惰性迫使 \(21\mid X,Y\)。写 \(n=N/441=39929C\)。因 \(5\nmid n\)，若归一化后的虚部被 \(F=5^h\) 整除，则实部的绝对值 \(x\) 满足
\[
x^2\equiv n\pmod M,\qquad M=F^2.
\]
模 \(5\) 的两个单位根各唯一提升到模 \(M\)。对每条根类 \(x=r+Mt\)，高圆弧检验成为一个整数二次式
\[
A(t)=\frac{n-r^2}{M}-2rt-Mt^2.
\]
在 \(0\le r+Mt\le\lfloor\sqrt n\rfloor\) 内，**\(A(t)\) 为整数平方等价于高圆弧上有真实坐标**。这一步完全独立于低深度 \(e\)。

若高圆弧有幸存坐标 \((x,y)\)，再令 \(X=\kappa x,\ Y=\kappa y,\ D=5^{2e}\)，其中轴型 \(\kappa=1\)，对角型 \(\kappa=2\)。上一轮的两个实部 \(w-Dj,w+Dj\) 现在变为 \(X,X+2Dj\)。因此另一条圆弧只需检验
\[
B(j)=Y^2/D-4Xj-4Dj^2
\]
是否为 \(5\)-单位整数平方。搜索区间由 \(|X+2Dj|\le\lfloor\kappa\sqrt n\rfloor\) 给出。对角型要求 \(j\) 为奇数。此时 \(X+2Dj\) 为偶数，若 \(B(j)\) 为平方，则由总范数被 \(4\) 整除可知另一坐标也为偶数，故可除回 \(\kappa=2\)。

这个顺序把原先逐个扫描的 \((w,j)\) 改成了 \(O(1+\sqrt n/5^{2h})\) 个高端候选，并且只为**实际通过整数平方检验**的端点进入低端循环。它适用于所有 \(1\le e<h\)，包括 \(h>2e\)。两圆弧的整数坐标通过后，还需核对具体高斯因子取向，才能认定它们来自指定因子的翻转。

### 精确合并筛与字面结果

对 \(A(t)\) 或 \(B(j)\)，在互素的小模数上分别求平方值的**参数剩余类**，再用 CRT 合并，直接跳到下一组允许的参数。字面高圆弧使用 \(81\) 和 \(125\)：

- 模 \(81\)，因为 \(M\) 是可逆平方，\(A(t)\) 为平方等价于 \(n-(r+Mt)^2\) 为平方。恰有 \(35\) 个参数类。
- 模 \(125\) 时 \(M\equiv0\)，\(A(t)\) 是单位斜率的仿射式，恰有 \(53\) 个参数类。
- 因此每条根类在每个完整的 \(10125\) 参数周期中只需检查 \(1855\) 项。程序按实际闭区间处理首尾，包含平方余数 \(0\)。

| \(h\) | 两条根类上的整数实部候选 | CRT 后实际开平方数 | 真实坐标 |
|---:|---:|---:|---:|
| 90 | 97 | 20 | 0 |
| 89 | 2,426 | 447 | 0 |
| 88 | 60,650 | 11,112 | 0 |
| 87 | 1,516,243 | 277,790 | 0 |
| 86 | 37,906,068 | 6,944,766 | 0 |

独立正控包含 \(h>2e\) 的实际翻转。取 \(2+5i\) 与 \(-1576+2065i\)，原乘积及翻转后的乘积给出
\[
13477^2+3750^2=7173^2+12010^2=39929\cdot29\cdot169.
\]
两虚部的实际深度为 \(4,1\)，因此 \((h,e)=(3,1)\) 通过。复验也包含上一轮的轴型和对角型真坐标，以及 \(v_{11}=1\) 的严格负控。

```python
from math import isqrt

S = 39929

def values(a, b, c, lo, hi, moduli):
    residues, step = [0], 1
    for m in moduli:
        squares = {x*x % m for x in range(m)}
        local = [t for t in range(m) if (a+b*t+c*t*t) % m in squares]
        inv = pow(step, -1, m)
        residues = [r+step*((t-r)*inv % m)
                    for r in residues for t in local]
        step *= m
    for r in residues:
        for t in range(lo+(r-lo) % step, hi+1, step):
            yield t, a+b*t+c*t*t

def high(n, h):
    F = 5**h
    M, R = F*F, isqrt(n)
    assert h >= 1 and n % 5
    roots = [r for r in range(1, 5) if (r*r-n) % 5 == 0]
    if not roots:
        return 0, 0, []
    r, m = roots[0], 5
    inv = pow(2*r, -1, 5)
    while m < M:
        r += m*(((n-r*r)//m)*inv % 5)
        m *= 5
    raw = tested = 0
    hits = []
    for r0 in (r, M-r):
        hi = (R-r0)//M
        raw += hi+1
        for t, A in values((n-r0*r0)//M, -2*r0, -M, 0, hi, (81, 125)):
            tested += 1
            y = isqrt(A)
            if y*y == A:
                hits.append((r0+M*t, F*y))
    return raw, tested, hits

def pairs(n, h, e, kappa):
    assert 1 <= e < h and kappa in (1, 2)
    G = 5**e
    D, R = G*G, isqrt(kappa*kappa*n)
    for x, y in high(n, h)[2]:
        X, Y = kappa*x, kappa*y
        lo, hi = -((R+X)//(2*D)), (R-X)//(2*D)
        for j, B in values(Y*Y//D, -4*X, -4*D, lo, hi, (5, 81)):
            if j % 5 == 0 or (kappa == 2 and j % 2 == 0):
                continue
            b = isqrt(B)
            if b*b == B:
                assert b % 5 and (G*b) % kappa == 0
                yield x, y, (X+2*D*j)//kappa, G*b//kappa

for n, e, k, witness in (
    (S*641*881, 2, 1, (149197, 17000, -147053, 30400)),
    (S*313*457, 2, 2, (75533, 2500, -75092, 8525)),
    (S*29*169,  1, 1, (13477, 3750, -7173, 12010)),
):
    x, y, u, v = witness
    assert x*x+y*y == u*u+v*v == n
    assert witness in set(pairs(n, 3, e, k))

neg = S*641*11
assert neg % 11 == 0 and neg % 121 != 0
assert not high(neg, 3)[2]

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*S)
assert rem == 0 and C.bit_length() == 832
n = S*C
s81 = {x*x % 81 for x in range(81)}
assert sum((n-x*x) % 81 in s81 for x in range(81)) == 35
assert len({x*x % 125 for x in range(125)}) == 53
for h in (90, 89, 88, 87, 86):
    raw, tested, hits = high(n, h)
    assert not hits
    print(h, raw, tested, len(hits))
```