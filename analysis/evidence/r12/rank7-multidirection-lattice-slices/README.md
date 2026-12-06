**把单坐标的两根同余推广成了多素数、不同方向的平方范数截面。** 每个截面可以用短基后的整条格线做精确判定。原字面 \(N\) 上，两个新截面分别只验 **178** 和 **10,156** 条格线，均无解。第二个截面的 \(5\)-深度为 \(70\)。这两项排除都附带明确的 \(3,7\) 条件，**没有重跑 \(h=81\) 整层，原 \(C\) 仍是 UNKNOWN**。

### 多方向提升与格线判定

设 \(n=N/441=39929C\)。若原 \(N\) 是两平方和，模 \(3,7\) 迫使两个坐标都被 \(21\) 整除。以下 \(x,y\) 是归一化后的坐标。

在不同奇素数 \(p_i\) 处，给定 \(q_i=p_i^{e_i}\) 和一个方向，要求 \(q_i\mid L_i=a_ix+b_iy\)。令
\[
T_i=-b_ix+a_iy,\qquad g_i=a_i^2+b_i^2,
\]
并假设 \(p_i\nmid ng_i\)。因为 \(L_i^2+T_i^2=g_in\)，精确的局部条件是
\[
L_i\equiv0\pmod{q_i},\qquad T_i\equiv\pm u_i\pmod{q_i^2},
\quad u_i^2\equiv g_in\pmod{q_i^2}.
\]
若某一地无根，整个截面为空。有根时，旋转矩阵在该素数处可逆，每个符号条件的指数为 \(q_i^3\)。CRT 给出共同的齐次格 \(\Lambda\)，其行列式为 \(\Delta=\prod_i q_i^3\)。单位根的两个符号互异，所以各陪集不交。整体变号把陪集成对配合，只需枚举 \(2^{s-1}\) 个。

取 Gauss 约化基 \(u,v\)，令 \(\det(u,v)=\Delta>0\)、\(B=\|u\|^2\)。在陪集 \(c+\Lambda\) 中，格线 \(c+jv+\mathbb Zu\) 能与圆相交的必要条件是
\[
|\det(u,c)+j\Delta|\le \lfloor\sqrt{nB}\rfloor.
\]
每条入围线只做一次整数开平方，再检验
\[
\bigl(Bk+u\cdot(c+jv)\bigr)^2
=nB-\bigl(\det(u,c)+j\Delta\bigr)^2
\]
是否给出整数 \(k\)。约化满足 \(\|v\|\ge\|u\|\) 和 \(2|u\cdot v|\le B\)，所以 \(B\le2\Delta/\sqrt3\)。因此每个陪集至多要验
\[
1+2\sqrt{2/\sqrt3}\,\frac{\sqrt n}{(\prod_i q_i)^{3/2}}
\]
条格线。下表使用更紧的**实际基与实际陪集端点**计数。该方法只需要给定截面的素数，无需分解 \(C\)。

| 字面归一化条件 | 单独施加 \(5^h\mid y\) 的格线数 | 再施加 \(3^j\mid x\) | 再施加 \(7^k\mid x+y\) | 真解 |
|---|---:|---:|---:|---:|
| \((h,j,k)=(81,20,4)\) | 370,176,438,568,939 | 212,332 | 178 | 0 |
| \((h,j,k)=(70,45,6)\) | 882,569,405,004,832,972,005,079,058,786 | 597,478,664 | 10,156 | 0 |

两组同尺度正控均改变 \(n\)，保留相同方向和深度，各恢复恰好一对整体变号的坐标。另用 \(13^2+28^2\) 的小例将格法与直接枚举逐点对照。

