**原字面 \(n=39929C\) 在模 \(3\) 与模 \(7\) 上有一个完备的八方向覆盖。加深上一轮选中的方向会漏掉真实高根区间里的局部候选，即使固定已知高斯因子 \(100+173i\) 的取向。** 这个障碍在 \(h=81\) 和 \(h=70\) 都成立。这里的局部候选通过指定素数任意深度的条件，原 \(C\) 仍是 **UNKNOWN**。

### 方向覆盖合同

设奇素数 \(p\nmid n\)，在模 \(p^e\) 上用原始向量 \([a:b]\) 表示一条方向。可实现为 \(x^2+y^2=n\) 的方向，当且仅当其模 \(p\) 约化满足
\[
\chi_p\bigl(n(a^2+b^2)\bigr)=1.
\]
此时标量有两个单位平方根，各自唯一提升。模 \(p\) 的圆上有 \(p-\chi_p(-1)\) 个点，每个可行方向恰有两点。每条可行方向再有 \(p^{e-1}\) 个方向提升。因此深度 \(e\) 的可行方向数恰为
\[
d(p,e)=\frac{p-\chi_p(-1)}2\,p^{e-1}.
\]
圆的点数可由 \(\sum_x\chi_p(x^2-n)=-1\) 得到。后者数的是 \((x-y)(x+y)=n\) 的 \(p-1\) 个解。

字面 \(n\equiv1\bmod3,7\)。模 \(3\) 恰有两轴，模 \(7\) 恰有两轴及两条对角线。它们的笛卡尔积就是八个局部方向箱。固定模 \(5^{2h}\) 的高根以后，各素数的方向仍可由 CRT 独立选择。在不合并对称方向的合同中，若每个箱固定一个模 \(3^{20}\) 方向和一个模 \(7^4\) 方向，完备覆盖恰需
\[
8\cdot3^{19}\cdot7^3=3{,}189{,}245{,}465{,}448
\]
个箱。对混合深度的有限箱族，把各坐标提升到该族的最大深度后检查并集，即可精确判定局部覆盖。相应的必要条件是各箱相对质量之和至少为 \(1\)，其中固定一个模 \(p^e\) 方向的质量是 \(1/d(p,e)\)。

已知因子取向不会减少这个局部方向数。记 \(S=39929\)，\(\pi=100+173i\)。在 \(p=3,5,7\) 处乘 \(\pi\) 的行列式 \(S\) 是单位，因而给出 \(C\) 的局部圆到 \(n\) 的局部圆的双射。在 \(S\) 处固定 \(\pi\) 或 \(\bar\pi\) 只改变该处的条件，仍可与另外三处 CRT 合并。

### 字面高根区间内的逃逸

令 \(F=5^h,M=F^2,x=r+Mt\)，沿用原始 \(A(t)=(n-x^2)/M\) 和真实闭区间 \(0\le t\le\lfloor(\lfloor\sqrt n\rfloor-r)/M\rfloor\)。以下条件恰给出模 \(315\) 的四个参数类，再从各类去掉 \(x\equiv0\bmod S\)：

- \(x\equiv3,6\bmod9\)。此时 \(v_3(x)=1\)，且 \(A(t)\) 在 \(3\) 处为单位平方。
- \(x\equiv0\bmod7\)。此时 \(A(t)\) 在 \(7\) 处为单位平方，任一局部平方根给出的 \(y\) 都使 \(x+y\) 为 \(7\)-单位。
- \(A(t)\equiv1,4\bmod5\)。此时 \(y=F\sqrt{A(t)}\) 的局部 \(5\)-深度恰为 \(h\)。

在 \(S\) 处，指定 \(y\equiv\pm173\cdot100^{-1}x\bmod S\) 就选定高斯因子取向。两个符号均给出可任意提升的单位根。这一整族同时避开上一轮的深 \(3\) 门和深 \(7\) 门。

| 字面高层 | 高根 \(r\bmod5\) | 实区间内通过上述局部门的参数数 | 已核验的严格非平方反控 \(t\) |
|---:|---:|---:|---:|
| 81 | 1 | 2,350,267,731,442 | 43 |
| 81 | 4 | 2,350,267,731,442 | 40 |
| 70 | 1 | 5,603,474,930,387,623,890,535,668,535 | 71 |
| 70 | 4 | 5,603,474,930,387,623,890,535,668,536 | 12 |

四个反控都检查了字面 \(A(t)\) **不是整数平方**，并对两种高斯取向分别构造了有限高精度根。正控在 \(h=81,t=43\) 保留同一个实坐标和这些剩余类，另造一个有实际两平方坐标的邻近目标。

```python
from math import gcd, isqrt

def lift(n, p, e, r):
    assert e >= 1 and r % p and (n-r*r) % p == 0
    m, inv = p, pow(2*r, -1, p)
    for _ in range(1, e):
        r += m*((n-r*r)//m*inv % p)
        m *= p
    assert (n-r*r) % m == 0
    return r

def rootmod(n, p):
    return next(x for x in range(1,p) if (n-x*x) % p == 0)

def crt(a, m, b, q):
    return a+m*((b-a)*pow(m,-1,q) % q)

def directions(n, p):
    sq = {x*x % p for x in range(1,p)}
    return [s for s in range(p) if (1+s*s)*n % p in sq] + (
        ['vertical'] if n % p in sq else [])

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
S = 39929
C, rem = divmod(N, 441*S)
assert rem == 0 and C.bit_length() == 832 and gcd(C,105*S) == 1
assert S == 100**2+173**2 and all(S%d for d in range(2,isqrt(S)+1))
n = S*C
assert [n%p for p in (3,5,7)] == [1,1,1]
assert directions(n,3) == [0,'vertical']
assert directions(n,7) == [0,1,6,'vertical']
assert 8*3**19*7**3 == 3189245465448

expected = [
    (2350267731442,43), (2350267731442,40),
    (5603474930387623890535668535,71),
    (5603474930387623890535668536,12),
]
row = 0
for h in (81,70):
    F = 5**h
    M = F*F
    r = lift(n,5,2*h,1)
    for z in (r,M-r):
        a, rem = divmod(n-z*z,M)
        assert rem == 0
        def A(t):
            return a-2*z*t-M*t*t

        W = (isqrt(n)-z)//M
        assert (z+M*W)**2 <= n < (z+M*(W+1))**2
        steps = [t for t in range(315)
                 if (z+M*t)%9 in (3,6)
                 and (z+M*t)%7 == 0 and A(t)%5 in (1,4)]
        assert len(steps) == 4
        bad = -z*pow(M,-1,S) % S
        def count(t,d):
            return max(0,(W-t)//d+1)

        hits = sum(count(t,315)-count(crt(t,315,bad,S),315*S)
                   for t in steps)
        t = next(t for t in steps if t%S != bad)
        assert (hits,t) == expected[row]
        row += 1
        x, A0 = z+M*t, A(t)
        assert 0 <= t <= W and A0 > 0 and isqrt(A0)**2 != A0
        assert x%3 == 0 and x%9 and x%7 == 0 and x%S

        for sign in (1,-1):
            y,m = 0,1
            for p,e in ((3,40),(5,8),(7,8),(S,2)):
                v = (rootmod(A0,p) if p != S else
                     sign*173*x*pow(100*F,-1,S) % S)
                q = p**e
                y = crt(y,m,lift(A0,p,e,v),q)
                m *= q
            Y = F*y
            assert (y*y-A0)%m == 0 and Y%7 and Y%3 and y%5
            u,v = 100*x+sign*173*Y, 100*Y-sign*173*x
            assert u%S == v%S == 0
            assert ((u//S)**2+(v//S)**2-C)%S == 0

            if h == 81 and z%5 == 1 and sign == 1:
                # 同一剩余类，另造实际可表示的邻近目标。
                near = isqrt(A0)
                y += m*((near-y)//m)
                assert 0 < y <= near < y+m
                Y = F*y
                npos = x*x+Y*Y
                assert 0 < n-npos <= 2*near*m*M and (n-npos)%m == 0
                assert (100*Y-173*x)%S == (100*x+173*Y)%S == 0
                assert npos%S == 0 and npos%(S*S) and Y%3 and Y%7 and y%5

        print(h,z%5,hits,t)
```