```python
from itertools import product
from math import gcd, isqrt, prod

def add(u, v): return u[0]+v[0], u[1]+v[1]
def mul(k, u): return k*u[0], k*u[1]
def dot(u, v): return u[0]*v[0]+u[1]*v[1]
def det(u, v): return u[0]*v[1]-u[1]*v[0]

def bez(a, b):
    if not b:
        return abs(a), (1 if a >= 0 else -1), 0
    q, r = divmod(a, b)
    g, x, y = bez(b, r)
    return g, y, x-q*y

def kernel(u, v, row, m):
    A, B = dot(row, u), dot(row, v)
    if not (A or B):
        return u, v
    d, x, y = bez(A, B)
    assert x*A+y*B == d > 0
    return (mul(m//gcd(m,d), add(mul(x,u), mul(y,v))),
            add(mul(-B//d,u), mul(A//d,v)))

def reduce_basis(u, v):
    if dot(u,u) > dot(v,v):
        u, v = v, u
    while True:
        B = dot(u,u)
        v = add(v, mul(-((2*dot(u,v)+B)//(2*B)),u))
        if dot(v,v) >= B:
            if det(u,v) < 0:
                v = mul(-1,v)
            assert 2*abs(dot(u,v)) <= B
            return u, v
        u, v = v, u

def root(n, p, e):
    assert n % p
    r = next((c for c in range(1,p) if (n-c*c)%p == 0), None)
    if r is None:
        return None
    m, h = p, pow(2*r,-1,p)
    for _ in range(1,e):
        r += m*((n-r*r)//m*h % p)
        m *= p
    assert (n-r*r)%m == 0
    return r

def verify(n, spec, count_only=False):
    assert spec and len({p for p,e,a,b in spec}) == len(spec)
    u, v, data = (1,0), (0,1), []
    for p,e,a,b in spec:
        q, g = p**e, a*a+b*b
        assert p>2 and e>0 and gcd(n*g,p)==1
        t = root(g*n,p,2*e)
        if t is None:
            return [], set()
        data.append((q,a,b,pow(g,-1,q*q),t))
        u,v = kernel(u,v,(a,b),q)
        u,v = kernel(u,v,(-b,a),q*q)

    u,v = reduce_basis(u,v)
    B, delta = dot(u,u), det(u,v)
    assert delta == prod(q**3 for q,*_ in data)
    assert all(dot(w,(a,b))%q == 0 and dot(w,(-b,a))%(q*q) == 0
               for w in (u,v) for q,a,b,_,_ in data)
    H = isqrt(n*B)
    counts, hits = [], set()

    for tail in product((1,-1), repeat=len(data)-1):
        signs = (1,)+tail
        c, m = (0,0), 1
        for (q,a,b,ig,t), sign in zip(data,signs):
            Q = q*q
            z = mul(sign*t*ig,(-b,a))
            mi = pow(m,-1,Q)
            c = add(c,mul(m,tuple((x-y)*mi%Q for x,y in zip(z,c))))
            m *= Q
        assert all(dot(c,(a,b))%q == 0 and
                   (dot(c,(-b,a))-sign*t)%(q*q) == 0
                   for (q,a,b,_,t),sign in zip(data,signs))

        c = add(c,mul(-(det(c,v)//delta),u))
        c = add(c,mul(-(det(u,c)//delta),v))
        C0 = det(u,c)
        lo, hi = -((H+C0)//delta), (H-C0)//delta
        counts.append(max(0,hi-lo+1))
        if count_only:
            continue
        for j in range(lo,hi+1):
            w = add(c,mul(j,v))
            K = n*B-(C0+j*delta)**2
            r = isqrt(K)
            if r*r != K:
                continue
            for s in {r,-r}:
                k, rem = divmod(s-dot(u,w),B)
                if rem == 0:
                    z = add(w,mul(k,u))
                    assert dot(z,z)==n
                    hits.update((z,mul(-1,z)))
    return counts,hits

def holds(z,spec):
    return all(dot(z,(a,b)) % p**e == 0 for p,e,a,b in spec)

small = 13**2+28**2
spec = [(3,1,1,-1),(5,1,1,-1),(7,1,0,1)]
direct = set()
for x in range(-isqrt(small),isqrt(small)+1):
    y = isqrt(small-x*x)
    if x*x+y*y == small:
        direct.update((x,t) for t in (y,-y) if holds((x,t),spec))
assert direct and verify(small,spec)[1] == direct

N = 3**540+5**270+7986363-3**113-5**200
C, rem = divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
n = 39929*C

for h,j,k,want,rows in (
    (81,20,4,[370176438568939,212332,178],[45,44,45,44]),
    (70,45,6,[882569405004832972005079058786,597478664,10156],[2539]*4),
):
    spec = [(5,h,0,1),(3,j,1,0),(7,k,1,1)]
    widths = [sum(verify(n,spec[:i],True)[0]) for i in (1,2,3)]
    counts,hits = verify(n,spec)
    assert widths==want and counts==rows and not hits

    # 同尺度正控，明确另造目标。
    F,J,K = 5**h,3**j,7**k
    x = J*(isqrt(n//2)//J)
    while gcd(x,35)!=1:
        x += J
    t = (-x*pow(F,-1,K))%K
    y = F*(t+K*((isqrt(n-x*x)//F-t)//K))
    if y%3==0:
        y += F*K
    pos = x*x+y*y
    assert pos!=n and gcd(pos,105)==1 and holds((x,y),spec)
    pc,ph = verify(pos,spec)
    assert ph == {(x,y),(-x,-y)}
    print(h,widths,counts,pc,len(ph))
```